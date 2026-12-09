"""Pillar-keyed photography for blog posts and marketing pages.

Blog posts store their body as HTML; when a post embeds its own <img> we use
that (see BlogPost.first_image). When it doesn't, we fall back to a relevant
photo chosen by the post's pillar, rather than an abstract illustration.

Photos are self-hosted under static/img/services/ (previously these were
hot-linked from the Pexels CDN — slow, third-party, and a single point of
failure). Callers layer a gradient behind them so a failed load degrades to
a colour wash rather than a broken image.
"""
from django import template
from django.templatetags.static import static

register = template.Library()

# pillar / slide key -> static path
_PILLAR_PHOTOS = {
    "networking": "img/services/networking.jpg",   # patched ethernet on a switch
    "security": "img/services/security.jpg",       # CCTV camera
    "development": "img/services/development.jpg", # source code on screen
    "automation": "img/services/automation.jpg",   # smart-home control
    "support": "img/services/support.jpg",         # field engineer with a laptop
    "general": "img/services/networking.jpg",
    "hero": "img/services/support.jpg",            # home-hero: laptop in a bright living room
}


@register.simple_tag
def pillar_photo(pillar, width=1200):
    """Return the static URL for a pillar's photo.

    ``width`` is accepted for backwards compatibility with existing template
    calls (it selected a CDN render size when these were hot-linked); the
    self-hosted originals are 1600px and WhiteNoise serves them cached.
    """
    path = _PILLAR_PHOTOS.get((pillar or "").lower(), _PILLAR_PHOTOS["general"])
    return static(path)


# Containers a split must not land inside: cutting between an opening tag and
# its close would leave both halves of the article with unbalanced markup.
_CONTAINER_TAGS = ("div", "section", "blockquote", "ul", "ol", "table", "figure", "details", "pre")


def _balanced(html):
    lowered = html.lower()
    return all(
        lowered.count(f"<{tag}") == lowered.count(f"</{tag}>")
        for tag in _CONTAINER_TAGS
    )


@register.filter
def split_for_cta(html):
    """Split sanitised post HTML in two at the top-level <h2> nearest the middle.

    Returns ``[before, after]``. ``after`` is empty when the post has no <h2>
    that is safe to split at, in which case the caller puts its call to action
    after the whole article. The first <h2> is never used: a CTA above the
    opening section would interrupt the introduction.
    """
    html = html or ""
    lowered = html.lower()
    positions = []
    start = lowered.find("<h2")
    while start != -1:
        positions.append(start)
        start = lowered.find("<h2", start + 3)
    candidates = [p for p in positions[1:] if _balanced(html[:p])]
    if not candidates:
        return [html, ""]
    middle = len(html) / 2
    cut = min(candidates, key=lambda p: abs(p - middle))
    return [html[:cut], html[cut:]]
