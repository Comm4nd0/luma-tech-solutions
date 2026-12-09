"""Marketing page content.

Pure data, deliberately dependency-free: no Django imports, no reverse(), no
models. ``core.urls`` imports ``core.views`` which imports this module, and
``core.sitemaps`` imports it directly — a module-level reverse() here would
raise AppRegistryNotReady at import time, and importing views would make the
cycle real. Store URL *names* and reverse them in the view.

Moving any of this to the database is the right call the moment it needs to be
edited by a non-developer.
"""

PILLARS = [
    {
        "key": "networking",
        "title": "Wi-Fi & Networking",
        "tagline": "Properly engineered Wi-Fi and network design — no more dead-spots, no more rebooting the router.",
        "url_name": "service_networking",
        "icon": "wifi",
    },
    {
        "key": "security",
        "title": "Physical Security",
        "tagline": "CCTV, access control and alarms — professionally installed and integrated with your network.",
        "url_name": "service_security",
        "icon": "lock",
    },
    {
        "key": "development",
        "title": "App & Web Development",
        "tagline": "Custom websites, web applications and mobile apps — built and supported by the same engineer.",
        "url_name": "service_development",
        "icon": "code",
    },
    {
        "key": "automation",
        "title": "Smart Home",
        "tagline": "New systems, fixes and takeovers — thermostats, lighting, hubs and whatever the last owners left behind.",
        "url_name": "service_automation",
        "icon": "home",
    },
    {
        "key": "support",
        "title": "Support & Maintenance",
        "tagline": "Ongoing care so you never have to troubleshoot your own house alone.",
        "url_name": "service_support",
        "icon": "shield",
    },
]


# "typical_prices" is optional: a list of {"label": ..., "price": ...} rows
# ("Three-bedroom home, two access points", "from £X inc. VAT") rendered under
# "How we price your project" on the matching service page. Leave it out until
# there are real figures from completed jobs to publish.
HOME_SERVICES = [
    {
        "title": "Reliable Wi-Fi throughout your home",
        "copy": "Video calls upstairs, streaming in the sitting room and a connection in the garden office. We plan coverage around how you use your home.",
        "url_name": "service_networking", "key": "networking", "icon": "wifi",
        "price_note": "Priced for the access points you need and the cable runs to reach them. Layout, access and the installation work all affect the quote.",
    },
    {
        "title": "CCTV that covers what matters",
        "copy": "Keep an eye on the driveway, entrances and garden from your phone, with recordings stored at home and camera positions planned on site.",
        "url_name": "service_cctv", "key": "security", "icon": "lock",
        "price_note": "Priced around the coverage you need, camera specification, recording capacity and cable routes.",
    },
    {
        "title": "Smart-home setup, repairs and takeovers",
        "copy": "Get the heating and lights working together, understand what the previous owners left behind, or plan a new system with a clear handover.",
        "url_name": "service_automation", "key": "automation", "icon": "home",
        "price_note": "New installations start with a free quotation survey. Diagnostic visits and written reports are priced separately and agreed before booking.",
    },
]


# "services" lists the SERVICE_PAGES keys a testimonial is shown on (the
# first match wins); "case_slug" ties it to its own case study. Only tag a
# testimonial with a service the client actually bought.
TESTIMONIALS = [
    {
        "name": "Helen R.",
        "role": "Owner, Chiltern View",
        "services": ["networking", "automation"],
        "case_slug": "chiltern-view",
        "rating": 5,
        "quote": (
            "Marco redesigned our Wi-Fi and built a full smart home setup. "
            "Everything just works — and when we need a tweak he's a message away."
        ),
    },
    {
        "name": "James T.",
        "role": "Co-founder, For Sale By Owner",
        "services": ["development"],
        "case_slug": "for-sale-by-owner",
        "rating": 5,
        "quote": (
            "Luma Tech delivered our mobile app on time and on budget. "
            "Clean code, sensible advice, and a partner who actually understands the business."
        ),
    },
    {
        "name": "Claire M.",
        "role": "Paws 4 Thought Dogs",
        "services": ["support"],
        "case_slug": "paws-4-thought-dogs",
        "rating": 5,
        "quote": (
            "Beautiful website, fast turnaround, and ongoing support. "
            "I never feel like I'm bothering them — they treat the site like it's their own."
        ),
    },
]


# --- Care plans -----------------------------------------------------------
#
# HOME_CARE_PLANS and BUSINESS_CARE_PLANS were near-clones: the Essential
# feature list was byte-identical between them, and name/min_term/highlighted
# are the same across both audiences. Those live in CARE_TIERS once.
#
# Everything that genuinely differs — price, suffixes, tagline, and the
# Professional/Concierge feature copy — stays verbatim per audience. The
# differences are marketing claims ("smart-home product in the house" vs
# "networked product on the premises"), not mechanical noun swaps, so they
# are not generated.

_ESSENTIAL_FEATURES = [
    '24/7 automated network monitoring with alerts to us',
    'Firmware, security patches and daily config backups managed for you',
    'Email support — next business day for routine, same business day (best effort) for service-down',
    'Quarterly health-check report',
    'One-page network diagram, kept current with any changes we make',
    '20% off our standard hourly rate for work outside the plan',
    'Internet provider liaison when your line goes down — we make the calls',
]


CARE_TIERS = [
    {
        "key": 'essential',
        "name": 'Essential',
        "highlighted": False,
        "min_term": '3-month rolling',
    },
    {
        "key": 'professional',
        "name": 'Professional',
        "highlighted": True,
        "min_term": '6-month rolling',
    },
    {
        "key": 'concierge',
        "name": 'Concierge',
        "highlighted": False,
        "min_term": '12-month',
    },
]


CARE_PLAN_AUDIENCES = {
    'home': {
        'essential': {
            'price': '£75',
            'price_suffix': '/mo +VAT',
            'annual_price': '£810',
            'annual_suffix': '/yr',
            'tagline': 'Quiet, reliable IT — we watch it, you forget about it.',
            "features": _ESSENTIAL_FEATURES,
        },
        'professional': {
            'price': '£165',
            'price_suffix': '/mo +VAT',
            'annual_price': '£1,780',
            'annual_suffix': '/yr',
            'tagline': 'Hands-on support for everything Luma installed — same engineer who built it.',
            "features": [
                'Everything in Essential',
                'Reactive support for any kit, app or integration we supplied or installed — networking, CCTV, smart-home, custom apps',
                'Same business day for routine; target within 4 working hours for service-down',
                'Phone, video and WhatsApp support',
                '2 hours of remote moves-and-changes per year (rolls over up to 4)',
                'One on-site visit per year included (tune-up, cable check, hardware audit)',
                'Warranty management on hardware we supply — UI Care registered, RMAs handled by us',
                '5% loyalty discount from year 2',
            ],
        },
        'concierge': {
            'price': '£325',
            'price_suffix': '/mo +VAT',
            'annual_price': '£3,510',
            'annual_suffix': '/yr',
            'tagline': 'The whole smart home, whoever installed it — one number, one bill.',
            "features": [
                'Everything in Professional',
                ("We'll take a look at any smart-home product in the house, whoever installed it — Lutron, Ring, Nest, Hue, legacy integrations. Diagnose, advise and escalate to the manufacturer; we don't "
 "warrant kit we didn't supply, but you've got one number to call."),
                'Front of queue; target within 2 working hours for service-down',
                'Best-effort out-of-hours for genuine emergencies',
                'One on-site visit per quarter + monthly check-in call',
                '6 hours of remote moves-and-changes per year (rolls over up to 12)',
                'Full living documentation — network map, device inventory, credentials vault, runbook',
                'Loaner hardware where we have stock; otherwise we expedite the RMA on your behalf',
                'Multi-site coverage — main home plus a holiday let or small office under one plan',
                '10% loyalty discount from year 2',
            ],
        },
    },
    'business': {
        'essential': {
            'price': '£25',
            'price_suffix': '/user/mo +VAT',
            'annual_price': '£270',
            'annual_suffix': '/user/yr',
            'tagline': 'Quiet, reliable IT for small teams — we watch it, you focus on the work.',
            "features": _ESSENTIAL_FEATURES,
        },
        'professional': {
            'price': '£55',
            'price_suffix': '/user/mo +VAT',
            'annual_price': '£595',
            'annual_suffix': '/user/yr',
            'tagline': 'Hands-on support for everything Luma installed — same engineer who built it.',
            "features": [
                'Everything in Essential',
                'Reactive support for any kit, app or integration we supplied or installed — networking, CCTV, point-of-sale, custom apps',
                'Same business day for routine; target within 4 working hours for service-down',
                'Phone, video and WhatsApp support',
                '2 hours of remote moves-and-changes per user per year (rolls over up to 4)',
                'One on-site visit per quarter (cable check, hardware audit, team Q&A)',
                'Warranty management on hardware we supply — UI Care registered, RMAs handled by us',
                '5% loyalty discount from year 2',
            ],
        },
        'concierge': {
            'price': '£110',
            'price_suffix': '/user/mo +VAT',
            'annual_price': '£1,190',
            'annual_suffix': '/user/yr',
            'tagline': 'The whole office, whoever installed it — one number, one bill.',
            "features": [
                'Everything in Professional',
                ("We'll take a look at any networked product on the premises, whoever installed it — printers, NAS, VOIP, point-of-sale, legacy kit from a previous IT company. Diagnose, advise and escalate to the "
 "manufacturer; we don't warrant kit we didn't supply, but you've got one number to call."),
                'Front of queue; target within 2 working hours for service-down',
                'Best-effort out-of-hours for genuine emergencies',
                'One on-site visit per month + monthly check-in call',
                '6 hours of remote moves-and-changes per user per year (rolls over up to 12)',
                'Full living documentation — network map, device inventory, credentials vault, runbook',
                'Loaner hardware where we have stock; otherwise we expedite the RMA on your behalf',
                'Multi-site coverage — main office plus a satellite or warehouse under one plan',
                '10% loyalty discount from year 2',
            ],
        },
    },
}


