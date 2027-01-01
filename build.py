#!/usr/bin/env python3
"""Static site builder for the bore-dom public website.

Generates plain HTML pages from shared templates and the legal copy in
legal_copy.py so the header, footer, brand assets and legal text stay in one
place. The generated files are committed and served by GitHub Pages; the
Flutter web demo in demo/app/ is built separately from the bore_dom app and is
never touched by this script.

Run from the site directory:

    python build.py

Outputs: index.html, privacy/, terms/, guidelines/, grievance/,
delete-account/, demo/index.html, 404.html, robots.txt, sitemap.xml, .nojekyll
"""

from __future__ import annotations

import html
import re
from pathlib import Path

from legal_copy import (
    DELETION,
    GRIEVANCE,
    GUIDELINES,
    LEGAL_DATE,
    LEGAL_DOCS,
    LEGAL_VERSION,
    PRIVACY,
    SUPPORT_EMAIL,
    TERMS,
)

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://spiyush38.github.io/bore-dom-site/"
SITE_NAME = "bore-dom"
TAGLINE = "Find someone for what you’re already up to today."
DEFAULT_DESCRIPTION = (
    "bore-dom helps adults in Pune find verified people who want to do the same thing "
    "today. Two photos, one intro, an invite tied to a shared plan. Not a dating app."
)
YEAR = "2026"

# ---------------------------------------------------------------------------
# Inline icons (stroke icons matched to the app's rounded outline style)
# ---------------------------------------------------------------------------

def _svg(path: str, *, width: float = 2.2, extra: str = "") -> str:
    return (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="'
        f'{width}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>'
        f'{path}</svg>'
    )


CHECK = _svg('<path d="M5 12.6l4.3 4.3L19 7.4"/>', width=2.8)
ARROW = _svg('<path d="M4.5 12h15M13 5.5l6.5 6.5-6.5 6.5"/>', extra=' class="icon-arrow"')
SHIELD = _svg(
    '<path d="M12 3l7 2.6v5.6c0 4.4-2.9 7.6-7 9.8-4.1-2.2-7-5.4-7-9.8V5.6L12 3z"/>'
    '<path d="M8.8 12.2l2.3 2.3 4.1-4.4"/>',
    width=2,
)
LOCK = _svg(
    '<rect x="5" y="10.5" width="14" height="9.5" rx="2.5"/>'
    '<path d="M8.2 10.5V8a3.8 3.8 0 017.6 0v2.5"/>',
    width=2,
)
BELL = _svg(
    '<path d="M6 16.5V11a6 6 0 1112 0v5.5l1.6 2H4.4l1.6-2z"/><path d="M10 20.5a2.2 2.2 0 004 0"/>',
    width=1.9,
)
PERSON = _svg(
    '<circle cx="12" cy="8.2" r="3.6"/><path d="M5 20c.8-3.6 3.5-5.6 7-5.6s6.2 2 7 5.6"/>',
    width=1.9,
)
MENU = _svg('<path d="M4 7h16M4 12h16M4 17h16"/>', width=2.2)
CLOSE = _svg('<path d="M6 6l12 12M18 6L6 18"/>', width=2.2)
MAIL = _svg(
    '<rect x="3.5" y="5.5" width="17" height="13" rx="3"/><path d="M4.5 7.5l7.5 5.6 7.5-5.6"/>',
    width=2,
)


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------

