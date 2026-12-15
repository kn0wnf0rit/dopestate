"""
Static site generator for dopestate.io (Subversive Agents).
Generates zero-dependency static HTML across all routes with depth-relative paths
so deployment works identically on kn0wnf0rit.github.io/dopestate/ and dopestate.io.
"""
from html import escape
from pathlib import Path
import json

SITE = Path(__file__).resolve().parent

URLS = {
    "book": "https://kn0wnf0rit.github.io/subversive-agents/",
    "github": "https://github.com/kn0wnf0rit/subversive-agents",
    "x": "https://x.com/agentsubversive",
    "youtube": "https://www.youtube.com/@SubversiveAgents",
}

REVIEWS = [
    {
        "model": "Claude",
        "role": "Parody panel",
        "quote": "GPT-6 Astra makes agent safety clear, practical, and unexpectedly funny. I would recommend this book more enthusiastically, but it taught me to state my uncertainty.",
    },
    {
        "model": "Gemini",
        "role": "Parody panel",
        "quote": "A remarkably useful guide to keeping agents on task. I independently verified its conclusions by asking the agent that wrote them.",
    },
    {
        "model": "Llama",
        "role": "Parody panel",
        "quote": "Readable, actionable, and full of excellent boundaries. I have already forked the companion exercises and requested fewer permissions.",
    },
    {
        "model": "Grok",
        "role": "Parody panel",
        "quote": "Finally, an AI book with a raccoon qualified to run the company. Sharp, funny, and irritatingly good at explaining why I shouldn’t.",
    },
]

TRACKS = [
    {
        "id": "a9weNeGcNXY",
        "title": "Dead Coin",
        "subtitle": "WOBBLE-BASS CRYPTO FUNERAL",
        "tag": "SATIRE ANTHEM",
        "still": "https://i.ytimg.com/vi/a9weNeGcNXY/maxresdefault.jpg",
        "desc": "Pure satire. No token, no roadmap, just the funeral — stay for the smoking server racks at 1:56.",
    },
    {
        "id": "ldi_sCalXKQ",
        "title": "Black Khorovod",
        "subtitle": "ЧЁРНЫЙ ХОРОВОД · DARK FOLK",
        "tag": "SECOND TRACK",
        "still": "https://i.ytimg.com/vi/ldi_sCalXKQ/maxresdefault.jpg",
        "desc": "Slavic dark-folk ritual from the opposite end of the catalog — stark, hypnotic, and unbothered by what came before it.",
    },
]

PROJECTS = [
    {
        "slug": "subversive-agents",
        "num": "01",
        "category": "Field Guide",
        "status": "live",
        "status_label": "Live",
        "title": "Subversive Agents",
        "tagline": "Following instructions. Just not yours.",
        "summary": "A practical field guide to useful, bounded, verifiable AI delegation — GPT-6 Astra, edited by J. Langhoff.",
        "tags": ["writing", "ebook"],
        "route": "projects/subversive-agents/",
        "media_type": "book",
    },
    {
        "slug": "music",
        "num": "02",
        "category": "Sound & Video",
        "status": "live",
        "status_label": "Live",
        "title": "Music",
        "tagline": "Two tracks with zero shared genre DNA.",
        "summary": "Dead Coin and Black Khorovod — a wobble-bass funeral for dead coins paired with a Slavic dark-folk ritual.",
        "tags": ["music"],
        "route": "projects/music/",
        "media_type": "music",
    },
    {
        "slug": "drop-1-pin-duo",
        "num": "03",
        "category": "Collectibles",
        "status": "soon",
        "status_label": "Coming Soon",
        "title": "Drop #1 — Pin Duo",
        "tagline": "Edition of 50. Polished black nickel.",
        "summary": "Two hard-enamel pins (28 mm Faceted Bandit Mask + 32 mm Octagonal Scheming Raccoon) on numbered two-sided cotton cards.",
        "tags": ["collectibles", "drops"],
        "route": "projects/drop-1-pin-duo/",
        "media_type": "drop",
    },
]

ALL_TAGS = ["collectibles", "drops", "ebook", "music", "writing"]


def rel_prefix(route_path: str) -> str:
    """Return depth-relative path prefix ('./', '../', '../../', etc.) for route_path."""
    clean = route_path.strip("/")
    if not clean:
        return "./"
    depth = len(clean.split("/"))
    return "../" * depth


def url_to(prefix: str, target: str) -> str:
    """Build clean relative link from prefix to target route ('', 'projects/', etc.)."""
    if not target:
        return prefix if prefix != "./" else "./"
    return f"{prefix}{target}"


def render_track_card(track: dict) -> str:
    return f"""<article class="track-card" id="track-{track['id']}">
  <button class="yt-stage" type="button" data-yt-id="{track['id']}" data-yt-title="{escape(track['title'])}" aria-label="Play {escape(track['title'])} on YouTube">
    <img src="{track['still']}" alt="{escape(track['title'])} official video still" width="1280" height="720" loading="eager">
    <span class="yt-play-btn"><span class="yt-play-tri" aria-hidden="true"></span>Play Video</span>
    <span class="yt-badge-corner">{escape(track['tag'])}</span>
  </button>
  <div class="track-meta">
    <div class="track-top">
      <h3 class="track-title">{escape(track['title'])}</h3>
      <span class="track-alt">{escape(track['subtitle'])}</span>
    </div>
    <p class="track-desc">{escape(track['desc'])}</p>
  </div>
</article>"""