def care_plans(audience):
    """Tier definitions merged with one audience's pricing and copy.

    Returns the same dict shape templates/services/support.html already
    reads, in canonical tier order (order is load-bearing on the page).
    """
    overlay = CARE_PLAN_AUDIENCES[audience]
    return [{**tier, **overlay[tier["key"]]} for tier in CARE_TIERS]


CASE_STUDIES = [
    {
        "slug": "chiltern-view",
        "portfolio_group": "home",
        "title": "Chiltern View — full smart home and UniFi network",
        "tag": "Smart home + networking",
        "illustration": "automation",
        "summary": (
            "A complete residential rebuild: fast Wi-Fi everywhere, Protect "
            "CCTV recording at the property, and Home Assistant running "
            "scenes, climate, lighting and access — all on a single dashboard "
            "that doesn't depend on anyone's cloud."
        ),
        "stack": ["UniFi Dream Machine Pro", "UniFi APs & Switches", "UniFi Protect", "Home Assistant", "Zigbee"],
        "outcome": "Whole-home coverage, automations that work without the internet, no cloud lock-in.",
        "featured": False,
    },
    {
        "slug": "for-sale-by-owner",
        "portfolio_group": "software",
        "title": "For Sale By Owner — property listings mobile app",
        "tag": "Mobile app",
        "illustration": "development",
        "summary": (
            "A polished cross-platform mobile app for a UK property listings "
            "business, with photo uploads, map-based search and a back-office "
            "for the team to moderate listings."
        ),
        "stack": ["React Native (Expo)", "Django REST Framework", "PostgreSQL", "S3-compatible storage"],
        "outcome": "Shipped on iOS and Android in under 12 weeks. Live and supported.",
        "featured": False,
    },
    {
        "slug": "chiltern-yard-anpr",
        "portfolio_group": "business",
        "title": "Chiltern Yard, Maidenhead — ANPR & site CCTV",
        "tag": "Construction · ANPR",
        "illustration": "security",
        # Preselected on the quote form; defaults to "illustration".
        "quote_service": "site_security",
        "summary": (
            "A working builder's compound in Maidenhead — 0.8 acres, "
            "gated entrance, mixed sub-contractor traffic across a "
            "six-month groundworks programme. Two UniFi AI LPR cameras "
            "at the gate log every vehicle in and out; an AI 360 covers "
            "the material yard; four G5 Bullets cover the perimeter. "
            "Recording stays on a UDM Pro in a lockable site cabinet, "
            "with 4G failover during the first six weeks before the "
            "fixed line went in."
        ),
        "stack": [
            "UniFi Dream Machine Pro",
            "2× AI LPR (gate ANPR)",
            "AI 360 (yard)",
            "4× G5 Bullet (perimeter)",
            "PoE Switch + 4G failover",
            "DPIA + signage pack",
        ],
        "outcome": (
            "Sub-contractor billing disputes resolved in an afternoon from "
            "timestamped gate footage. Site manager reports ~3 hours/week "
            "saved on attendance reconciliation. Zero out-of-hours "
            "intrusions over the install period."
        ),
        "featured": False,
        "detail": [
            (
                "The brief was blunt: the site manager was spending chunks of "
                "every Friday arguing about who was on site, when, and for how "
                "long. Sub-contractor invoices claimed days the gate log "
                "didn't show; the gate log was a clipboard in the site office "
                "that got filled in when someone remembered. Materials had "
                "started disappearing from the yard, and the compound had "
                "been walked twice out of hours in the month before we were "
                "called."
            ),
            (
                "We designed the system around the gate. Two UniFi AI LPR "
                "cameras — one facing in, one facing out — capture every "
                "plate in both directions at site-traffic speeds, with the "
                "mounting angle and stand-off distance set during the survey "
                "so plate captures stay readable in headlight glare and rain. "
                "An AI 360 covers the material yard from a single ceiling "
                "mount on the storage barn, and four G5 Bullets cover the "
                "perimeter fencing. Everything records to a Dream Machine "
                "Pro in a lockable comms cabinet inside the compound — "
                "footage never leaves the site, and there is no monthly "
                "cloud subscription."
            ),
            (
                "The first six weeks ran entirely on 4G failover because the "
                "fixed line hadn't been installed yet — recording is local, "
                "so the cameras don't care, and alerts still reached the "
                "site manager's phone over cellular. When the line went in, "
                "the system switched over without a visit."
            ),
            (
                "Because workplace ANPR is personal-data processing, the "
                "install shipped with the paperwork done: a drafted Data "
                "Protection Impact Assessment, compliant signage at the "
                "gate, and a one-page summary of what is recorded, for how "
                "long, and who can view it — filed with the site's H&S "
                "documentation."
            ),
        ],
    },
    {
        "slug": "littlewick-house",
        "portfolio_group": "home",
        "title": "LittleWick House — whole-property UniFi network",
        "tag": "Networking",
        "illustration": "networking",
        "summary": (
            "A large residential property in Maidenhead across four floors, "
            "plus a cellar, garage and separate annex. Eleven access points, "
            "three distribution switches, a Dream Machine Pro at the core, "
            "and three VLANs separating home, IoT and guest traffic — all "
            "on a single managed network with no dead spots."
        ),
        "stack": [
            "UniFi Dream Machine Pro",
            "Pro Max 24 PoE Switch",
            "11× U7-Pro / U7-Pro-Wall APs",
            "3× PoE Switches",
            "VLAN segmentation",
        ],
        "outcome": "Rock-solid Wi-Fi from loft to cellar to annex, with proper network segmentation and room to grow.",
        "featured": True,
        "detail": [
            (
                "Four floors of solid-wall construction, a cellar, a garage "
                "and a separate annex — the classic large-property problem. "
                "The owners had been through two mesh systems, both of which "
                "promised whole-home coverage and delivered a strong signal "
                "in the rooms that already had it."
            ),
            (
                "The survey drove the design: eleven access points (a mix of "
                "ceiling-mount U7-Pros and in-wall U7-Pro-Walls), each fed "
                "by its own Cat6 run back to one of three PoE distribution "
                "switches, with a Dream Machine Pro at the core. Three VLANs "
                "separate the family's devices, the smart-home kit and guest "
                "traffic, so a compromised IoT gadget can't see a laptop."
            ),
            (
                "Every run is labelled at both ends, the patch panel matches "
                "the as-built diagram, and the handover pack documents every "
                "AP location, VLAN and credential — so any competent "
                "engineer could pick the system up cold."
            ),
        ],
    },
    {
        "slug": "paws-4-thought-dogs",
        "portfolio_group": "software",
        "title": "Paws 4 Thought Dogs — small business website",
        "tag": "Marketing site",
        "illustration": "development",
        "summary": (
            "A polished, SEO-friendly website for a local dog-walking business, "
            "with booking enquiries, gallery and Google Business integration."
        ),
        "stack": ["Static site", "Custom CSS", "Caddy + Docker", "Hetzner VPS"],
        "outcome": "First-page Google ranking for local search within 6 weeks.",
        "featured": False,
    },
    {
        "slug": "paws-4-thought-dogs-app",
        "portfolio_group": "software",
        "title": "Paws 4 Thought Dogs — mobile app",
        "tag": "Mobile app",
        "illustration": "development",
        "summary": (
            "A two-sided iOS app for the same Berkshire dog-daycare business. "
            "Owners get a daily photo and video feed of their dogs, book "
            "boarding, manage dog profiles and message staff directly. Staff "
            "get a dashboard for daily assignments, request approvals, "
            "transport tracking and compatibility notes — all synced to a "
            "Django backend with offline-first caching for use in the field."
        ),
        "stack": [
            "Flutter",
            "Django REST Framework",
            "PostgreSQL",
            "Push notifications",
            "Offline cache (Hive)",
        ],
        "outcome": "Live on the App Store. iPhone, iPad, Mac (M1+) and Apple Vision supported.",
        "featured": False,
    },
    {
        "slug": "mojo-and-co",
        "portfolio_group": "software",
        "title": "Mojo and Co — dog grooming business app",
        "tag": "Mobile app",
        "illustration": "development",
        "summary": (
            "A bespoke iOS and Android app for a one-groomer dog grooming "
            "business. Staff get the whole business in one place: client and "
            "dog records, a searchable dog list, a time-axis diary, groom "
            "phase timers, photos, invoicing and an equipment register. "
            "Clients get their own details and bookings, can request an "
            "appointment and fill in the intake form online instead of on "
            "paper."
        ),
        "stack": [
            "Flutter",
            "Django REST Framework",
            "PostgreSQL",
            "Face ID / fingerprint unlock",
            "Docker + Caddy on Hetzner",
        ],
        "outcome": (
            "Live on iOS and Android, with a backend that deploys itself on "
            "every push. Paper client cards, dog cards and intake forms "
            "retired in favour of one app the groomer and her clients share."
        ),
        "featured": False,
        "detail": [
            (
                "Mojo and Co is a one-person grooming business run from three "
                "paper forms: a client card, a dog card and an intake sheet "
                "with the policies a new owner agrees to. The brief was to "
                "put the whole thing on the groomer's phone without losing "
                "the working notes that make a small business run — which "
                "dogs need a firm hand, which owners like a chat, who still "
                "needs a leaflet — and to give clients a way to see their "
                "own bookings and ask for new ones without a phone call."
            ),
            (
                "The staff side is built around the diary: a time-axis day "
                "and week view you swipe through, with every breed's typical "
                "groom time and price seeded as a reference sheet the "
                "groomer can edit. Blocked-out time (lunch, a vet run, a "
                "week away) draws as a hatched band under the bookings and "
                "refuses client requests that land on it. Booking two dogs "
                "from one household goes in as a single visit with one "
                "length, so the diary shows how long the groomer will really "
                "be with them. Groom phase timers, per-visit photos and a "
                "groom report for every appointment sit on the dog's "
                "profile, alongside a five-grade handling scale whose "
                "wording the groomer owns."
            ),
            (
                "Two audiences share one codebase, so the access rules got "
                "the most attention. A client can only ever reach their own "
                "records; staff-only fields such as temperament notes and "
                "private client notes are stripped from every client-facing "
                "payload at the serializer layer, and clients can read but "
                "never edit or delete the rows they can see. Each of those "
                "is a separate layer with its own tests, because one of them "
                "on its own was found wanting during development."
            ),
            (
                "Signing in works with a username or an email, password "
                "resets are self-service, and the app can lock behind Face "
                "ID or a fingerprint per account. The backend runs in Docker "
                "behind Caddy on a Hetzner host and deploys itself on every "
                "push to main once the test suite passes, with an automatic "
                "rollback if the health check fails. App releases are cut "
                "from a git tag: Xcode Cloud builds it, and a workflow "
                "writes the release notes from the changelog and submits it "
                "for review."
            ),
        ],
    },
    {
        "slug": "global-news-map",
        "portfolio_group": "software",
        "title": "Global News Map — live map of wars and conflicts in the news",
        "tag": "Web app · AI",
        "illustration": "development",
        "live_url": "https://globalnewsmap.org/",
        "summary": (
            "A public 3D globe tracking armed conflicts worldwide, refreshed "
            "every 30 minutes. A self-hosted AI model turns reporting from "
            "established news outlets into conflicts, parties, developments "
            "and attacks, and every item is checked against the article it "
            "cites before it goes on the map."
        ),
        "stack": [
            "Python + uvicorn",
            "Self-hosted LLM (gpt-oss-120b)",
            "MapLibre GL globe",
            "SQLite",
            "Docker + Caddy on Hetzner",
        ],
        "outcome": (
            "Live at globalnewsmap.org, updating itself every 30 minutes "
            "with no one at the keyboard, on an open-source codebase."
        ),
        "featured": False,
        "detail": [
            (
                "Global News Map answers a simple question — where is fighting "
                "happening right now, and what changed today? — on a spinning "
                "globe. Each conflict has a status (escalating, active, easing, "
                "ceasefire or frozen), a short summary, its latest "
                "developments and a page of its own, and every item shows how "
                "many independent outlets reported it."
            ),
            (
                "Every half hour the pipeline reads a set of established news "
                "outlets and passes the articles to a large language model "
                "running on our own hardware, not a paid cloud API. The model "
                "pulls out conflicts, parties, developments and attacks. Then "
                "each new item is re-read against the full text of the "
                "article it cites and dropped if the article doesn't say it. "
                "That check is what keeps an AI news digest honest."
            ),
            (
                "Around the core map sit data layers from public sources: "
                "GDELT actor links, occupied territory in Ukraine, military "
                "aircraft and ships (deliberately delayed), travel-advice "
                "shading, and separate cyber and weather modes. The basemap, "
                "relief tiles and fonts are all served locally."
            ),
            (
                "The heavy lifting runs on a GPU machine that pushes a "
                "database snapshot after each refresh; the public server "
                "only serves the map, in Docker behind Caddy on a Hetzner "
                "host. Every page is server-rendered with its own Open Graph "
                "tags, structured data and sitemap entry, so individual "
                "conflicts can be found in search."
            ),
        ],
    },
]


