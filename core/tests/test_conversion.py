"""Conversion plumbing: the enquirer's confirmation email, proof beside the
forms, the booking link, the in-article blog CTA and the admin reply flag."""
from datetime import datetime, timedelta, timezone as dt_timezone
from unittest import mock

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import SimpleTestCase, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from core.admin import reply_due_before
from core.content import CASE_STUDIES, SERVICE_PAGES, TESTIMONIALS
from core.models import ContactSubmission, QuoteRequest
from core.templatetags.pillar_media import split_for_cta
from core.views import _greeting_name

CONTACT = {
    "name": "Jo Smith", "email": "jo@example.com", "service": "networking",
    "message": "Wi-Fi drops upstairs",
}
QUOTE = {
    "name": "Jo", "email": "jo@example.com", "postcode": "SL7 1AA",
    "services": ["networking"],
}


class EnquirerConfirmationTests(TestCase):
    def test_contact_enquirer_gets_a_confirmation(self):
        self.client.post(reverse("contact"), CONTACT)
        confirmation = mail.outbox[1]
        self.assertEqual(confirmation.to, ["jo@example.com"])
        self.assertIn("Hi Jo,", confirmation.body)
        self.assertIn("one working day", confirmation.body)
        # Replies must reach us, not bounce off a no-reply address.
        self.assertEqual(confirmation.reply_to, ["hello@lumatechsolutions.co.uk"])

    def test_quote_enquirer_gets_a_confirmation(self):
        self.client.post(reverse("quote"), QUOTE)
        self.assertEqual(mail.outbox[1].to, ["jo@example.com"])

    def test_confirmation_never_echoes_the_message(self):
        """It goes to an unverified address, so it must not relay form text."""
        self.client.post(reverse("contact"), {**CONTACT, "message": "BUY-PILLS-NOW"})
        self.assertNotIn("BUY-PILLS-NOW", mail.outbox[1].body)

    @override_settings(RECAPTCHA_SECRET_KEY="x")
    @mock.patch("core.views._verify_recaptcha", return_value=(False, 0.1, "low"))
    def test_suspected_spam_gets_no_confirmation(self, _m):
        self.client.post(reverse("contact"), CONTACT)
        self.assertEqual(len(mail.outbox), 1)
        self.assertNotEqual(mail.outbox[0].to, ["jo@example.com"])

    @override_settings(SITE_BOOKING_URL="https://example.com/book")
    def test_booking_link_is_included_when_configured(self):
        self.client.post(reverse("contact"), CONTACT)
        self.assertIn("https://example.com/book", mail.outbox[1].body)

    def test_failed_confirmation_does_not_lose_the_enquiry(self):
        real_send = mail.EmailMessage.send

        def send(message, *args, **kwargs):
            if message.to == ["jo@example.com"]:
                raise OSError("smtp down")
            return real_send(message, *args, **kwargs)

        with mock.patch("django.core.mail.EmailMessage.send", send):
            resp = self.client.post(reverse("contact"), CONTACT)
        self.assertRedirects(resp, reverse("contact_thanks"))
        self.assertTrue(ContactSubmission.objects.get().notified)


class GreetingNameTests(SimpleTestCase):
    def test_plain_first_name_is_used(self):
        self.assertEqual(_greeting_name("Jo Smith"), "Jo")
        self.assertEqual(_greeting_name("Anne-Marie O'Neil"), "Anne-Marie")

    def test_anything_else_is_dropped(self):
        for name in ("http://spam.example", "£500 now", "x" * 40, "", "Jo<b>", "Jo1"):
            self.assertEqual(_greeting_name(name), "", name)


class ProofAndBookingTests(TestCase):
    def test_forms_show_a_testimonial(self):
        for name in ("contact", "quote"):
            self.assertContains(self.client.get(reverse(name)), TESTIMONIALS[0]["name"])

    def test_service_page_shows_only_its_own_testimonial(self):
        self.assertContains(self.client.get(reverse("service_networking")), "Helen R.")
        self.assertNotContains(self.client.get(reverse("service_cctv")), "Helen R.")

    def test_testimonial_tags_point_at_real_pages(self):
        slugs = {case["slug"] for case in CASE_STUDIES}
        for t in TESTIMONIALS:
            self.assertLessEqual(set(t.get("services", ())), set(SERVICE_PAGES))
            if "case_slug" in t:
                self.assertIn(t["case_slug"], slugs)

    def test_case_study_passes_its_service_to_the_quote_form(self):
        resp = self.client.get(reverse("case_study", args=["chiltern-yard-anpr"]))
        self.assertContains(resp, "service=site_security")

    def test_booking_link_hidden_until_configured(self):
        self.assertNotContains(self.client.get(reverse("quote")), "Book a 15-minute call")
        with override_settings(SITE_BOOKING_URL="https://example.com/book"):
            for name in ("quote", "quote_thanks", "about"):
                self.assertContains(self.client.get(reverse(name)), "https://example.com/book")

    def test_review_count_only_shown_when_set(self):
        self.assertContains(self.client.get(reverse("home")), "5★ client reviews")
        with override_settings(SITE_GOOGLE_REVIEW_COUNT="12"):
            self.assertContains(self.client.get(reverse("home")), "5★ from 12 Google reviews")

    def test_contact_details_open_when_a_link_preselects_them(self):
        self.assertNotContains(self.client.get(reverse("contact")), '<details class="form-details" open>')
        resp = self.client.get(reverse("contact") + "?service=support")
        self.assertContains(resp, '<details class="form-details" open>')

    def test_thanks_page_only_promises_a_confirmation_that_was_sent(self):
        self.assertNotContains(self.client.get(reverse("quote_thanks")), "confirmation email")
        resp = self.client.post(reverse("quote"), QUOTE, follow=True)
        self.assertContains(resp, "confirmation email")


class BlogCtaSplitTests(SimpleTestCase):
    def test_splits_at_the_middle_heading_not_the_first(self):
        html = "<p>intro</p><h2>One</h2><p>a</p><h2>Two</h2><p>b</p><h2>Three</h2><p>c</p>"
        before, after = split_for_cta(html)
        self.assertEqual(before + after, html)
        self.assertTrue(after.startswith("<h2>Two"))

    def test_short_post_is_not_split(self):
        self.assertEqual(split_for_cta("<h2>Only</h2><p>x</p>"), ["<h2>Only</h2><p>x</p>", ""])

    def test_never_splits_inside_a_container(self):
        html = "<h2>One</h2><div><p>a</p><h2>Two</h2></div>"
        self.assertEqual(split_for_cta(html), [html, ""])


class ReplyDueTests(TestCase):
    def test_weekend_does_not_count_towards_the_working_day(self):
        monday = datetime(2026, 11, 9, 15, 0, tzinfo=dt_timezone.utc)
        self.assertEqual(reply_due_before(monday), monday - timedelta(days=3))
        tuesday = monday + timedelta(days=1)
        self.assertEqual(reply_due_before(tuesday), monday)

    def test_admin_flags_an_unanswered_enquiry(self):
        user = get_user_model().objects.create_superuser("admin", "a@example.com", "pw")
        self.client.force_login(user)
        lead = QuoteRequest.objects.create(name="Jo", email="jo@example.com", postcode="SL7 1AA", services="networking")
        QuoteRequest.objects.filter(pk=lead.pk).update(created_at=timezone.now() - timedelta(days=5))
        url = reverse("admin:core_quoterequest_changelist")
        self.assertContains(self.client.get(url), "Overdue")
        QuoteRequest.objects.filter(pk=lead.pk).update(stage="qualified")
        self.assertNotContains(self.client.get(url), "Overdue")