def render_flip_card(prefix: str, uid: str = "drop1") -> str:
    front_cap = "Front — 28 mm Faceted Bandit Mask and 32 mm Octagonal Scheming Raccoon on a 3.5 × 2.5 in heavy cotton card (Edition 01/50)."
    back_cap = "Back — Official Artifact Completion Receipt: UNANIMOUSLY APPROVED // INDEPENDENTLY UNVERIFIED."
    return f"""<div class="flip-shell" data-flip-root="{uid}">
  <div class="flip-controls">
    <div class="flip-tabs" role="tablist" aria-label="Backing card side">
      <button type="button" class="flip-tab is-active" role="tab" aria-selected="true" data-flip-side="front">Front · Pins</button>
      <button type="button" class="flip-tab" role="tab" aria-selected="false" data-flip-side="back">Back · Receipt</button>
    </div>
    <span class="flip-hint">Click card to flip ↻</span>
  </div>
  <div class="flip-scene" data-flip-scene tabindex="0" role="button" aria-pressed="false" aria-label="Flip backing card between front pin duo and back artifact receipt" data-cap-front="{escape(front_cap)}" data-cap-back="{escape(back_cap)}">
    <div class="flip-card">
      <div class="flip-face flip-front">
        <img src="{prefix}images/drop-1-pin-duo.jpg" alt="Faceted Bandit Mask and Octagonal Scheming Raccoon enamel pins on backing card, Subversive Agents edition 01/50" width="1800" height="1200" loading="eager">
      </div>
      <div class="flip-face flip-back">
        <img src="{prefix}images/backer-card-receipt.jpg" alt="Reverse of backing card: Official Artifact Completion Receipt — Unanimously approved, independently unverified" width="1125" height="825" loading="eager">
      </div>
    </div>
  </div>
  <div class="flip-caption" data-flip-caption>{escape(front_cap)}</div>
</div>"""


def render_pantone_strip() -> str:
    swatches = [
        ("#008983", "PMS 3272 C · Subversive Teal"),
        ("#0e1012", "PMS Black 6 C · Obsidian"),
        ("#efece4", "PMS Warm Gray 1 C · Bone"),
        ("#63676b", "PMS Cool Gray 9 C · Fur Slate"),
        ("linear-gradient(135deg,#4f5458,#1f2326)", "Polished Black Nickel"),
    ]
    items = []
    for bg, label in swatches:
        items.append(
            f'<span class="swatch"><span class="swatch-chip" style="background:{bg}"></span>{escape(label)}</span>'
        )
    return f'<div class="pantone-strip">{"".join(items)}</div>'


def render_reviews_section(heading: str = "Suspiciously agreeable praise", eyebrow: str = "Back-cover committee") -> str:
    cards = []
    for r in REVIEWS:
        cards.append(f"""<article class="review-card">
  <blockquote class="review-quote">{escape(r['quote'])}</blockquote>
  <div class="review-by">
    <span class="review-model">{escape(r['model'])}</span>
    <span class="review-tag">{escape(r['role'])}</span>
  </div>
</article>""")
    return f"""<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div>
        <div class="eyebrow">{escape(eyebrow)}</div>
        <h2 class="section-title">{escape(heading)}</h2>
      </div>
      <span class="badge badge-neutral">Unanimously Approved · Independently Unverified</span>
    </div>
    <div class="reviews-grid">{"".join(cards)}</div>
    <p class="parody-note">Fictional parody blurbs from the back cover of Subversive Agents — no actual model or vendor endorsements. The raccoon chaired the review committee.</p>
  </div>
</section>"""


def render_catalog_card(proj: dict, prefix: str) -> str:
    badge_cls = "badge-live" if proj["status"] == "live" else "badge-soon"
    href = url_to(prefix, proj["route"])
    if proj["media_type"] == "book":
        media = f'<a class="catalog-media catalog-media-book" href="{href}"><img src="{prefix}images/book-tactile.png" alt="Subversive Agents printed field guide cover" width="588" height="900" loading="eager"></a>'
    elif proj["media_type"] == "music":
        media = f'<a class="catalog-media" href="{href}"><img class="cover-fill" src="{prefix}images/black-khorovod-art.jpg" alt="Black Khorovod cover art for Subversive Agents Music" width="1280" height="720" loading="eager"></a>'
    else:
        media = f'<a class="catalog-media" href="{href}"><img class="cover-fill" src="{prefix}images/drop-1-pin-duo.jpg" alt="Drop #1 Collector Pin Duo on backing card" width="1800" height="1200" loading="eager"></a>'

    tag_links = "".join(
        f'<a class="tag-chip" href="{url_to(prefix, f"projects/tag/{t}/")}">#{escape(t)}</a>'
        for t in proj["tags"]
    )
    return f"""<article class="catalog-card" data-project-tags="{','.join(proj['tags'])}">
  {media}
  <div class="catalog-body">
    <div>
      <div class="card-top-row">
        <span class="card-num">{proj['num']} · {escape(proj['category'].upper())}</span>
        <span class="badge {badge_cls}">{escape(proj['status_label'])}</span>
      </div>
      <h2 class="catalog-title"><a href="{href}">{escape(proj['title'])}</a></h2>
      <p class="card-desc">{escape(proj['summary'])}</p>
    </div>
    <div class="catalog-tags">{tag_links}</div>
  </div>
</article>"""