# --- Website demos ---
# Standalone, fully-designed one-page demo sites for fictional local businesses,
# shown on /portfolio/ so prospects can click through and experience the kind of
# website we'd build for them. Each "template" is a self-contained HTML document
# (it does NOT extend base.html and does NOT load site.css) so every demo can look
# genuinely different. The businesses are fictional and the pages are noindex.

WEBSITE_DEMOS = [
    {
        "slug": "maple-and-vine",
        "name": "The Maple & Vine",
        "industry": "Restaurant · Marlow",
        "tagline": "Seasonal British bistro on the high street — menus, story and table bookings.",
        "accent": "#9a3b2e",
        "thumb": "https://images.pexels.com/photos/31517300/pexels-photo-31517300.jpeg?auto=compress&cs=tinysrgb&w=800",
        "template": "showcase/maple_and_vine.html",
    },
    {
        "slug": "riverside-strength",
        "name": "Riverside Strength",
        "industry": "Fitness studio · Maidenhead",
        "tagline": "Bold strength-and-conditioning gym with class timetable and membership pricing.",
        "accent": "#e4572e",
        "thumb": "https://images.pexels.com/photos/3837781/pexels-photo-3837781.jpeg?auto=compress&cs=tinysrgb&w=800",
        "template": "showcase/riverside_strength.html",
    },
    {
        "slug": "thames-valley-gardens",
        "name": "Thames Valley Gardens",
        "industry": "Landscaping · Henley",
        "tagline": "Garden design and grounds care — services, planting gallery and free site visits.",
        "accent": "#3f7d4e",
        "thumb": "https://images.pexels.com/photos/7174105/pexels-photo-7174105.jpeg?auto=compress&cs=tinysrgb&w=800",
        "template": "showcase/thames_valley_gardens.html",
    },
    {
        "slug": "marlow-dental-care",
        "name": "Marlow Dental Care",
        "industry": "Dental practice · Marlow",
        "tagline": "Calm, modern dentistry — treatments, plans and online appointment requests.",
        "accent": "#2f80c2",
        "thumb": "https://images.pexels.com/photos/3845553/pexels-photo-3845553.jpeg?auto=compress&cs=tinysrgb&w=800",
        "template": "showcase/marlow_dental_care.html",
    },
    {
        "slug": "frame-and-field",
        "name": "Frame & Field",
        "industry": "Photographer · Thames Valley",
        "tagline": "Minimal monochrome portfolio for a wedding and portrait photographer.",
        "accent": "#111111",
        "thumb": "https://images.pexels.com/photos/18398510/pexels-photo-18398510.jpeg?auto=compress&cs=tinysrgb&w=800",
        "template": "showcase/frame_and_field.html",
    },
]


# --- FAQ data ---
# Shown on the home page and (subset) on service pages. Also rendered into
# FAQPage JSON-LD so Google can show them as rich results / featured snippets.
# Keep answers short, plain-English, keyword-rich without keyword stuffing.