EMAIL_RE = re.compile(r"([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def rich(text: str) -> str:
    """Escapes copy, then turns **bold** into <strong> and emails into mailto links."""
    out = html.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = EMAIL_RE.sub(r'<a href="mailto:\1">\1</a>', out)
    return out


def mailto(subject: str, body: str = "") -> str:
    url = f"mailto:{SUPPORT_EMAIL}?subject={subject.replace(' ', '%20')}"
    if body:
        url += f"&body={body.replace(' ', '%20')}"
    return url


def delay(ms: int) -> str:
    return "" if not ms else f' style="--reveal-delay: {ms}ms"'


# ---------------------------------------------------------------------------
# Shared chrome
# ---------------------------------------------------------------------------

NAV_ITEMS = [
    ("how-it-works", "How it works"),
    ("verification", "Verification"),
    ("safety", "Safety"),
    ("faq", "FAQ"),
]


def header(root: str) -> str:
    links = "\n".join(
        f'        <a href="{root}#{anchor}">{label}</a>' for anchor, label in NAV_ITEMS
    )
    home = "./" if root == "" else root
    return f"""<a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{home}" aria-label="bore-dom home">
        <img src="{root}assets/img/favicon.png" width="32" height="32" alt="">
        <span class="brand-word">bore<span class="v">-</span>dom<span class="v">.</span></span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
        <span class="icon-menu">{MENU}</span>
        <span class="icon-close">{CLOSE}</span>
      </button>
      <nav class="site-nav" id="site-nav" aria-label="Primary">
{links}
        <a class="nav-cta" href="{root}demo/">Try the demo {ARROW}</a>
      </nav>
    </div>
  </header>
  <noscript><style>.nav-toggle{{display:none!important}}@media (max-width:900px){{.site-nav{{position:static;flex-direction:row;flex-wrap:wrap;border:0;box-shadow:none;padding:0;background:transparent}}.header-inner{{height:auto;padding-block:12px;flex-wrap:wrap}}}}</style></noscript>"""


def footer(root: str) -> str:
    home = "./" if root == "" else root
    return f"""<footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <a class="brand" href="{home}" aria-label="bore-dom home">
            <img src="{root}assets/img/favicon.png" width="32" height="32" alt="">
            <span class="brand-word">bore<span class="v">-</span>dom<span class="v">.</span></span>
          </a>
          <p>Find someone for what you’re already up to today. Verified people, shared plans, Pune only.</p>
          <span class="footer-badge">Not a dating app · 18+</span>
        </div>
        <div class="footer-col">
          <h4>Product</h4>
          <a href="{root}#how-it-works">How it works</a>
          <a href="{root}#verification">Verification</a>
          <a href="{root}#rules">The rules</a>
          <a href="{root}demo/">Try the demo</a>
        </div>
        <div class="footer-col">
          <h4>Legal &amp; trust</h4>
          <a href="{root}privacy/">Privacy Policy</a>
          <a href="{root}terms/">Terms of Use</a>
          <a href="{root}guidelines/">Community Guidelines</a>
          <a href="{root}grievance/">Grievance Officer</a>
          <a href="{root}delete-account/">Delete your account</a>
        </div>
        <div class="footer-col">
          <h4>Contact</h4>
          <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>
          <a href="{mailto('Join the bore-dom Pune pilot', "Hi bore-dom, I'd like to join the Pune pilot. My name is ...")}">Join the Pune pilot</a>
          <a href="{home}#top">Back to top</a>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© <span data-year>{YEAR}</span> bore-dom. Made for Pune, Maharashtra, India.</span>
        <span>18+ only · Not a dating app</span>
      </div>
    </div>
  </footer>"""


def layout(
    *,
    title: str,
    description: str,
    root: str,
    path: str,
    body: str,
    body_class: str = "",
    body_attrs: str = "",
    head_extra: str = "",
    with_chrome: bool = True,
    noindex: bool = False,
    og_type: str = "website",
) -> str:
    canonical = SITE_URL + path
    image = SITE_URL + "assets/img/og-image.png"
    chrome_top = header(root) if with_chrome else ""
    chrome_bottom = footer(root) if with_chrome else ""
    robots = '\n  <meta name="robots" content="noindex, follow">' if noindex else ""
    body_cls = f' class="{body_class}"' if body_class else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="theme-color" content="#FFFFFF">{robots}
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="{SITE_NAME}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="bore-dom — find someone for what you’re already up to today. Not a dating app.">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(description)}">
  <meta name="twitter:image" content="{image}">
  <link rel="icon" type="image/png" href="{root}assets/img/favicon.png">
  <link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon.png">
  <link rel="preload" href="{root}assets/fonts/Manrope-ExtraBold.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="preload" href="{root}assets/fonts/Manrope-Regular.ttf" as="font" type="font/ttf" crossorigin>
  <link rel="stylesheet" href="{root}assets/css/site.css">
  <script>document.documentElement.classList.add('js');</script>{head_extra}
</head>
<body{body_cls}{body_attrs}>
  {chrome_top}
  {body}
  {chrome_bottom}
  <script src="{root}assets/js/site.js" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------

PHONE_MOCK = f"""<div class="phone" aria-hidden="true">
            <div class="phone-notch"></div>
            <div class="phone-screen">
              <div class="m-head">
                <span class="m-word">bore<span class="v">-</span>dom<span class="v">.</span></span>
                <span class="m-pune">PUNE</span>
                <span class="m-bell">{BELL}</span>
              </div>
              <div class="m-plans">
                <div class="m-plans-head"><span>TODAY IN PUNE</span><span class="m-edit">Edit</span></div>
                <div class="m-pills">
                  <span class="m-pill">☕ Filter coffee</span>
                  <span class="m-pill">🏸 Badminton</span>
                  <span class="m-pill">📚 Bookstore</span>
                  <span class="m-pill">🍜 Street food</span>
                  <span class="m-more">+2</span>
                </div>
              </div>
              <div class="m-row"><strong>Around Pune</strong><span>8 people</span></div>
              <div class="m-card">
                <div class="m-photo">
                  <img src="assets/img/hero-ananya.jpg" width="640" height="800" alt="" decoding="async">
                  <span class="m-verified"><i>✓</i> Verified</span>
                  <div class="m-photo-text">
                    <strong>Ananya, 26</strong>
                    <span>Koregaon Park · 3.2 km away</span>
                  </div>
                </div>
                <div class="m-body">
                  <p>Filter coffee, film festivals, and long walks in the old city. New to Pune and collecting good cafes.</p>
                  <div class="m-pills">
                    <span class="m-pill">☕ Filter coffee</span>
                    <span class="m-pill">🎬 Cinema</span>
                    <span class="m-pill">📚 Bookstore</span>
                  </div>
                  <div class="m-cta-row">
                    <span class="m-cta">Invite to chat</span>
                    <span class="m-icon-btn">{PERSON}</span>
                  </div>
                </div>
              </div>
              <div class="m-nav"><span class="on">✦ Discover</span><span>Plans</span><span>Me</span></div>
            </div>
          </div>"""


def landing_body() -> str:
    return f"""<main id="main">
    <section class="hero" id="top">
      <div class="container hero-grid">
        <div class="hero-copy">
          <p class="eyebrow">Pune only · Android first · 18+</p>
          <h1>Bored today? Find someone who’s up for <span class="accent">the same thing.</span></h1>
          <p class="hero-lead">bore-dom is <strong>not a dating app</strong>. Pick what you would actually do today — filter coffee, a film, badminton, a trek — and see verified people in Pune who picked the same. Two photos, one intro, and an invite tied to the shared plan.</p>
          <div class="hero-actions">
            <a class="btn btn-primary" href="demo/">Try the interactive demo {ARROW}</a>
            <a class="btn btn-secondary" href="#how-it-works">See how it works</a>
          </div>
          <ul class="hero-points">
            <li>{CHECK} Verified with Didit</li>
            <li>{CHECK} 2 photos, 1 intro, 0 swipes</li>
            <li>{CHECK} Chat only when they accept</li>
          </ul>
        </div>
        <div class="hero-visual">
          <div class="float-chip chip-a"><span class="bubble">☕</span><span>Filter coffee<small>You both picked it today</small></span></div>
          <div class="float-chip chip-b"><span class="bubble check">{CHECK}</span><span>Verified with Didit<small>ID + video · 18+ confirmed</small></span></div>
          <div class="float-chip chip-c"><span class="bubble">💬</span><span>Chat opens on accept<small>No messages from strangers</small></span></div>
          {PHONE_MOCK}
        </div>
      </div>
    </section>

    <section class="section" id="how-it-works">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">How it works</p>
          <h2>From bored to “I’m in” in four steps.</h2>
          <p>No swiping, no endless feed. bore-dom asks one question — what are you up for today? — and shows you the verified people in Pune who answered the same.</p>
        </div>
        <div class="steps">
          <article class="step reveal">
            <div class="step-top"><span class="step-icon">📝</span><span class="step-num">STEP 01</span></div>
            <h3>Sign up and verify</h3>
            <p>Name, email, mobile number and date of birth. Confirm your email, then finish a one-minute video and ID check with Didit. You must be 18 or older.</p>
          </article>
          <article class="step reveal"{delay(80)}>
            <div class="step-top"><span class="step-icon">🎯</span><span class="step-num">STEP 02</span></div>
            <h3>Pick today’s plans</h3>
            <p>Choose up to six things you would genuinely do today. Filter coffee. A film. Badminton. A trek. Plans reset at midnight, so every day is a fresh start.</p>
          </article>
          <article class="step reveal"{delay(160)}>
            <div class="step-top"><span class="step-icon">👀</span><span class="step-num">STEP 03</span></div>
            <h3>See who’s in</h3>
            <p>Your feed fills with verified people who picked at least one of the same plans. Two photos and one intro — enough to know who you’re inviting.</p>
          </article>
          <article class="step reveal"{delay(240)}>
            <div class="step-top"><span class="step-icon">💬</span><span class="step-num">STEP 04</span></div>
            <h3>Invite for one plan</h3>
            <p>Send an invite tied to the activity you both chose. If they accept — or if they had already invited you — a chat opens and you can sort out the details.</p>
          </article>
        </div>
        <div class="how-foot reveal">
          <span>Plans reset at midnight, India time</span>
          <span>You only see people who share a plan with you</span>
          <span>Verified members only</span>
        </div>
      </div>
    </section>

    <section class="section-tight" id="not-dating">
      <div class="container">
        <div class="dating reveal">
          <p class="eyebrow">Say it plainly</p>
          <h2>If you’re here to date, you’re in the <span class="strike">wrong place.</span></h2>
          <p class="dating-lead">bore-dom is for company, not romance. There is no swiping, no liking photos and no “who liked you”. What connects two people is a plan you both want to do today. Using bore-dom to hit on people, ask for sex, or pressure anyone for money breaks our rules — and accounts that do it are removed.</p>
          <div class="dating-points">
            <div class="dating-point"><strong>No swipes. No likes.</strong><span>Nobody is judged on a photo. You show up with a plan, and so does everyone else.</span></div>
            <div class="dating-point"><strong>Shared plans, not chemistry scores.</strong><span>You see people who picked the same thing today. That is the whole matching rule.</span></div>
            <div class="dating-point"><strong>Rules with teeth.</strong><span>Five invites a day, one per person, and a chat only opens when someone accepts.</span></div>
          </div>
          <div class="dating-foot">
            <a class="link-light" href="guidelines/">Read the Community Guidelines →</a>
            <a class="link-light" href="terms/">Read the Terms of Use →</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-surface" id="rules">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">By design</p>
          <h2>The rules are the feature.</h2>
          <p>Most apps are built to keep you scrolling. bore-dom is built to get you off your phone and into a plan — so the limits do the heavy lifting.</p>
        </div>
        <div class="rules">
          <article class="rule reveal">
            <div class="rule-top"><span class="rule-num">2</span><span class="rule-label">Photos</span></div>
            <h3>Exactly two, and they’re you.</h3>
            <p>Recent, clear and yours alone. Enough to recognise you at the café, not enough to scroll through like a catalogue.</p>
          </article>
          <article class="rule reveal"{delay(60)}>
            <div class="rule-top"><span class="rule-num">1</span><span class="rule-label">Intro</span></div>
            <h3>One short intro, in your words.</h3>
            <p>No essays and no copy-paste lines. Say who you are and what you’re up for today.</p>
          </article>
          <article class="rule reveal"{delay(120)}>
            <div class="rule-top"><span class="rule-num">0</span><span class="rule-label">Swipes</span></div>
            <h3>A short list, not a deck.</h3>
            <p>See the people who actually chose the same plan today. When the list is done, it’s done — go do something.</p>
          </article>
          <article class="rule reveal">
            <div class="rule-top"><span class="rule-num">5</span><span class="rule-label">Invites a day</span></div>
            <h3>Three in your first 24 hours.</h3>
            <p>One invite per person per day. Invites expire at midnight. Nobody can spam a hundred people with “hey”.</p>
          </article>
          <article class="rule reveal"{delay(60)}>
            <div class="rule-top"><span class="rule-num">1</span><span class="rule-label">Shared plan</span></div>
            <h3>Every invite is tied to an activity.</h3>
            <p>You can only invite someone for something you both picked today. It is the reason you’re both here.</p>
          </article>
          <article class="rule reveal"{delay(120)}>
            <div class="rule-top"><span class="rule-num">0</span><span class="rule-label">Stranger DMs</span></div>
            <h3>Chat opens on accept.</h3>
            <p>No messages until the other person accepts. If you both invite each other, you connect automatically.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="verification">
      <div class="container split">
        <div class="reveal">
          <p class="eyebrow">Verification</p>
          <h2>Real people. Checked once, privately.</h2>
          <p class="split-lead">Before you can see anyone else, you prove you’re a real adult with Didit — a video selfie and a government ID. Every profile in your feed has passed the same check.</p>
          <ul class="check-list">
            <li><span class="tick">{CHECK}</span><span><strong>Video + ID, about a minute.</strong> Didit checks your document, your face and your age.</span></li>
            <li><span class="tick">{CHECK}</span><span><strong>bore-dom never stores your ID.</strong> We receive only the result: passed, and 18 or older confirmed.</span></li>
            <li><span class="tick">{CHECK}</span><span><strong>No age proof, no pass.</strong> An approval without confirmed age evidence is rejected by our server.</span></li>
            <li><span class="tick">{CHECK}</span><span><strong>Verify once.</strong> Your verified status stays with your account.</span></li>
          </ul>
        </div>
        <div class="split-visual reveal"{delay(100)}>
          <div class="verify-card">
            <div class="verify-head">
              <span class="verify-shield">{SHIELD}</span>
              <div><strong>Identity check</strong><span>Powered by Didit</span></div>
            </div>
            <ol class="verify-steps">
              <li><span class="v-num">1</span><div><strong>You sign up</strong><span class="v-text">Name, email, mobile and date of birth. 18+ only.</span></div></li>
              <li><span class="v-num">2</span><div><strong>You confirm your email</strong><span class="v-text">A six-digit code keeps your account yours.</span></div></li>
              <li><span class="v-num">3</span><div><strong>Didit checks your ID and face</strong><span class="v-text">A short video and a government ID, on Didit’s secure systems.</span></div></li>
              <li><span class="v-num">4</span><div><strong>You get your pass</strong><span class="v-text">The approved, age-confirmed result reaches bore-dom from Didit’s signed server callback — never from the app.</span></div></li>
            </ol>
            <div class="verify-foot">{LOCK}<span>bore-dom stores the result, not your ID document or video.</span></div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-surface" id="privacy">
      <div class="container">
        <div class="section-head center reveal">
          <p class="eyebrow">Privacy</p>
          <h2>See what others see. Nothing more.</h2>
          <p>Other verified members see what they need to decide whether to do something today. Everything else stays yours.</p>
        </div>
        <div class="exposure">
          <div class="panel reveal">
            <h3 class="panel-title"><span class="dot"></span>Visible to verified members</h3>
            <p class="panel-sub">Only people you could actually meet through a shared plan.</p>
            <ul>
              <li>Your first name and age</li>
              <li>Your Pune area, and a rough distance</li>
              <li>Your two photos and one intro</li>
              <li>Your interests and the plans you picked today</li>
              <li>A shared activity, when one of you invites the other</li>
            </ul>
          </div>
          <div class="panel panel-dark reveal"{delay(100)}>
            <h3 class="panel-title"><span class="dot"></span>Stays private</h3>
            <p class="panel-sub">Not shown to other members, not sold, not used for ads.</p>
            <ul>
              <li><span><strong>Your email and mobile number</strong> — never shown to anyone</span></li>
              <li>Your date of birth — used once to confirm you’re 18+</li>
              <li>Your exact location</li>
              <li>Your ID document and verification video</li>
              <li>The identity of people you blocked or reported</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="safety">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Safety</p>
          <h2>Built for meeting in the real world.</h2>
          <p>A plan is only worth it if you feel safe getting there. These are the habits we ask everyone to keep — and the tools we give you when someone doesn’t.</p>
        </div>
        <div class="safety-grid">
          <article class="safety-card reveal"><span class="safety-icon">📍</span><h3>Meet in public first</h3><p>Cafés, parks, cinemas, courts — a first plan belongs somewhere with other people around.</p></article>
          <article class="safety-card reveal"{delay(60)}><span class="safety-icon">👋</span><h3>Tell a friend</h3><p>Share where you’re going and who you’re meeting. It takes ten seconds and it matters.</p></article>
          <article class="safety-card reveal"{delay(120)}><span class="safety-icon">🛺</span><h3>Your own way there and home</h3><p>Arrange your own transport so leaving is always your call.</p></article>
          <article class="safety-card reveal"><span class="safety-icon">💸</span><h3>Never send money</h3><p>No deposits, no “emergencies”, no tickets in advance for someone you met here. Report anyone who asks.</p></article>
          <article class="safety-card reveal"{delay(60)}><span class="safety-icon">🚫</span><h3>Block in one tap</h3><p>Blocking is instant and silent. They are not told, and they cannot contact you again.</p></article>
          <article class="safety-card reveal"{delay(120)}><span class="safety-icon">🚩</span><h3>Report and we review</h3><p>Reporting also blocks. Our team reviews reports, and serious cases go to law enforcement.</p></article>
        </div>
        <div class="safety-note reveal">
          <span><strong>Verification checks identity and age — not intentions.</strong> Use the same judgement you would meeting anyone new.</span>
          <a class="text-link" href="guidelines/">Read the Community Guidelines</a>
        </div>
      </div>
    </section>

    <section class="section-tight" id="demo">
      <div class="container">
        <div class="demo-band reveal">
          <div>
            <p class="eyebrow">Live demo</p>
            <h2>Try it right now, in your browser.</h2>
            <p>The real interface, running on sample Pune profiles. Pick today’s plans, look around the feed, send an invite and open a chat. Nothing you do here is saved.</p>
            <div class="demo-tags">
              <span>Discover</span>
              <span>Invite for a shared plan</span>
              <span>Plans &amp; inbox</span>
              <span>Chat</span>
            </div>
            <div class="hero-actions">
              <a class="btn btn-primary" href="demo/">Open the demo {ARROW}</a>
            </div>
          </div>
          <div class="demo-preview" aria-hidden="true">
            <div class="demo-preview-bar"><i></i><i></i><i></i><span>bore-dom — interactive demo</span></div>
            <ul class="demo-preview-list">
              <li><span class="mini-icon">👀</span><div><strong>Discover</strong><span>Verified people in Pune who picked your plan today</span></div></li>
              <li><span class="mini-icon">✉️</span><div><strong>Invite</strong><span>Tied to one shared activity · 5 a day</span></div></li>
              <li><span class="mini-icon">💬</span><div><strong>Chat</strong><span>Opens only when they accept</span></div></li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-surface" id="faq">
      <div class="container">
        <div class="section-head center reveal">
          <p class="eyebrow">FAQ</p>
          <h2>Questions, answered plainly.</h2>
        </div>
        <div class="faq reveal">
          <details name="faq" open>
            <summary>Is bore-dom a dating app?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>No. bore-dom is for finding company for a real plan today — coffee, a film, a game, a trek. There is no swiping, no liking photos and no romantic matching. Using it to date or solicit people breaks the Terms of Use and Community Guidelines.</p></div>
          </details>
          <details name="faq">
            <summary>Where and when can I use bore-dom?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>bore-dom is launching in Pune only, as an Android app. The Android app is in final testing ahead of its Google Play release. The interactive demo works in any modern browser on your phone or computer. Other cities and iOS are not available yet.</p></div>
          </details>
          <details name="faq">
            <summary>Is it free?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>Yes. bore-dom is free during the Pune pilot, and there are no paid features or ads. We do not sell your data.</p></div>
          </details>
          <details name="faq">
            <summary>What does verification involve?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>After confirming your email, you complete a short video and government-ID check with Didit, our verification partner. bore-dom receives only the result — whether you passed and whether your age (18+) was confirmed. Your ID images stay with Didit.</p></div>
          </details>
          <details name="faq">
            <summary>Who can see my profile?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>Only verified members with a complete profile who picked at least one of the same plans as you today. They see your name, age, area, two photos, intro, interests and today’s plans. They never see your email, mobile number or date of birth.</p></div>
          </details>
          <details name="faq">
            <summary>How many invites can I send?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>Five a day. In your first 24 hours the limit is three. You can invite each person once a day, every invite is tied to one activity you both chose, and invites expire at midnight India time. If you and someone else invite each other, you connect automatically.</p></div>
          </details>
          <details name="faq">
            <summary>Someone is making me uncomfortable. What do I do?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>Block or report them from their profile or the chat menu. Blocking is instant and silent — they are not told and cannot contact you again. Reports go to our team for review. You can also write to our <a href="grievance/">grievance officer</a> at <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>.</p></div>
          </details>
          <details name="faq">
            <summary>How do I delete my account?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>In the app: Me → Settings → Delete my account. You can also <a href="delete-account/">request deletion on this website</a>, which explains exactly what is removed, what we keep and how long it takes.</p></div>
          </details>
          <details name="faq">
            <summary>Does the demo save anything?<span class="plus" aria-hidden="true"></span></summary>
            <div class="answer"><p>No. The demo runs entirely in your browser with sample profiles and stock photos. Nothing you type is sent to us, and everything resets when you close or reload the tab.</p></div>
          </details>
        </div>
      </div>
    </section>

    <section class="closing">
      <div class="container">
        <h2 class="reveal">Bored tonight? See who’s up for <span class="accent">the same thing.</span></h2>
        <p class="reveal">Try the demo in your browser, or email us to join the Pune pilot when the Android app goes live.</p>
        <div class="hero-actions reveal">
          <a class="btn btn-primary" href="demo/">Try the interactive demo {ARROW}</a>
          <a class="btn btn-secondary" href="{mailto('Join the bore-dom Pune pilot', "Hi bore-dom, I'd like to join the Pune pilot. My name is ...")}">Join the Pune pilot by email</a>
        </div>
        <p class="closing-mail reveal">Or write to <a class="text-link" href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>. Pune only · 18+</p>
      </div>
    </section>
  </main>"""


def landing_jsonld() -> str:
    return f"""
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "bore-dom",
    "url": "{SITE_URL}",
    "logo": "{SITE_URL}assets/img/icon-512.png",
    "email": "{SUPPORT_EMAIL}",
    "description": "bore-dom helps adults in Pune find verified people who want to do the same thing today. Not a dating app.",
    "areaServed": {{"@type": "City", "name": "Pune"}}
  }}
  </script>"""


# ---------------------------------------------------------------------------
# Legal pages
# ---------------------------------------------------------------------------

LEGAL_BLURBS = {
    "privacy": "What we collect, why, who can see it, and how to get it deleted.",
    "terms": "The deal between you and bore-dom, in plain language.",
    "guidelines": "What the community is for, what is never allowed, and what happens when rules break.",
    "grievance": "How to reach our grievance officer and what happens next.",
    "delete-account": "How to delete your bore-dom account from the app or by email.",
}


def render_legal(doc: dict) -> str:
    root = "../"
    sections = []
    toc = []
    for i, section in enumerate(doc["sections"], start=1):
        anchor = f"s{i}"
        toc.append(f'<a href="#{anchor}">{esc(section["heading"])}</a>')
        paragraphs = "\n".join(f"          <p>{rich(p)}</p>" for p in section["body"])
        sections.append(
            f'        <section id="{anchor}">\n'
            f'          <h2>{esc(section["heading"])}</h2>\n'
            f"{paragraphs}\n"
            f"        </section>"
        )

    top_actions = ""
    if doc["slug"] == "delete-account":
        top_actions = f"""
        <div class="hero-actions">
          <a class="btn btn-primary btn-sm" href="{mailto('Delete my account')}">{MAIL} Email a deletion request</a>
          <a class="btn btn-secondary btn-sm" href="#s1">Delete in the app</a>
        </div>"""

    switch_links = "\n".join(
        f'            <a href="../{d["slug"]}/"' + (' aria-current="page"' if d["slug"] == doc["slug"] else "") + f'>{esc(d["nav"])}</a>'
        for d in LEGAL_DOCS
    )

    body = f"""<main id="main">
    <div class="legal-hero">
      <div class="container">
        <nav class="breadcrumb" aria-label="Breadcrumb">
          <a href="{root}">Home</a><span aria-hidden="true">/</span><span>{esc(doc["title"])}</span>
        </nav>
      </div>
    </div>
    <div class="container legal-layout">
      <aside class="legal-toc" aria-label="On this page">
        <h2>On this page</h2>
{chr(10).join("        " + t for t in toc)}
      </aside>
      <article class="legal-doc">
        <h1>{esc(doc["title"])}</h1>
        <div class="legal-meta">
          <span>Version {LEGAL_VERSION}</span>
          <span>Last updated {LEGAL_DATE}</span>
          <span>Applies to Pune, India</span>
        </div>
        <p class="legal-intro">{rich(doc["intro"])}</p>{top_actions}
{chr(10).join(sections)}
        <div class="legal-contact">
          <div>
            <h2>Questions about this page?</h2>
            <p>Write to us at <a href="mailto:{SUPPORT_EMAIL}" style="color:#fff">{SUPPORT_EMAIL}</a>. For privacy requests, include the email on your account so we can find you.</p>
          </div>
          <a class="btn btn-light btn-sm" href="{mailto(doc['title'] + ' question')}">{MAIL} Email support</a>
        </div>
        <div class="legal-switch" aria-label="Other policies">
{switch_links}
        </div>
      </article>
    </div>
  </main>"""

    description = f"{doc['title']} for bore-dom — {doc['intro']}"
    return layout(
        title=f"{doc['title']} — bore-dom",
        description=description,
        root=root,
        path=f"{doc['slug']}/",
        body=body,
        head_extra="",
    )


# ---------------------------------------------------------------------------
# Demo wrapper, 404, sitemap
# ---------------------------------------------------------------------------

def demo_page() -> str:
    root = "../"
    body = f"""<div class="demo-shell">
    <div class="demo-bar">
      <span class="demo-tag">Demo</span>
      <span class="demo-bar-long">Sample Pune profiles and stock photos — nothing you do here is saved.</span>
      <span class="demo-bar-short">Sample data · nothing saved</span>
      <nav aria-label="Demo links">
        <a href="{root}">← Back to site</a>
        <a href="app/">Full screen ↗</a>
      </nav>
    </div>
    <main class="demo-stage" id="demo-app">
      <div class="demo-frame">
        <iframe src="app/" title="bore-dom interactive demo" loading="eager"></iframe>
      </div>
      <p class="demo-caption">The bore-dom interface running on sample data. The Android app for Pune is on its way to Google Play.</p>
    </main>
  </div>"""
    return layout(
        title="bore-dom — interactive demo",
        description="Try bore-dom in your browser: pick today’s plans, browse verified people in Pune who picked the same, send an invite and chat. Sample data; nothing is saved.",
        root="../",
        path="demo/",
        body=body,
        body_class="demo-page",
        with_chrome=False,
        noindex=True,
    ).replace('<script src="../assets/js/site.js" defer></script>', "")


def not_found_page() -> str:
    body = f"""<main id="main" class="container">
    <div class="center-page">
      <p class="eyebrow">404 · Page not found</p>
      <h1>This page went out without us.</h1>
      <p>The link may be old, or the page may have moved. Head back to the home page, or try the demo instead.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="./">Back to home {ARROW}</a>
        <a class="btn btn-secondary" href="demo/">Try the demo</a>
      </div>
    </div>
  </main>"""
    return layout(
        title="Page not found — bore-dom",
        description="That page could not be found. Head back to the bore-dom home page.",
        root="",
        path="404.html",
        body=body,
        noindex=True,
    )


def sitemap() -> str:
    paths = [""] + [f"{d['slug']}/" for d in LEGAL_DOCS]
    urls = "\n".join(
        f"  <url>\n    <loc>{SITE_URL}{p}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>{'1.0' if p == '' else '0.4'}</priority>\n  </url>"
        for p in paths
    )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
"""


# ---------------------------------------------------------------------------
# Write everything
# ---------------------------------------------------------------------------

def write(rel: str, content: str) -> None:
    target = ROOT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8", newline="\n")
    print(f"  wrote {rel} ({len(content.encode('utf-8')):,} bytes)")


def main() -> None:
    print("Building bore-dom site…")
    write(
        "index.html",
        layout(
            title="bore-dom — Bored today? Find someone who’s up for the same thing.",
            description=DEFAULT_DESCRIPTION,
            root="",
            path="",
            body=landing_body(),
            head_extra=landing_jsonld(),
        ),
    )

    for doc in LEGAL_DOCS:
        write(f"{doc['slug']}/index.html", render_legal(doc))

    write("demo/index.html", demo_page())
    write("404.html", not_found_page())
    write(".nojekyll", "\n")
    write(
        "robots.txt",
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n",
    )
    write("sitemap.xml", sitemap())
    print("Done.")


if __name__ == "__main__":
    main()