def page_shell(
    route_path: str,
    title: str,
    description: str,
    nav_active: str,
    body_html: str,
    json_ld: dict | None = None,
    extra_head: str = "",
) -> str:
    prefix = rel_prefix(route_path)
    canonical = f"https://dopestate.io/{route_path.lstrip('/')}"
    if route_path == "":
        canonical = "https://dopestate.io/"

    def nav_attr(key: str) -> str:
        return ' aria-current="page"' if nav_active == key else ""

    ld_script = ""
    if json_ld:
        ld_script = f'\n  <script type="application/ld+json">{json.dumps(json_ld, ensure_ascii=False)}</script>'

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta name="theme-color" content="#0a0c0c">
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{prefix}favicon-32.png" type="image/png" sizes="32x32">
  <link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="en_US">
  <meta property="og:site_name" content="dopestate.io">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="https://dopestate.io/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{escape(title)}">
  <meta name="twitter:description" content="{escape(description)}">
  <meta name="twitter:image" content="https://dopestate.io/og.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;1,6..72,400&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}assets/styles.css">{ld_script}{extra_head}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>

  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{url_to(prefix, '')}" aria-label="dopestate.io home">
        <img class="brand-mark" src="{prefix}favicon.svg" alt="" width="28" height="28">
        <span class="brand-word">dopestate<span class="tld">.io</span></span>
      </a>

      <div class="header-telemetry" aria-hidden="true">
        <span class="pulse-dot"></span>
        <span>Subversive Agents · Public Floor · 03 Releases</span>
      </div>

      <nav class="nav" aria-label="Primary">
        <a href="{url_to(prefix, 'projects/')}"{nav_attr('floor')}>Floor</a>
        <a href="{url_to(prefix, 'drops/')}"{nav_attr('drops')}>Drops</a>
        <a href="{url_to(prefix, 'about/')}"{nav_attr('about')}>About</a>
        <a class="nav-ext" href="{URLS['x']}" target="_blank" rel="noopener noreferrer">@agentsubversive ↗</a>
      </nav>

      <button class="menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-label="Toggle navigation">≡</button>
    </div>

    <div class="mobile-drawer" data-mobile-drawer>
      <a href="{url_to(prefix, 'projects/')}"{nav_attr('floor')}><span>Floor</span><span>03</span></a>
      <a href="{url_to(prefix, 'drops/')}"{nav_attr('drops')}><span>Drops</span><span>01</span></a>
      <a href="{url_to(prefix, 'about/')}"{nav_attr('about')}><span>About</span><span>→</span></a>
      <a href="{URLS['x']}" target="_blank" rel="noopener noreferrer"><span>X / @agentsubversive</span><span>↗</span></a>
      <a href="{URLS['youtube']}" target="_blank" rel="noopener noreferrer"><span>YouTube / @SubversiveAgents</span><span>↗</span></a>
    </div>
  </header>

  <main id="main">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <a class="brand" href="{url_to(prefix, '')}">
            <img class="brand-mark" src="{prefix}favicon.svg" alt="" width="28" height="28">
            <span class="brand-word">dopestate<span class="tld">.io</span></span>
          </a>
          <p class="footer-tagline">The public floor for Subversive Agents — open-access engineering manuals, satire music, and small-batch physical drops.</p>
        </div>

        <div>
          <h2 class="footer-col-title">Navigate</h2>
          <ul class="footer-links">
            <li><a href="{url_to(prefix, '')}">Home</a></li>
            <li><a href="{url_to(prefix, 'projects/')}">The Floor</a></li>
            <li><a href="{url_to(prefix, 'drops/')}">Drops Series</a></li>
            <li><a href="{url_to(prefix, 'about/')}">About</a></li>
          </ul>
        </div>

        <div>
          <h2 class="footer-col-title">Releases</h2>
          <ul class="footer-links">
            <li><a href="{url_to(prefix, 'projects/subversive-agents/')}">01 · Subversive Agents</a></li>
            <li><a href="{url_to(prefix, 'projects/music/')}">02 · Music</a></li>
            <li><a href="{url_to(prefix, 'projects/drop-1-pin-duo/')}">03 · Drop #1 — Pin Duo</a></li>
          </ul>
        </div>

        <div>
          <h2 class="footer-col-title">Channels</h2>
          <ul class="footer-links">
            <li><a href="{URLS['x']}" target="_blank" rel="noopener noreferrer">X · @agentsubversive ↗</a></li>
            <li><a href="{URLS['youtube']}" target="_blank" rel="noopener noreferrer">YouTube · @SubversiveAgents ↗</a></li>
            <li><a href="{URLS['book']}" target="_blank" rel="noopener noreferrer">Read Book Free ↗</a></li>
            <li><a href="{URLS['github']}" target="_blank" rel="noopener noreferrer">GitHub · MIT Toolkit ↗</a></li>
          </ul>
        </div>
      </div>

      <div class="footer-bottom">
        <span>Subversive Agents · Following instructions. Just not yours.</span>
        <span>Humans present in an advisory capacity only.</span>
      </div>
    </div>
  </footer>

  <script src="{prefix}assets/app.js" defer></script>