FAQS_GENERAL = [
    {
        "q": "What areas do you cover?",
        "a": (
            "We're based in Marlow and cover the Thames Valley — Marlow, "
            "Maidenhead, Henley-on-Thames, Beaconsfield, Bourne End, "
            "Cookham and High Wycombe. We'll travel further across "
            "Buckinghamshire and Berkshire by arrangement."
        ),
    },
    {
        "q": "How much does a Wi-Fi installation cost?",
        "a": (
            "The cost depends on how many access points your home needs, "
            "the cable runs to reach them and the installation work involved. "
            "We check the layout and cable routes at a free quotation survey, "
            "then give you a fixed written price covering equipment, cabling "
            "and labour, with VAT clearly shown."
        ),
    },
    {
        "q": "How long does an installation take?",
        "a": (
            "A standard home Wi-Fi install is usually 1–2 days on site once "
            "we've finished the survey and ordered kit. Whole-property "
            "networks with structured cabling can run to 5–10 days, often "
            "split across visits so we work around your routine. We agree "
            "the schedule up-front and stick to it."
        ),
    },
    {
        "q": "Do I have to sign up to a care plan?",
        "a": (
            "No. Every install comes with 30 days of post-install support "
            "as standard. Care plans are optional from there — they're for "
            "clients who want monitoring, faster response, and someone who "
            "knows the system on call. From £75/month + VAT for homes "
            "or £25/user/month for small businesses."
        ),
    },
    {
        "q": "Why UniFi instead of consumer mesh kit?",
        "a": (
            "Mesh can work well in the right layout. Thick walls, awkward "
            "cable routes and outbuildings need a considered design, though. "
            "We survey the property and use wired access points where practical "
            "for consistent coverage, with UniFi diagnostics to help maintain "
            "it. We recommend the equipment your home needs."
        ),
    },
    {
        "q": "Will my CCTV footage be stored in the cloud?",
        "a": (
            "Not unless you specifically want it to be. We default to "
            "UniFi Protect, which records to a small NVR at your house. "
            "No monthly subscription, no third-party AI looking through "
            "your footage, and it keeps working when your broadband doesn't."
        ),
    },
]


# Networking-specific FAQs, used on the Wi-Fi service page.
FAQS_NETWORKING = [
    {
        "q": "Will UniFi work in my period property?",
        "a": (
            "Yes — and we design specifically for older houses. Lath-and-"
            "plaster walls, foil-backed insulation and thick masonry "
            "absorb Wi-Fi, so the answer is more access points placed "
            "correctly, fed by wired Cat6 — not a bigger mesh kit. We've "
            "done Georgian, Victorian and listed properties around Marlow "
            "and Henley."
        ),
    },
    {
        "q": "Do I need to run cables everywhere?",
        "a": (
            "We run Cat6 from a central comms cupboard to each access "
            "point and camera. Where the loft is accessible we drop down "
            "the walls; where it isn't, we use existing voids, conduits, "
            "or surface-mount trunking discreetly. We plan all the runs "
            "in the site survey so you see exactly what's going where "
            "before we drill anything."
        ),
    },
    {
        "q": "Can you cover the garden and outbuildings?",
        "a": (
            "Yes. Outdoor APs, point-to-point links to garden offices and "
            "annexes, and weatherproof CCTV coverage are part of what we "
            "design. We've done pool houses, stable blocks, garden offices "
            "and large gardens across the Thames Valley."
        ),
    },
]


# Security-specific FAQs, used on the Physical Security service page.
FAQS_SECURITY = [
    {
        "q": "Is the CCTV recorded in the cloud?",
        "a": (
            "Not by default. UniFi Protect records to an NVR at your "
            "property, so footage stays with you. No monthly subscription "
            "and no third-party AI rifling through your footage. We can "
            "add encrypted off-site backup as an option if you want it."
        ),
    },
    {
        "q": "Do the cameras work in the dark?",
        "a": (
            "We choose cameras for the available light and the detail you need "
            "to see. Infrared and low-light colour capabilities vary by model; "
            "your quote specifies the equipment and detection features."
        ),
    },
    {
        "q": "Can I view it on my phone?",
        "a": (
            "Yes — secure remote viewing through the UniFi Protect app on "
            "iOS and Android. We configure account access and two-factor "
            "authentication and explain how remote viewing works. An internet "
            "connection is needed for viewing away from home."
        ),
    },
]


# AI-cameras FAQs, used on the AI camera systems service page.
FAQS_AI_CAMERAS = [
    {
        "q": "Does the AI run in the cloud?",
        "a": (
            "No. The cameras we install carry their own neural-processing "
            "hardware — person, vehicle, package, animal and number-plate "
            "detection all run on the camera itself. Your video stream is "
            "never shipped to a third party for analysis, and the system "
            "works fully even when your broadband is down."
        ),
    },
    {
        "q": "How accurate is the number plate recognition (ANPR)?",
        "a": (
            "On UniFi AI Pro and AI LPR cameras, plate capture is reliable "
            "for typical UK gate speeds (under ~30 mph) with the camera "
            "positioned and aimed correctly during the site survey. We "
            "design the install around the angle and distance the model "
            "needs, not the convenience of an existing mounting point — "
            "which is the difference between 95%+ readable captures and "
            "the cheap kit that misses half the plates."
        ),
    },
    {
        "q": "Can the cameras be set to only record at certain times?",
        "a": (
            "Yes — every install ships with recording schedules and "
            "geofence arming configured before handover, per camera. "
            "Site cameras can be off during the working day and on "
            "out-of-hours; internal cameras can be off when family or "
            "staff phones are inside the geofence and on automatically "
            "when everyone has left. We agree the pattern with you up "
            "front and document it in the handover pack."
        ),
    },
    {
        "q": "Do I need an ICO registration for ANPR on a building site?",
        "a": (
            "If you're processing personal data via CCTV in a workplace "
            "or commercial setting — which ANPR is — yes, you should be "
            "registered with the ICO, have a Data Protection Impact "
            "Assessment, and display compliant signage. We draft the "
            "DPIA, supply the signage and hand over a one-page summary "
            "of what's recorded, for how long, and who can see it as "
            "part of the install package."
        ),
    },
    {
        "q": "Can family members watch the cameras from their phones?",
        "a": (
            "Yes — we set up the UniFi Protect app on each authorised "
            "phone with two-factor authentication mandatory, and each "
            "viewer gets their own named login (not a shared password). "
            "Remote viewing goes through the vendor's encrypted relay or "
            "your own VPN — we never open ports on your firewall."
        ),
    },
    {
        "q": "Will the cameras work if the internet goes down?",
        "a": (
            "Yes. Recording happens locally on a Network Video Recorder "
            "at your property, not in the cloud, so footage keeps being "
            "captured even when the WAN is offline. On sites with poor "
            "broadband we add a 4G failover so remote alerts still get "
            "through; the recording itself never stops."
        ),
    },
    {
        "q": "Can you do fall detection or medical alerts?",
        "a": (
            "Honestly — no, not as a medical-grade product. AI cameras "
            "can flag unusual events like a person remaining motionless, "
            "but a camera is not a medical alarm and shouldn't be sold as "
            "one. For households where someone needs reliable fall or "
            "medical-emergency response, we'll happily build a "
            "monitoring system for peace of mind — and we'll insist you "
            "pair it with a dedicated telecare device (a Lifeline pendant "
            "or equivalent) for the medical side."
        ),
    },
]



# Construction / trade FAQs, used on the builders & construction page.
# NOTE for Marco: the insurance answer deliberately doesn't state a cover
# figure — add the £ amount once you've confirmed it with the policy.
FAQS_AUTOMATION = [
    {
        "q": "I've moved into a house with smart kit I don't understand. Can you help?",
        "a": (
            "Yes — this is one of the most common calls we get. We come "
            "out, work out what's actually installed (thermostats, "
            "underfloor heating controllers, lighting, blinds, cameras, "
            "hubs), get it under your control, and leave you a plain-"
            "English note of what everything is and how to use it. If the "
            "previous owners took a hub or a controller with them, we "
            "source a replacement and set it up."
        ),
    },
    {
        "q": "Do you only work with Home Assistant?",
        "a": (
            "No. We build new systems around Home Assistant because it's "
            "local, private and doesn't lock you into one brand, but we "
            "set up, fix and take over whatever is already in the house — "
            "Heatmiser, Hive, Nest, Tado, Hue, Lutron, SmartThings, Ring, "
            "Sonos, and plenty more. You don't have to rip anything out to "
            "get our help."
        ),
    },
    {
        "q": "Can you set up smart thermostats and underfloor heating controls?",
        "a": (
            "Yes. Zoned underfloor heating and multi-room thermostats are a "
            "regular job for us — pairing the thermostats to the wiring "
            "centre or hub, naming the zones sensibly, setting schedules "
            "that match how you live, and adding app control where the "
            "system supports it. We'll also tell you honestly if the "
            "controller you've got isn't worth keeping."
        ),
    },
    {
        "q": "Something that used to work has stopped. Is that the kind of thing you fix?",
        "a": (
            "Yes. Automations that stopped firing after a firmware update, "
            "a hub that's been discontinued, a voice assistant that can't "
            "see the lights any more, devices that dropped off the Wi-Fi — "
            "we diagnose the cause and fix it, and where the honest answer "
            "is \"replace it\", we say so before spending your money."
        ),
    },
    {
        "q": "Do I need a full smart home to use you?",
        "a": (
            "No. A single thermostat, one room of lighting, or a doorbell "
            "that won't pair is a perfectly good reason to call. Small "
            "jobs are quoted as small jobs."
        ),
    },
    {
        "q": "Do you design bespoke, whole-house home automation systems?",
        "a": (
            "Yes. For larger homes, renovations and new builds we design "
            "the whole system from the wiring up — heating zones, lighting "
            "scenes, blinds, gates, cameras and voice control on one local "
            "dashboard — and install it in stages that fit the build "
            "programme, each at a fixed price. Because it runs in your "
            "house rather than on a vendor's cloud it stays fast and "
            "private, and it never acquires a monthly fee."
        ),
    },
]


FAQS_CONSTRUCTION = [
    {
        "q": "Can you install site cameras for just the duration of the build?",
        "a": (
            "Yes — that's the normal arrangement. We install at site "
            "set-up, you pay a fixed monthly price for the duration of "
            "the programme, and at the end we either decommission the "
            "kit or move it straight to your next site. Multi-site "
            "builders run the same system from compound to compound."
        ),
    },
    {
        "q": "Do you work alongside our electrician and other trades?",
        "a": (
            "All the time. On pre-wire jobs we issue first-fix drawings "
            "and containment requirements so your electrician can pull "
            "alongside their own runs if preferred, or we do the pull "
            "ourselves and stay out of their way. Either way we "
            "terminate, test and certify every run, and we fit around "
            "the build programme — first fix before plasterboard, "
            "second fix at decoration."
        ),
    },
    {
        "q": "How does per-plot pricing work on a development?",
        "a": (
            "We quote a fixed price per plot type from your drawings — "
            "one figure for each house type covering cabling, "
            "containment, comms enclosure, access points and any CCTV "
            "or door-entry pre-wire. The same figure then repeats "
            "across every plot of that type, so your QS can put a "
            "clean number in the cost plan without re-quoting each unit."
        ),
    },
    {
        "q": "Who handles the ICO and DPIA paperwork for site ANPR?",
        "a": (
            "We do, as part of the install package. Workplace CCTV with "
            "ANPR needs ICO registration, a Data Protection Impact "
            "Assessment, compliant signage and a retention policy. We "
            "draft the DPIA, supply the signage, and hand over a "
            "one-page record of what's recorded, for how long, and who "
            "can see it — ready for your H&S file."
        ),
    },
    {
        "q": "What do we get at handover?",
        "a": (
            "As-built documentation: labelled and tested cable runs, a "
            "network diagram, camera schedules, credentials, and a "
            "plain-English handover pack — per plot on developments. "
            "Nothing is locked to us; any competent engineer could pick "
            "the system up from the pack alone."
        ),
    },
    {
        "q": "Can you provide RAMS and proof of insurance?",
        "a": (
            "Yes. We produce site-specific risk assessments and method "
            "statements for every job, and we carry public liability "
            "insurance — certificates and RAMS are available for your "
            "records before we arrive on site. If your procurement "
            "process needs anything else, ask and we'll sort it."
        ),
    },
]


JOB_ROLES = [
    {
        "key": "network",
        "title": "UniFi Network Engineer",
        "summary": "Design and deploy UniFi networks for homes and small businesses across the Thames Valley.",
        "responsibilities": [
            "Plan and install UniFi Wi-Fi, switching and gateway kit on residential and small-business sites",
            "Configure VLANs, firewall rules, guest networks and Protect CCTV — carefully segmented, thoroughly documented",
            "Commission, label and hand-over networks with clean as-built documentation",
            "Triage and resolve client issues remotely (UniFi Site Manager) and on-site",
        ],
        "ideal": [
            "Hands-on UniFi experience — Dream Machines, switches, APs, Protect",
            "Comfortable reading floor plans and planning AP placement for coverage",
            "Working knowledge of VLANs, DHCP, DNS and basic firewall rules",
            "Tidy worker — cable management is a craft, not an afterthought",
        ],
        "logistics": "Based in Marlow / Maidenhead. Driving licence and own transport essential. Mix of on-site and remote work.",
    },
    {
        "key": "infrastructure",
        "title": "Infrastructure Engineer — Cable Installations",
        "summary": "First-fix and second-fix structured cabling for residential and small-commercial UniFi installations.",
        "responsibilities": [
            "Pull and terminate Cat6/Cat6a runs through lofts, voids, conduit and trunking",
            "Install and patch keystones, faceplates and patch panels — labelled and tested",
            "Mount APs, CCTV cameras, switches and small comms cabinets",
            "Work alongside the network engineer to turn a design into a clean, working install",
        ],
        "ideal": [
            "Proven structured-cabling experience (Cat5e/Cat6/Cat6a) and confident with a Fluke or similar tester",
            "Good with power tools, ladders and access equipment — H&S aware",
            "ECS / CSCS / IPAF tickets a bonus, not essential",
            "Pride in finished work and a willingness to do it right the first time",
        ],
        "logistics": "Field-based across Marlow, Maidenhead, Henley and the Thames Valley. Driving licence and own transport essential.",
    },
    {
        "key": "cyber",
        "title": "Cyber Security Engineer",
        "summary": "Harden the networks we build and help small-business clients reach Cyber Essentials and beyond.",
        "responsibilities": [
            "Design and review firewall, VLAN and remote-access policies on UniFi gateways and cloud services",
            "Run vulnerability scans, patch reviews and config audits for client networks and endpoints",
            "Support clients through Cyber Essentials and Cyber Essentials Plus certification",
            "Investigate and triage incidents — phishing, account compromise, suspicious traffic — and lead the response",
            "Tighten Microsoft 365 / Google Workspace tenants: MFA, conditional access, mailbox rules, retention",
        ],
        "ideal": [
            "Solid grounding in network security fundamentals (firewalls, segmentation, IDS/IPS, VPNs)",
            "Hands-on with at least one EDR / endpoint suite and one cloud-identity platform (Entra ID, Google Workspace)",
            "Comfortable explaining risk in plain English to non-technical business owners",
            "Relevant cert (CompTIA Security+, BTL1, SC-200, OSCP) helpful but practical experience matters more",
            "DBS-friendly — some clients require it",
        ],
        "logistics": "Hybrid — mostly remote with site visits across Marlow, Maidenhead, Henley and the Thames Valley. Driving licence preferred.",
    },
]


# --- Page tables -----------------------------------------------------------
#
# The service, area and thanks pages were six, four and three near-identical
# view functions. They are described here as data and rendered by the generic
# helpers in views.py.
#
# Values that look derivable but are NOT:
#   * "active" — service_security and automation have their own top-level
#     nav slots ("security", "automation"); every other service page is
#     "services".
#   * "service_type" — ai_cameras and security both use "CCTV Installation".
#   * "template" — services/overview.html doesn't fit services/<key>.html.
#   * "faqs" — two service pages (development, support) deliberately have
#     none. Omit the key; do not
#     default it, or those pages grow a visible FAQ block and a FAQPage
#     JSON-LD node.
#
# URL names, not paths: views.py reverses them at request time.