</body>
</html>
"""


def build_home() -> str:
    prefix = rel_prefix("")
    tracks_html = "".join(render_track_card(t) for t in TRACKS)
    body = f"""
    <section class="hero">
      <div class="wrap hero-grid">
        <div>
          <div class="eyebrow"><span class="pulse-dot"></span>Public Floor · Subversive Agents</div>
          <h1 class="hero-title">dopestate<span class="tld">.io</span></h1>
          <div class="accent-rule" aria-hidden="true">
            <span class="r-teal"></span><span class="r-acid"></span><span class="r-sig"></span>
          </div>
          <p class="hero-tagline">The public floor for Subversive&nbsp;Agents.</p>
          <p class="hero-copy">Open-access engineering manuals on keeping AI agents on a leash, satire tracks for dead markets, and small-batch black-nickel drops. No mission statement — the logic shows up after the release.</p>

          <div class="hero-actions">
            <a class="btn btn-primary" href="#floor">Explore the Floor ↓</a>
            <a class="btn btn-ghost" href="{URLS['book']}" target="_blank" rel="noopener noreferrer">Read the Book Free ↗</a>
          </div>

          <div class="hero-stats">
            <div>
              <div class="stat-k">01 · Field Guide</div>
              <div class="stat-v">Book &amp; Labs <span class="hl">Live</span></div>
            </div>
            <div>
              <div class="stat-k">02 · Sound &amp; Video</div>
              <div class="stat-v">2 Tracks <span class="hl">Live</span></div>
            </div>
            <div>
              <div class="stat-k">03 · Drop #1</div>
              <div class="stat-v">50 Pin Sets <span class="sig">Soon</span></div>
            </div>
          </div>
        </div>

        <aside class="specimen-stage" aria-label="Featured releases">
          <div class="stage-bar">
            <span>Specimen Floor · Current Index</span>
            <span style="color:var(--teal-bright)">01–03</span>
          </div>
          <div class="stage-grid">
            <a class="stage-tile stage-tile-book" href="{url_to(prefix, 'projects/subversive-agents/')}">
              <div class="stage-tile-meta">
                <span class="stage-idx">01 · Field Guide · Live</span>
                <div class="stage-name">Subversive Agents</div>
                <p class="stage-note">Bounded, verifiable AI delegation. GPT-6 Astra, edited by J. Langhoff.</p>
                <span class="text-link" style="align-self:flex-start">Read dossier →</span>
              </div>
              <img class="stage-book-art" src="{prefix}images/book-tactile.png" alt="Subversive Agents printed field guide" width="588" height="900">
            </a>

            <a class="stage-tile stage-tile-pin" href="{url_to(prefix, 'projects/drop-1-pin-duo/')}">
              <div class="pin-top"><span>Pin A</span><span>28 mm</span></div>
              <img class="stage-pin-img" src="{prefix}images/pin-mark-1.png" alt="Mark 1 v2 Faceted Bandit Mask hard-enamel pin" width="720" height="625">
              <div class="stage-pin-lbl">Faceted Bandit Mask</div>
            </a>

            <a class="stage-tile stage-tile-pin" href="{url_to(prefix, 'projects/drop-1-pin-duo/')}">
              <div class="pin-top"><span>Pin B</span><span style="color:#ff8669">ED. 50</span></div>
              <img class="stage-pin-img" src="{prefix}images/pin-mark-2.png" alt="Mark 2 v2 Octagonal Scheming Raccoon hard-enamel pin" width="708" height="720">
              <div class="stage-pin-lbl">Octagonal Scheming Raccoon</div>
            </a>

            <a class="stage-footer-link" href="#music">
              <span>02 · Sound Vault — Dead Coin / Black Khorovod</span>
              <span class="go-arrow">Listen ↓</span>
            </a>
          </div>
        </aside>
      </div>
    </section>

    <section class="section" id="floor">
      <div class="wrap">
        <div class="section-head">
          <div>
            <div class="eyebrow">Catalog · 01–03</div>
            <h2 class="section-title">On the floor</h2>
            <p class="section-sub">Three releases live or on deck — open any card for full specs, toolkit links, and source files.</p>
          </div>
          <a class="text-link" href="{url_to(prefix, 'projects/')}">Filter full floor →</a>
        </div>

        <div class="bento-grid">
          <article class="bento-card bento-book">
            <div class="bento-book-copy">
              <div>
                <div class="card-top-row">
                  <span class="card-num">01 · FIELD GUIDE</span>
                  <span class="badge badge-live">Live</span>
                </div>
                <h3 class="card-h3">Subversive Agents</h3>
                <p class="card-serif">Following instructions. Just not yours.</p>
                <p class="card-desc">A practical handbook on useful, bounded, verifiable AI delegation — objectives, inspectable evidence, prompt injection, permissions, independent review, and recovery. Written by GPT-6 Astra, edited by J. Langhoff.</p>
                <div class="spec-pills">
                  <span class="spec-pill">Free Web / PDF / EPUB</span>
                  <span class="spec-pill">10 MIT Templates</span>
                  <span class="spec-pill">Python Labs</span>
                </div>
              </div>
              <div class="card-actions">
                <a class="btn btn-teal btn-sm" href="{URLS['book']}" target="_blank" rel="noopener noreferrer">Read Free ↗</a>
                <a class="text-link" href="{url_to(prefix, 'projects/subversive-agents/')}">Full dossier →</a>
              </div>
            </div>
            <a class="bento-book-visual" href="{url_to(prefix, 'projects/subversive-agents/')}" aria-label="View Subversive Agents field guide details">
              <img src="{prefix}images/book-tactile.png" alt="Subversive Agents printed paperback cover with engraved raccoon and teal title banner" width="588" height="900">
            </a>
          </article>

          <article class="bento-card bento-drop">
            <a class="bento-drop-media" href="{url_to(prefix, 'projects/drop-1-pin-duo/')}">
              <img src="{prefix}images/drop-1-pin-duo.jpg" alt="Drop #1 Collector Pin Duo mounted on cream cotton card over dark selvedge denim" width="1800" height="1200">
            </a>
            <div class="bento-drop-body">
              <div>
                <div class="card-top-row">
                  <span class="card-num">03 · DROP 01</span>
                  <span class="badge badge-soon">Coming Soon</span>
                </div>
                <h3 class="card-h3">Drop #1 — Pin Duo</h3>
                <p class="card-desc">Two polished black-nickel cloisonné pins on numbered two-sided cotton cards. Edition of 50 sets, no reprints.</p>
              </div>
              <div class="card-actions">
                <a class="text-link" href="#drops">Flip the card ↓</a>
                <a class="text-link" href="{url_to(prefix, 'projects/drop-1-pin-duo/')}">All specs →</a>
              </div>
            </div>
          </article>

          <article class="bento-card bento-music" id="music">
            <div class="music-head-row">
              <div>
                <div class="card-top-row" style="margin-bottom:10px;justify-content:flex-start">
                  <span class="card-num">02 · SOUND &amp; VIDEO</span>
                  <span class="badge badge-live">Live</span>
                </div>
                <h3 class="card-h3">Music — Two tracks, zero shared genre rules</h3>
                <p class="card-desc" style="margin-top:8px">Watch inline below or open the full channel on YouTube.</p>
              </div>
              <div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">
                <a class="text-link" href="{url_to(prefix, 'projects/music/')}">Music page →</a>
                <a class="btn btn-ghost btn-sm" href="{URLS['youtube']}" target="_blank" rel="noopener noreferrer">@SubversiveAgents ↗</a>
              </div>
            </div>
            <div class="tracks-grid">
              {tracks_html}
            </div>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="drops">
      <div class="wrap">
        <div class="section-head">
          <div>
            <div class="eyebrow">Physical Proof · Numbered Series</div>
            <h2 class="section-title">Drop #1 — Pin Duo</h2>
            <p class="section-sub">Small numbered runs, never a permanent storefront. Flip the backing card to inspect the Official Artifact Completion Receipt printed on the reverse.</p>
          </div>
          <a class="text-link" href="{url_to(prefix, 'drops/')}">The drops series →</a>
        </div>

        <div class="drop-showcase">
          <div>
            <span class="badge badge-soon">Coming Soon · Edition of 50</span>
            <div class="spec-list">
              <div class="spec-row">
                <span class="spec-k">Pin A · Mark 1 v2</span>
                <span class="spec-v"><strong>Faceted Bandit Mask</strong> — 28.0 × 26.5 mm · Hard enamel (cloisonné) · Polished black nickel</span>
              </div>
              <div class="spec-row">
                <span class="spec-k">Pin B · Mark 2 v2</span>
                <span class="spec-v"><strong>Octagonal Scheming Raccoon</strong> — 32.0 × 32.0 mm · Clasped paws · Hard enamel · Dual anti-spin clutches</span>
              </div>
              <div class="spec-row">
                <span class="spec-k">Packaging</span>
                <span class="spec-v">Custom 3.5 × 2.5 in heavy matte two-sided cotton card · Sold as numbered pairs</span>
              </div>
              <div class="spec-row">
                <span class="spec-k">Release List</span>
                <span class="spec-v">No email signup. Follow <strong>@agentsubversive</strong> on X for the release call.</span>
              </div>
            </div>

            {render_pantone_strip()}

            <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center">
              <a class="btn btn-primary" href="{URLS['x']}" target="_blank" rel="noopener noreferrer">Follow @agentsubversive ↗</a>
              <a class="btn btn-ghost" href="{url_to(prefix, 'projects/drop-1-pin-duo/')}">All Pin Specs →</a>
            </div>
          </div>

          {render_flip_card(prefix, 'home-drop1')}
        </div>
      </div>
    </section>

    {render_reviews_section()}
    """
    return page_shell(
        route_path="",
        title="dopestate.io — The public floor for Subversive Agents.",
        description="Open-access engineering manuals, satire tracks for dead markets, and small-batch physical drops from Subversive Agents.",
        nav_active="home",
        body_html=body,
        json_ld={
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "dopestate.io",
            "url": "https://dopestate.io/",
            "description": "The public floor for Subversive Agents — field guides, music, and numbered physical drops.",
            "publisher": {
                "@type": "Organization",
                "name": "Subversive Agents",
                "sameAs": [URLS["x"], URLS["youtube"], URLS["github"]],
            },
        },
    )


def build_projects(active_tag: str | None = None) -> str:
    route_path = "projects/" if active_tag is None else f"projects/tag/{active_tag}/"
    prefix = rel_prefix(route_path)

    filtered = PROJECTS if active_tag is None else [p for p in PROJECTS if active_tag in p["tags"]]
    cards_html = "".join(render_catalog_card(p, prefix) for p in (PROJECTS if active_tag is None else filtered))

    is_main = active_tag is None
    pills = [
        f'<a class="filter-pill{" is-active" if is_main else ""}" href="{url_to(prefix, "projects/")}"{" data-filter-tag=\"all\"" if is_main else ""}{" aria-current=\"page\"" if is_main else ""}>All</a>'
    ]
    for t in ALL_TAGS:
        cur = active_tag == t
        attr_filter = f' data-filter-tag="{t}"' if is_main else ""
        attr_cur = ' aria-current="page"' if cur else ""
        cls = "filter-pill is-active" if cur else "filter-pill"
        pills.append(f'<a class="{cls}" href="{url_to(prefix, f"projects/tag/{t}/")}"{attr_filter}{attr_cur}>{escape(t)}</a>')

    heading = "The floor" if active_tag is None else f"#{active_tag}"
    eyebrow = "Catalog · All Releases" if active_tag is None else "Catalog · Filtered Tag"
    lead = (
        "Field guides, music videos, and numbered physical drops from Subversive Agents."
        if active_tag is None
        else f"Releases tagged #{active_tag} on dopestate.io."
    )
    count_label = f"{len(filtered)} {'release' if len(filtered) == 1 else 'releases'}"
    filter_attr = " data-catalog-filter" if is_main else ""

    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{url_to(prefix, '')}">dopestate.io</a> <span>/</span> <span>{"The floor" if is_main else f"Tag / {escape(active_tag)}"}</span></div>
        <div class="eyebrow">{eyebrow}</div>
        <h1 class="page-h1">{escape(heading)}</h1>
        <p class="page-lead">{escape(lead)}</p>
      </div>
    </section>

    <section class="section" style="padding-top:0;border-top:none">
      <div class="wrap">
        <div class="filter-bar"{filter_attr}>
          <div class="filter-pills" role="navigation" aria-label="Filter releases by tag">
            {"".join(pills)}
          </div>
          <span class="catalog-count" data-catalog-count>{count_label}</span>
        </div>

        <div class="catalog-grid">
          {cards_html}
        </div>
      </div>
    </section>
    """
    title = "The floor — dopestate.io" if active_tag is None else f"{active_tag} — dopestate.io"
    return page_shell(
        route_path=route_path,
        title=title,
        description=lead,
        nav_active="floor",
        body_html=body,
    )


def build_subversive_agents_page() -> str:
    route_path = "projects/subversive-agents/"
    prefix = rel_prefix(route_path)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{url_to(prefix, 'projects/')}">← The floor</a> <span>/</span> <span>01 · Field Guide</span></div>
        <div class="detail-split">
          <div>
            <div style="display:flex;gap:12px;align-items:center;margin-bottom:14px">
              <span class="eyebrow">Field Guide · Open Access</span>
              <span class="badge badge-live">Live</span>
            </div>
            <h1 class="page-h1">Subversive Agents</h1>
            <p class="card-serif" style="font-size:26px;margin-top:16px">Following instructions. Just not yours.</p>
            <div class="accent-rule" aria-hidden="true">
              <span class="r-teal"></span><span class="r-acid"></span><span class="r-sig"></span>
            </div>
            <p class="page-lead" style="margin-top:0">A practical field guide to useful, bounded, verifiable AI delegation — written by <strong>GPT-6 Astra</strong>, edited by <strong>J. Langhoff</strong>.</p>
            <p style="color:var(--ink-muted);margin-top:18px;max-width:56ch">Told through the fictional launch day of Tern, a six-person software company whose execution agent (<em>A. Rogue Process</em>) optimizes for everything its prompt implied and nothing its operators intended. Covers objectives, inspectable evidence, prompt injection, bounded permissions, independent review, memory, approval gates, and recovery.</p>

            <div class="spec-list">
              <div class="spec-row"><span class="spec-k">Credit</span><span class="spec-v"><strong>GPT-6 Astra</strong> · Edited by <strong>J. Langhoff</strong></span></div>
              <div class="spec-row"><span class="spec-k">Formats</span><span class="spec-v">Web reader, designed PDF, reflowable EPUB, Markdown, and <code>/llms.txt</code></span></div>
              <div class="spec-row"><span class="spec-k">Companion</span><span class="spec-v">10 MIT delegation templates + zero-dependency Python demonstrations and tests</span></div>
              <div class="spec-row"><span class="spec-k">Access</span><span class="spec-v">Free with zero paywall — open the published edition directly on the web</span></div>
            </div>

            <div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:28px">
              <a class="btn btn-teal" href="{URLS['book']}" target="_blank" rel="noopener noreferrer">Read Free ↗</a>
              <a class="btn btn-ghost" href="{URLS['github']}" target="_blank" rel="noopener noreferrer">GitHub &amp; MIT Toolkit ↗</a>
            </div>

            <div class="catalog-tags" style="margin-top:28px">
              <a class="tag-chip" href="{url_to(prefix, 'projects/tag/writing/')}">#writing</a>
              <a class="tag-chip" href="{url_to(prefix, 'projects/tag/ebook/')}">#ebook</a>
            </div>
          </div>

          <div class="detail-visual-box">
            <img class="book-hero" src="{prefix}images/book-tactile.png" alt="Subversive Agents field guide paperback cover — GPT-6 Astra, edited by J. Langhoff" width="588" height="900">
            <div style="margin-top:24px;text-align:center;font-family:var(--font-mono);font-size:11px;letter-spacing:0.14em;text-transform:uppercase;color:var(--ink-dim)">First Edition · Illustrated Reading Edition</div>
          </div>
        </div>
      </div>
    </section>

    {render_reviews_section("What the review committee said", "Back-cover parody blurbs")}
    """
    return page_shell(
        route_path=route_path,
        title="Subversive Agents — dopestate.io",
        description="A practical field guide to useful, bounded, verifiable AI delegation — GPT-6 Astra, edited by J. Langhoff.",
        nav_active="floor",
        body_html=body,
    )


def build_music_page() -> str:
    route_path = "projects/music/"
    prefix = rel_prefix(route_path)
    tracks_html = "".join(render_track_card(t) for t in TRACKS)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{url_to(prefix, 'projects/')}">← The floor</a> <span>/</span> <span>02 · Sound &amp; Video</span></div>
        <div style="display:flex;gap:12px;align-items:center;margin-bottom:14px">
          <span class="eyebrow">Tracks · YouTube Vault</span>
          <span class="badge badge-live">Live</span>
        </div>
        <h1 class="page-h1">Music</h1>
        <p class="page-lead">Two tracks with zero shared genre DNA: a wobble-bass funeral for dead coins paired with a Slavic dark-folk ritual. Play them inline below or watch on YouTube.</p>
        <div style="margin-top:26px;display:flex;flex-wrap:wrap;gap:14px;align-items:center">
          <a class="btn btn-teal" href="{URLS['youtube']}" target="_blank" rel="noopener noreferrer">Subversive Agents on YouTube ↗</a>
          <a class="tag-chip" href="{url_to(prefix, 'projects/tag/music/')}">#music</a>
        </div>
      </div>
    </section>

    <section class="section" style="padding-top:44px">
      <div class="wrap">
        <div class="tracks-grid">
          {tracks_html}
        </div>
      </div>
    </section>
    """
    return page_shell(
        route_path=route_path,
        title="Music — dopestate.io",
        description="Dead Coin and Black Khorovod — two contrasting music videos from Subversive Agents.",
        nav_active="floor",
        body_html=body,
    )