SERVICE_PAGES = {
    "networking": {
        "template": "services/networking.html",
        "active": "services",
        "url_name": "service_networking",
        "crumb": "Wi-Fi & Networking",
        "page_title": "UniFi Wi-Fi Installation for Large Homes | Luma Tech",
        "page_description": (
            "Professionally engineered UniFi Wi-Fi for large and period homes "
            "across the Thames Valley. Wired access points, fixed-price "
            "quotes based on your property and cable routes."
        ),
        "service_name": "Wi-Fi & Networking",
        "service_type": "Wi-Fi Installation",
        "service_description": (
            "UniFi Wi-Fi and network design, installation and management "
            "for homes and small businesses across Marlow, Maidenhead, "
            "Henley-on-Thames and the wider Thames Valley."
        ),
        "area_anchor": "Wi-Fi installation in {town}",
        "faqs": FAQS_NETWORKING,
    },
    "security": {
        "template": "services/security.html",
        # Physical Security has its own nav entry — not the "services" slot.
        "active": "security",
        "url_name": "service_security",
        "crumb": "Physical Security",
        # No town names: /areas/<town>/ owns "[service] [town]" queries, this
        # page owns the ungeographic head term. Naming three towns here had it
        # bidding against three area pages at once — see docs in CLAUDE.md.
        "page_title": "CCTV, Access Control & Alarm Installation | Luma Tech",
        "page_description": (
            "UniFi Protect CCTV, access control and intruder alarms for homes "
            "and businesses across the Thames Valley. Footage stays on your "
            "kit — no cloud subscription required."
        ),
        "service_name": "Physical Security",
        "service_type": "CCTV Installation",
        "service_description": (
            "UniFi Protect CCTV, access control, intruder alarms and network "
            "hardening for homes and businesses across the Thames Valley."
        ),
        "area_anchor": "CCTV installation in {town}",
        # No FAQs on the hub: FAQS_SECURITY is entirely about CCTV and now
        # lives on the /services/cctv/ child. Two pages emitting the same
        # FAQPage schema would compete for the same rich result.
    },
    # --- Children of the /services/security/ hub -------------------------
    # The hub keeps its URL and its inbound links; these three take the
    # specific head terms it was trying to hold all at once. No existing URL
    # moves, so no redirects are needed.
    "cctv": {
        "template": "services/cctv.html",
        "active": "security",
        "url_name": "service_cctv",
        "crumb": "CCTV Installation",
        "parent": "security",
        "page_title": "CCTV Installation — UniFi Protect, No Cloud Fees | Luma Tech",
        "page_description": (
            "UniFi Protect CCTV installation for homes and businesses across "
            "the Thames Valley. Footage records to your property, on-device "
            "smart detection, no monthly cloud subscription."
        ),
        "service_name": "CCTV Installation",
        "service_type": "CCTV Installation",
        "service_description": (
            "UniFi Protect CCTV design and installation with local recording "
            "and on-device person, vehicle and package detection, for homes "
            "and businesses across the Thames Valley."
        ),
        "area_anchor": "CCTV installation in {town}",
        "faqs": FAQS_SECURITY,
    },
    "access_control": {
        "template": "services/access_control.html",
        "active": "security",
        "url_name": "service_access_control",
        "crumb": "Access Control",
        "parent": "security",
        "page_title": "Access Control Installation — Door Entry & Gates | Luma Tech",
        "page_description": (
            "Commercial-grade access control across the Thames Valley: door "
            "readers, phone-based unlocks, gate intercoms and visitor codes, "
            "on the same dashboard as your network and CCTV."
        ),
        "service_name": "Access Control",
        "service_type": "Access Control Installation",
        "service_description": (
            "Door entry, gate intercoms, phone-based unlocks and visitor "
            "management for businesses and shared sites across the Thames "
            "Valley, integrated with the network and CCTV."
        ),
        "area_anchor": "Access control installation in {town}",
    },
    "alarms": {
        "template": "services/alarms.html",
        "active": "security",
        "url_name": "service_alarms",
        "crumb": "Intruder Alarms",
        "parent": "security",
        "page_title": "Intruder Alarm Installation & Monitoring | Luma Tech",
        "page_description": (
            "Intruder alarm installation across the Thames Valley — door and "
            "window contacts, motion and glass-break sensors, auto-arming, "
            "camera snapshots on alarm and cellular backup."
        ),
        "service_name": "Intruder Alarms",
        "service_type": "Alarm Installation",
        "service_description": (
            "Intruder alarm design, installation and monitoring for homes and "
            "businesses across the Thames Valley, integrated with the same "
            "dashboard as the CCTV and network."
        ),
        "area_anchor": "Intruder alarm installation in {town}",
    },
    "development": {
        "template": "services/development.html",
        "active": "services",
        "url_name": "service_development",
        "crumb": "App & Web Development",
        "page_title": "Mobile App & Website Development | Luma Tech",
        "page_description": (
            "Custom websites, web apps and iOS/Android apps built and "
            "supported in-house from Marlow, Buckinghamshire."
        ),
        "service_name": "App & Web Development",
        "service_type": "Software Development",
        "service_description": (
            "Custom websites, web applications and mobile apps built and "
            "supported in-house from Marlow, Buckinghamshire."
        ),
        "area_anchor": "Website and app development in {town}",
    },
    "automation": {
        "template": "services/automation.html",
        # Own top-level nav slot, like service_security.
        "active": "automation",
        "url_name": "service_automation",
        "crumb": "Smart Home",
        # Was "Smart Home Installer — Marlow, Henley, Maidenhead": that title
        # put this page at position 44 for "smart home company henley on
        # thames" while /areas/henley/ sat at 15.8 for the same query.
        # Search Console (Sep 2026): this page draws the most impressions on
        # the site but sat at position ~70, matched to "home automation
        # installation services" and similar. The title now carries that
        # head term. Still no town names — see the search-intent rule above.
        "page_title": "Home Automation & Smart Home Installation, Setup & Repair | Luma Tech",
        "page_description": (
            "Home automation installation in the Thames Valley: bespoke "
            "whole-house systems, heating and lighting setup, and repair or "
            "takeover of what's already installed."
        ),
        "service_name": "Home Automation & Smart Home Installation",
        "service_type": "Home Automation Installation",
        "service_description": (
            "Home automation and smart home installation, setup and repair "
            "for homes across the Thames Valley — bespoke local-first "
            "systems built around Home Assistant, plus setup, "
            "troubleshooting and takeover of any existing thermostats, "
            "heating controls, lighting and hubs."
        ),
        "area_anchor": "Smart home installation in {town}",
        "faqs": FAQS_AUTOMATION,
    },
    "ai_cameras": {
        "template": "services/ai_cameras.html",
        "active": "services",
        "url_name": "service_ai_cameras",
        "crumb": "AI Camera Systems",
        "page_title": "AI Camera Systems — ANPR, Smart CCTV, Privacy-First | Luma Tech",
        "page_description": (
            "AI cameras done right across the Thames Valley. ANPR for "
            "construction sites, smart home & family monitoring, scheduled "
            "and geofenced recording. Footage stays on your kit."
        ),
        "service_name": "AI Camera Systems",
        "service_type": "AI Camera & ANPR Installation",
        "service_description": (
            "AI camera systems with on-device person, vehicle, package, "
            "animal and number-plate recognition. Designed for "
            "construction sites, homes and small businesses across the "
            "Thames Valley. Scheduled recording, geofenced arming, on-site "
            "storage — no third-party cloud."
        ),
        "area_anchor": "AI cameras and ANPR in {town}",
        "faqs": FAQS_AI_CAMERAS,
    },
    "support": {
        "template": "services/support.html",
        "active": "services",
        "url_name": "service_support",
        "crumb": "Support & Maintenance",
        "page_title": "IT Support & Care Plans, Bucks & Berks | Luma Tech",
        "page_description": (
            "Three care-plan tiers with monitoring, response targets and a "
            "real human. Serving homes and businesses across the Thames Valley."
        ),
        "service_name": "Support & Maintenance",
        "service_type": "IT Support",
        "service_description": (
            "Ongoing IT support and care plans for homes and small "
            "businesses across the Thames Valley."
        ),
        "area_anchor": "IT support in {town}",
    },
}


# Town landing pages.
#
# Search-intent rule, applied here and in SERVICE_PAGES: an area page owns the
# "[service] [town]" queries; the matching /services/<x>/ page owns the
# ungeographic head term. That is why no page_title in SERVICE_PAGES names a
# town any more, and why every page_title here does.
#
# Google treats town-name-swapped boilerplate as doorway pages, so four fields
# below are required to be genuinely town-specific and are enforced by
# ``core.checks.area_pages_have_local_detail``:
#
#   local_areas       — named neighbourhoods, villages and roads we actually
#                       cover from this town. Not the town itself.
#   housing_stock     — what the building fabric here does to a network, in
#                       terms that only apply to this town.
#   service_emphasis  — which service leads in this town and why.
#   example_jobs      — real jobs, described without naming the client.
#                       NEVER invent these. A "TODO:" entry is skipped by the
#                       template and reported by the deploy check.
#
# A "TODO:" prefix on any of these is a placeholder awaiting real local copy.