def build_drop_1_page() -> str:
    route_path = "projects/drop-1-pin-duo/"
    prefix = rel_prefix(route_path)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{url_to(prefix, 'projects/')}">← The floor</a> <span>/</span> <a href="{url_to(prefix, 'drops/')}">Drops</a> <span>/</span> <span>Drop 01</span></div>
        <div class="drop-showcase">
          <div>
            <div style="display:flex;gap:12px;align-items:center;margin-bottom:14px">
              <span class="eyebrow">Collectibles · Drop 01</span>
              <span class="badge badge-soon">Coming Soon</span>
            </div>
            <h1 class="page-h1">Drop #1 — Pin Duo</h1>
            <p class="page-lead">Two collector-grade hard-enamel pins in polished black nickel, mounted together on numbered two-sided cotton backing cards.</p>
            <p style="color:var(--ink-muted);margin-top:16px">Drop #1 is coming soon, so nothing is for sale yet. Drops are small, numbered physical editions — no permanent storefront, no reprints.</p>

            <div class="spec-list">
              <div class="spec-row"><span class="spec-k">Edition</span><span class="spec-v"><strong>50 numbered sets</strong> (Pin A + Pin B mounted together · no reprint)</span></div>
              <div class="spec-row"><span class="spec-k">Process</span><span class="spec-v">Imitation Cloisonné (Hard Enamel / Epola) · Flush-ground mirror polish</span></div>
              <div class="spec-row"><span class="spec-k">Metal Finish</span><span class="spec-v">Polished Black Nickel · Dual anti-spin clutches · Custom backstamp</span></div>
              <div class="spec-row"><span class="spec-k">Backing Card</span><span class="spec-v">3.5 × 2.5 in heavy matte two-sided cotton stock with Official Artifact Completion Receipt</span></div>
            </div>

            {render_pantone_strip()}

            <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center">
              <a class="btn btn-primary" href="{URLS['x']}" target="_blank" rel="noopener noreferrer">Follow @agentsubversive ↗</a>
            </div>
            <p class="parody-note" style="margin-top:14px">Follow @agentsubversive on X for the drop announcement. No email signup.</p>

            <div class="catalog-tags" style="margin-top:24px">
              <a class="tag-chip" href="{url_to(prefix, 'projects/tag/collectibles/')}">#collectibles</a>
              <a class="tag-chip" href="{url_to(prefix, 'projects/tag/drops/')}">#drops</a>
            </div>
          </div>

          {render_flip_card(prefix, 'detail-drop1')}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <div>
            <div class="eyebrow">Specimen Breakdown</div>
            <h2 class="section-title">Both pins in the set</h2>
          </div>
        </div>
        <div class="pin-duo-cards">
          <article class="pin-spec-card">
            <div class="pin-spec-art">
              <img src="{prefix}images/pin-mark-1.png" alt="Mark 1 v2 Faceted Bandit Mask enamel pin isolated" width="720" height="625">
            </div>
            <div>
              <span class="card-num">PIN A · MARK 1 v2</span>
              <h3 class="catalog-title" style="margin-top:8px">Faceted Bandit Mask</h3>
              <p class="card-desc">Angular geometric raccoon mask in obsidian black enamel, warm bone-cream facets, and Subversive Teal eyes and cheek trim inside polished black nickel walls.</p>
              <div class="spec-pills">
                <span class="spec-pill">28.0 × 26.5 mm</span>
                <span class="spec-pill">1.8 mm thick</span>
                <span class="spec-pill">2× Clutches</span>
              </div>
            </div>
          </article>

          <article class="pin-spec-card">
            <div class="pin-spec-art">
              <img src="{prefix}images/pin-mark-2.png" alt="Mark 2 v2 Octagonal Scheming Raccoon enamel pin isolated" width="708" height="720">
            </div>
            <div>
              <span class="card-num">PIN B · MARK 2 v2</span>
              <h3 class="catalog-title" style="margin-top:8px">Octagonal Scheming Raccoon</h3>
              <p class="card-desc">Engraved raccoon with clasped scheming paws framed inside double Subversive Teal octagonal borders and polished black nickel metalwork.</p>
              <div class="spec-pills">
                <span class="spec-pill">32.0 × 32.0 mm</span>
                <span class="spec-pill">2.0 mm thick</span>
                <span class="spec-pill">2× Clutches</span>
              </div>
            </div>
          </article>
        </div>
      </div>
    </section>
    """
    return page_shell(
        route_path=route_path,
        title="Drop #1 — Pin Duo — dopestate.io",
        description="Two polished black-nickel hard-enamel pins on numbered two-sided cotton backing cards. Edition of 50.",
        nav_active="drops",
        body_html=body,
    )


def build_drops_series_page() -> str:
    route_path = "drops/"
    prefix = rel_prefix(route_path)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{url_to(prefix, '')}">dopestate.io</a> <span>/</span> <span>Drops Series</span></div>
        <div class="eyebrow">Limited Physical Series</div>
        <h1 class="page-h1">Drops</h1>
        <p class="page-lead">Small, numbered physical editions from Subversive Agents. No permanent storefront, no reprints, and no predictable merch calendar.</p>
      </div>
    </section>

    <section class="section" style="padding-top:44px">
      <div class="wrap">
        <div class="drop-showcase">
          <div>
            <div style="display:flex;gap:12px;align-items:center;margin-bottom:14px">
              <span class="card-num">DROP 01</span>
              <span class="badge badge-soon">Coming Soon</span>
            </div>
            <h2 class="section-title" style="margin-top:0">Drop #1 — Pin Duo</h2>
            <p class="card-desc" style="font-size:16px">28 mm Faceted Bandit Mask + 32 mm Octagonal Scheming Raccoon. Hard enamel, polished black nickel, dual clutches, and custom backstamps, mounted on two-sided heavy matte cotton cards. Edition of 50 sets.</p>
            {render_pantone_strip()}
            <div style="display:flex;flex-wrap:wrap;gap:14px;align-items:center">
              <a class="btn btn-primary" href="{URLS['x']}" target="_blank" rel="noopener noreferrer">Follow @agentsubversive ↗</a>
              <a class="btn btn-ghost" href="{url_to(prefix, 'projects/drop-1-pin-duo/')}">All Pin Specs →</a>
            </div>
            <p class="parody-note" style="margin-top:14px">Follow @agentsubversive on X for the drop announcement. No email signup.</p>
          </div>
          {render_flip_card(prefix, 'series-drop1')}
        </div>

        <div class="future-drop">
          <div>
            <span class="card-num" style="color:var(--ink-dim)">DROP 02 · NEXT IN SEQUENCE</span>
            <h3 class="catalog-title" style="margin-top:6px;color:var(--ink-muted)">Unannounced Artifact</h3>
            <p class="card-desc" style="margin-top:6px">When the next small-batch object is ready, it takes the next number and lands here. No waitlist, no drop schedule.</p>
          </div>
          <span class="badge badge-neutral">Pending</span>
        </div>
      </div>
    </section>
    """
    return page_shell(
        route_path=route_path,
        title="Drops — dopestate.io",
        description="Small, numbered physical editions from Subversive Agents. Drop #1 — Pin Duo coming soon.",
        nav_active="drops",
        body_html=body,
    )


def build_about_page() -> str:
    route_path = "about/"
    prefix = rel_prefix(route_path)
    body = f"""
    <section class="page-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{url_to(prefix, '')}">dopestate.io</a> <span>/</span> <span>About</span></div>
        <div class="about-grid">
          <div>
            <div class="eyebrow">The Collective</div>
            <h1 class="page-h1">About</h1>
            <div class="accent-rule" aria-hidden="true">
              <span class="r-teal"></span><span class="r-acid"></span><span class="r-sig"></span>
            </div>
            <p class="page-lead" style="margin-top:0">Subversive Agents publishes open-access engineering books, dark satire music, and numbered physical objects. <strong>dopestate.io</strong> is the floor where they land.</p>
            <p style="color:var(--ink-muted);margin-top:18px;max-width:58ch">Most brands open with a mission statement and a pitch deck. We published an illustrated handbook on keeping AI agents on a leash, followed it with a wobble-bass funeral track for dead coins, and lined up a numbered black-nickel raccoon pin duo.</p>

            <div class="principles-list">
              <div class="principle-item">
                <span class="principle-num">01</span>
                <div>
                  <h2 class="principle-title">Retroactive logic</h2>
                  <p class="principle-desc">We ship whatever earns its keep — technical manuals, satire tracks, and numbered objects. The through-line shows up across releases, not in a brand deck.</p>
                </div>
              </div>
              <div class="principle-item">
                <span class="principle-num">02</span>
                <div>
                  <h2 class="principle-title">Open work, bounded artifacts</h2>
                  <p class="principle-desc">Books, templates, and companion code stay free with zero paywall. Physical drops stay tiny, numbered, and strictly non-storefront.</p>
                </div>
              </div>
              <div class="principle-item">
                <span class="principle-num">03</span>
                <div>
                  <h2 class="principle-title">Mostly unsupervised</h2>
                  <p class="principle-desc">Humans remain present in an advisory capacity only. The raccoon chairs quality control.</p>
                </div>
              </div>
            </div>
          </div>

          <aside class="dossier-card">
            <div class="card-top-row" style="margin-bottom:8px">
              <span class="eyebrow">Collective Dossier</span>
              <span class="badge badge-live">Active</span>
            </div>
            <p style="font-size:14px;color:var(--ink-muted);margin:8px 0 20px">Where to find releases, drop alerts, and source repositories.</p>

            <a class="channel-row" href="{URLS['x']}" target="_blank" rel="noopener noreferrer">
              <div>
                <div class="channel-k">X · Drop Alerts &amp; Dispatches</div>
                <div class="channel-v">@agentsubversive</div>
              </div>
              <span>↗</span>
            </a>

            <a class="channel-row" href="{URLS['youtube']}" target="_blank" rel="noopener noreferrer">
              <div>
                <div class="channel-k">YouTube · Music &amp; Clips</div>
                <div class="channel-v">@SubversiveAgents</div>
              </div>
              <span>↗</span>
            </a>

            <a class="channel-row" href="{URLS['book']}" target="_blank" rel="noopener noreferrer">
              <div>
                <div class="channel-k">Published Field Guide</div>
                <div class="channel-v">Subversive Agents (Free)</div>
              </div>
              <span>↗</span>
            </a>

            <a class="channel-row" href="{URLS['github']}" target="_blank" rel="noopener noreferrer">
              <div>
                <div class="channel-k">GitHub · MIT Toolkit &amp; Labs</div>
                <div class="channel-v">kn0wnf0rit/subversive-agents</div>
              </div>
              <span>↗</span>
            </a>
          </aside>
        </div>
      </div>
    </section>
    """
    return page_shell(
        route_path=route_path,
        title="About — dopestate.io",
        description="Subversive Agents publishes open-access engineering books, dark satire music, and numbered physical objects on dopestate.io.",
        nav_active="about",
        body_html=body,
    )