AREA_PAGES = {
    "marlow": {
        "template": "areas/marlow.html",
        "url_name": "area_marlow",
        "source": "area-marlow",
        "quote_label": "Marlow",
        "engineer_note": "based in Marlow",
        "survey_note": (
            "Site surveys typically within 5 working days for Marlow postcodes."
        ),
        "included": [
            "On-site survey",
            "Fixed-price proposal",
            "Plain-English documentation",
            "30 days post-install support",
        ],
        "also_serving": [
            {"url_name": "area_maidenhead", "label": "Maidenhead"},
            {"url_name": "area_henley", "label": "Henley-on-Thames"},
            {"url_name": "area_beaconsfield", "label": "Beaconsfield"},
            {"url_name": "area_high_wycombe", "label": "High Wycombe"},
        ],
        "also_serving_tail": "Bourne End, Cookham.",
        "schema_name": "Wi-Fi, CCTV and Smart Home Installation in Marlow",
        "schema_description": (
            "Local Marlow engineer for Wi-Fi installation, CCTV, smart-home "
            "design and ongoing IT support — for homes and small businesses "
            "across Marlow and Marlow Bottom."
        ),
        "town": "Marlow",
        # Was "Wi-Fi, CCTV & IT Support in Marlow", which omitted "smart home"
        # entirely while /areas/henley/ ranked 15.8 for a smart-home query on
        # the strength of having it in the title.
        "page_title": "Wi-Fi, CCTV & Smart Home Installation in Marlow | Luma Tech",
        "page_description": (
            "UniFi Wi-Fi, CCTV and smart-home installation for period and "
            "larger homes in Marlow, Marlow Bottom, Little Marlow and Bisham. "
            "Local engineer, fixed-price quotes."
        ),
        "h1_lead": "Wi-Fi, CCTV and smart home installation in",
        "local_areas": [
            "Marlow High Street",
            "Marlow Bottom",
            "Munday Dean",
            "Quarry Wood",
            "Little Marlow",
            "Bisham",
        ],
        "housing_stock": (
            "Period stock around the High Street and Quarry Wood — thick "
            "walls, lath-and-plaster, foil-backed insulation — alongside "
            "larger modern detached houses up the hill that are simply too "
            "big for a single router to cover."
        ),
        "service_emphasis": (
            "Whole-property Wi-Fi leads here, typically three to eleven "
            "access points depending on the size and shape of the property."
        ),
        "example_jobs": [
            "TODO: describe a real Marlow job — property type, what was "
            "wrong, what we installed, what changed. No client names.",
        ],
    },
    "maidenhead": {
        "template": "areas/maidenhead.html",
        "url_name": "area_maidenhead",
        "source": "area-maidenhead",
        "quote_label": "Maidenhead",
        "engineer_note": "based 15 minutes away in Marlow",
        "survey_note": (
            "Site surveys typically within 5 working days for Maidenhead postcodes."
        ),
        "included": [
            "On-site survey",
            "Fixed-price proposal",
            "Plain-English documentation",
            "30 days post-install support",
        ],
        "also_serving": [
            {"url_name": "area_marlow", "label": "Marlow"},
            {"url_name": "area_henley", "label": "Henley-on-Thames"},
            {"url_name": "area_beaconsfield", "label": "Beaconsfield"},
            {"url_name": "area_high_wycombe", "label": "High Wycombe"},
        ],
        "also_serving_tail": "Cookham, Bourne End.",
        "schema_name": "Wi-Fi, CCTV and Smart Home Installation in Maidenhead",
        "schema_description": (
            "Whole-property UniFi networks, CCTV and smart-home design for "
            "larger homes in Maidenhead — Furze Platt, Boyn Hill, Cox Green, "
            "Bray and Holyport."
        ),
        "town": "Maidenhead",
        "page_title": "Wi-Fi, CCTV & Smart Home Installation in Maidenhead | Luma Tech",
        "page_description": (
            "Whole-property UniFi networks, CCTV and smart-home installation "
            "for larger homes in Maidenhead, Bray, Furze Platt and Cox Green. "
            "Fixed-price quotes from a local engineer."
        ),
        "h1_lead": "Wi-Fi, CCTV and smart home installation in",
        "local_areas": [
            "Furze Platt",
            "Boyn Hill",
            "Cox Green",
            "Bray",
            "Holyport",
        ],
        "housing_stock": (
            "A lot of larger detached properties across Furze Platt, Boyn "
            "Hill, Cox Green, Bray and Holyport, plus a stock of period stone "
            "and brick around the High Street. Wide floorplans and thick walls "
            "can both leave rooms beyond the reliable range of an existing "
            "wireless network."
        ),
        "service_emphasis": (
            "Whole-property networks for large floorplans — the biggest "
            "installs we do, running to eleven access points and multiple "
            "distribution switches."
        ),
        "example_jobs": [
            "LittleWick House — four floors plus cellar, garage and a "
            "separate annex. Eleven access points, three distribution "
            "switches, a Dream Machine Pro at the core and three VLANs "
            "separating home, IoT and guest traffic.",
        ],
        # The only area page with a case study.
        "featured_case_slug": "littlewick-house",
    },
    "henley": {
        "template": "areas/henley.html",
        "url_name": "area_henley",
        "source": "area-henley",
        "quote_label": "Henley",
        "engineer_note": "based 15 minutes away in Marlow",
        "survey_note": (
            "Site surveys typically within 5 working days for Henley "
            "postcodes (RG9 and surrounding)."
        ),
        "included": [
            "On-site survey",
            "Fixed-price proposal",
            "Plain-English documentation",
            "30 days post-install support",
        ],
        "also_serving": [
            {"url_name": "area_marlow", "label": "Marlow"},
            {"url_name": "area_maidenhead", "label": "Maidenhead"},
            {"url_name": "area_beaconsfield", "label": "Beaconsfield"},
            {"url_name": "area_high_wycombe", "label": "High Wycombe"},
        ],
        "also_serving_tail": "Cookham, Bourne End.",
        "schema_name": "Wi-Fi, CCTV and Smart Home Installation in Henley-on-Thames",
        "schema_description": (
            "Wi-Fi, CCTV, access control and smart-home design for period "
            "homes and riverside properties across Henley-on-Thames, "
            "Remenham, Hambleden and Mill End."
        ),
        "town": "Henley-on-Thames",
        "page_title": (
            "Wi-Fi, CCTV & Smart Home Installation in Henley-on-Thames | Luma Tech"
        ),
        "page_description": (
            "Wi-Fi, CCTV, access control and smart home installation for "
            "period and riverside homes in Henley-on-Thames. Fixed-price "
            "quotes, site survey within the week."
        ),
        "h1_lead": "Wi-Fi, CCTV and smart home installation in",
        "local_areas": [
            "Remenham",
            "Hambleden",
            "Mill End",
            "Aston",
            "Bix",
            "Hart Street",
        ],
        "housing_stock": (
            "Georgian townhouses, Victorian semis and listed riverside "
            "boathouses in the town centre, where double-skin stone and "
            "cast-iron radiators absorb everything a single router puts out. "
            "Push out toward Remenham, Hambleden, Aston or up toward Bix and "
            "the houses get bigger and the floor plans more rambling."
        ),
        "service_emphasis": (
            "Period-property Wi-Fi where mounts and cable runs have to stay "
            "discreet on the façade — typically four to ten access points, "
            "often including a boathouse or garden office. The larger "
            "houses out toward Remenham, Hambleden and Bix increasingly "
            "want the whole house on one system — heating zones, lighting, "
            "blinds and gates — built local-first so it keeps working when "
            "the broadband doesn't."
        ),
        "example_jobs": [
            "TODO: describe a real Henley job — property type, what was "
            "wrong, what we installed, what changed. No client names.",
        ],
    },
    "beaconsfield": {
        "template": "areas/beaconsfield.html",
        "url_name": "area_beaconsfield",
        "source": "area-beaconsfield",
        "quote_label": "Beaconsfield",
        "engineer_note": "based 15 minutes away in Marlow",
        "survey_note": (
            "Site surveys typically within 5 working days for Beaconsfield "
            "postcodes (HP9 and surrounding)."
        ),
        # Beaconsfield alone promises a free survey and a 48h proposal.
        "included": [
            "Free on-site survey",
            "Fixed-price proposal in 48h",
            "Plain-English documentation",
            "30 days post-install support",
        ],
        "also_serving": [
            {"url_name": "area_marlow", "label": "Marlow"},
            {"url_name": "area_maidenhead", "label": "Maidenhead"},
            {"url_name": "area_henley", "label": "Henley-on-Thames"},
            {"url_name": "area_high_wycombe", "label": "High Wycombe"},
        ],
        "also_serving_tail": "Bourne End, Cookham.",
        "schema_name": "Wi-Fi, CCTV and Smart Home Installation in Beaconsfield",
        "schema_description": (
            "UniFi Wi-Fi, CCTV and smart-home installation for the larger "
            "homes and small businesses around Beaconsfield, Knotty Green, "
            "Holtspur and Forty Green."
        ),
        "town": "Beaconsfield",
        "page_title": "Wi-Fi, CCTV & Smart Home Installation in Beaconsfield | Luma Tech",
        "page_description": (
            "UniFi Wi-Fi, CCTV and smart-home installation for the larger "
            "homes and businesses around Beaconsfield, Knotty Green and "
            "Holtspur. Local Marlow engineer, fixed-price quotes."
        ),
        "h1_lead": "Wi-Fi, CCTV and smart home installation in",
        "local_areas": [
            "Beaconsfield Old Town",
            "Beaconsfield New Town",
            "Knotty Green",
            "Holtspur",
            "Forty Green",
        ],
        "housing_stock": (
            "Two distinct halves: the Old Town's period and listed stock, and "
            "the larger inter-war and modern detached houses spreading out "
            "through Knotty Green, Holtspur and Forty Green. The Old Town "
            "constrains where kit can go; the New Town simply has more floor "
            "area than one router can reach."
        ),
        "service_emphasis": (
            "An even split between homes and small businesses — networking "
            "and security together, with ongoing support behind them."
        ),
        "example_jobs": [
            "TODO: describe a real Beaconsfield job — property type, what was "
            "wrong, what we installed, what changed. No client names.",
        ],
    },
    "high_wycombe": {
        "template": "areas/high_wycombe.html",
        "url_name": "area_high_wycombe",
        "source": "area-high-wycombe",
        "quote_label": "High Wycombe",
        "engineer_note": "based 20 minutes away in Marlow",
        "survey_note": (
            "Site surveys typically within 5 working days for High Wycombe "
            "postcodes (HP10–HP15 and surrounding)."
        ),
        "included": [
            "On-site survey",
            "Fixed-price proposal",
            "Plain-English documentation",
            "30 days post-install support",
        ],
        "also_serving": [
            {"url_name": "area_marlow", "label": "Marlow"},
            {"url_name": "area_maidenhead", "label": "Maidenhead"},
            {"url_name": "area_henley", "label": "Henley-on-Thames"},
            {"url_name": "area_beaconsfield", "label": "Beaconsfield"},
        ],
        "also_serving_tail": "Bourne End, Cookham.",
        "schema_name": "Wi-Fi, CCTV and Smart Home Installation in High Wycombe",
        "schema_description": (
            "UniFi Wi-Fi, CCTV and smart-home installation for homes and "
            "small businesses across High Wycombe, Hazlemere, Downley and "
            "the surrounding Chiltern villages."
        ),
        "town": "High Wycombe",
        "page_title": "Wi-Fi, CCTV & Smart Home Installation in High Wycombe | Luma Tech",
        "page_description": (
            "UniFi Wi-Fi, CCTV and smart-home installation for homes and "
            "small businesses in High Wycombe, Hazlemere and Downley. Local "
            "Marlow engineer, fixed-price quotes."
        ),
        "h1_lead": "Wi-Fi, CCTV and smart home installation in",
        # Written from the town's documented building history rather than from
        # our own site visits — worth a read-through and a correction wherever
        # it does not match what we actually find in Wycombe lofts.
        "local_areas": [
            "Hazlemere",
            "Tylers Green",
            "Downley",
            "Totteridge",
            "Terriers",
            "Booker",
        ],
        "housing_stock": (
            "Three distinct problems in one town. The terraces east and west "
            "of the centre were thrown up for the furniture trade in the "
            "1800s — solid brick, small rooms, long narrow plans, and a "
            "router in the front room that never reaches the back bedroom. "
            "The estates on the valley slopes went up in the 1930s, 50s and "
            "60s and sprawl horizontally, which is a different problem "
            "again. Then the ridge villages — Hazlemere, Tylers Green, "
            "Downley — where the houses get larger, the plots get longer, "
            "and the garden office needs covering too."
        ),
        "service_emphasis": (
            "A broader mix than the riverside towns. Plenty of jobs here are "
            "two or three access points and proper cabling in a terrace "
            "rather than an eleven-AP install — and the town sits in the Wye "
            "valley with the Chilterns on both sides, so outdoor coverage "
            "and links to outbuildings need designing around the slope, not "
            "assumed."
        ),
        # Deliberately still a placeholder: we have no High Wycombe job we can
        # describe yet, and a made-up one is worse than none. Never rendered —
        # the view filters TODO entries out, so the section simply does not
        # appear. core.W005 keeps asking until there is a real one.
        "example_jobs": [
            "TODO: describe a real High Wycombe job — property or business "
            "type, what was wrong, what we installed, what changed. No "
            "client names.",
        ],
    },
}