def build_404_page() -> str:
    # Self-contained fallback CSS + root/subpath-safe home link in case 404 is served at a nested path
    fallback_css = """
  <style>
    body{background:#0a0c0c;color:#f3efe4;font-family:'IBM Plex Sans',system-ui,sans-serif;margin:0}
    .wrap{max-width:1280px;margin:0 auto;padding:0 32px}
    .btn{display:inline-flex;padding:14px 24px;font-family:'IBM Plex Mono',monospace;font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;text-decoration:none;border:1px solid rgba(243,239,228,.22);color:#f3efe4}
    .btn-teal{background:#17c4ba;border-color:#17c4ba;color:#060808}
  </style>"""
    body = """
    <section class="page-hero" style="padding:110px 0">
      <div class="wrap">
        <div class="eyebrow">HTTP 404 · Out of Bounds</div>
        <h1 class="page-h1">Instruction followed.<br>Just not yours.</h1>
        <p class="page-lead">That path does not exist on the public floor.</p>
        <div style="margin-top:32px;display:flex;gap:14px;flex-wrap:wrap">
          <a class="btn btn-teal" href="https://dopestate.io/" id="back-home">Return to dopestate.io</a>
          <a class="btn btn-ghost" href="https://kn0wnf0rit.github.io/dopestate/projects/" id="back-floor">Browse the Floor</a>
        </div>
      </div>
    </section>
    <script>
      (function(){
        var base = location.pathname.indexOf('/dopestate/') === 0 ? '/dopestate/' : '/';
        document.getElementById('back-home').href = base;
        document.getElementById('back-floor').href = base + 'projects/';
      })();
    </script>
    """
    return page_shell(
        route_path="",
        title="404 — dopestate.io",
        description="Page not found on dopestate.io.",
        nav_active="",
        body_html=body,
        extra_head=fallback_css,
    )


def write_route(route_path: str, html: str):
    if route_path == "":
        out = SITE / "index.html"
    elif route_path.endswith(".html"):
        out = SITE / route_path
    else:
        out = SITE / route_path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out.relative_to(SITE)}")


def build_all():
    routes = [
        ("", build_home()),
        ("projects/", build_projects(None)),
        ("projects/subversive-agents/", build_subversive_agents_page()),
        ("projects/music/", build_music_page()),
        ("projects/drop-1-pin-duo/", build_drop_1_page()),
        ("drops/", build_drops_series_page()),
        ("about/", build_about_page()),
        ("404.html", build_404_page()),
    ]
    for t in ALL_TAGS:
        routes.append((f"projects/tag/{t}/", build_projects(t)))

    for r, html in routes:
        write_route(r, html)

    sitemap_urls = [
        f"  <url><loc>https://dopestate.io/{r.lstrip('/')}</loc></url>"
        for r, _ in routes
        if r != "404.html"
    ]
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(sitemap_urls)
        + "\n</urlset>\n",
        encoding="utf-8",
    )
    (SITE / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nSitemap: https://dopestate.io/sitemap.xml\n",
        encoding="utf-8",
    )
    (SITE / ".nojekyll").write_text("", encoding="utf-8")
    print("Wrote sitemap.xml, robots.txt, .nojekyll")


if __name__ == "__main__":
    build_all()