# The AREA_PAGES fields that must be genuinely town-specific. Swap the town
# name in and these are what stop the page reading as boilerplate.
AREA_LOCAL_DETAIL_FIELDS = (
    "local_areas",
    "housing_stock",
    "service_emphasis",
    "example_jobs",
)

# The subset that decides whether a page is fit to be indexed at all.
#
# example_jobs is deliberately NOT in here. Named example jobs are the best
# proof a town page can carry and the check nags for them, but three of these
# pages have been live and indexed for months without any — gating indexing on
# a field they have never had would deindex working pages to enforce a
# standard invented after they shipped. These three are what actually
# distinguish one town page from another.
AREA_INDEXABILITY_FIELDS = (
    "local_areas",
    "housing_stock",
    "service_emphasis",
)


def _placeholders_in(page, fields):
    outstanding = []
    for field in fields:
        value = page[field]
        values = value if isinstance(value, list) else [value]
        if any(v.startswith("TODO:") for v in values):
            outstanding.append(field)
    return outstanding


def area_placeholder_fields(page):
    """Which local-detail fields on an AREA_PAGES entry are still TODO."""
    return _placeholders_in(page, AREA_LOCAL_DETAIL_FIELDS)


def area_is_draft(page):
    """True while a town page has no real local copy to distinguish it.

    A draft area page is served (so it can be previewed and linked) but is
    noindexed and kept out of sitemap.xml. Publishing a page whose local
    detail is unwritten is exactly the doorway-page pattern this rework
    exists to avoid — and it flips live automatically once the copy lands,
    with no second deploy step to forget.
    """
    return bool(_placeholders_in(page, AREA_INDEXABILITY_FIELDS))


# Per-page sitemap lastmod, keyed by URL name. Anything absent falls back to
# settings.SITE_STATIC_LASTMOD, which is the right answer for pages that only
# move when the whole site does (/terms/, /privacy/, /careers/).
#
# Bump the entry for a page when you meaningfully change *that page's*
# content. Stamping every page with one shared date is what makes lastmod
# worthless — Google learns the field carries no information and ignores it.
PAGE_LASTMOD = {
    # Conversion pass: hero CTAs, client proof, simpler forms, stock photos out.
    "services": "2026-11-10",
    "home": "2026-11-10",
    "service_security": "2026-11-10",
    "service_cctv": "2026-11-10",
    "service_access_control": "2026-11-10",
    "service_alarms": "2026-11-10",
    "service_networking": "2026-11-10",
    "service_automation": "2026-11-10",
    "service_ai_cameras": "2026-11-10",
    "service_support": "2026-11-10",
    "service_development": "2026-11-10",
    "areas": "2026-11-10",
    "area_marlow": "2026-11-10",
    "area_maidenhead": "2026-11-10",
    "area_henley": "2026-11-10",
    "area_beaconsfield": "2026-11-10",
    "area_high_wycombe": "2026-11-10",
    "portfolio": "2026-11-10",
    "quote": "2026-11-10",
    "contact": "2026-11-10",
    "about": "2026-11-10",
    "partners": "2026-09-30",
    "privacy": "2026-09-30",
    "case_study:chiltern-view": "2026-11-10",
    "case_study:for-sale-by-owner": "2026-11-10",
    "case_study:chiltern-yard-anpr": "2026-12-09",
    "case_study:littlewick-house": "2026-11-10",
    "case_study:paws-4-thought-dogs": "2026-11-10",
    "case_study:paws-4-thought-dogs-app": "2026-11-10",
    "case_study:mojo-and-co": "2026-11-10",
    "case_study:global-news-map": "2026-11-10",
}


# Confirmation pages: no breadcrumbs, no schema, just a title and a nav slot.
THANKS_PAGES = {
    "contact_thanks": {
        "template": "contact_thanks.html",
        "active": "contact",
        "page_title": "Thanks — we'll be in touch | Luma Tech",
        "page_description": 'Your enquiry has been received. We reply within one working day.',
    },
    "quote_thanks": {
        "template": "quote_thanks.html",
        "active": "quote",
        "page_title": 'Quote request received — thanks | Luma Tech',
        "page_description": "Your enquiry has been received. Marco will be in touch within one working day to discuss the next step.",
    },
    "careers_thanks": {
        "template": "careers_thanks.html",
        "active": "careers",
        "page_title": 'Application received — thanks | Luma Tech',
        "page_description": "Your job application has been received. We'll be in touch shortly.",
    },
}
