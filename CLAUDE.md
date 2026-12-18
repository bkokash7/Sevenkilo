# sevenkilo.com — CLAUDE.md

## Deployment
Pure static HTML/CSS/JS. No build step, no bundler, no config file beyond `CNAME` (value: `sevenkilo.com`). Deployed from `main` by **GitHub Pages**, behind Cloudflare's proxy (checked 29 Nov 2026: responses carry `x-github-request-id`). GitHub Pages ignores `_redirects`, so that file does nothing; the /packlist redirect is a Cloudflare Redirect Rule on the sevenkilo.com zone ("Old 7K PackList page to 7kpacklist.com"). Server-side redirects or headers go in Cloudflare, not in files here. No `_headers` or `wrangler.toml` exist.

## Page inventory

| URL | File | Notes |
|-----|------|-------|
| `/` | `index.html` | Homepage, links to five divisions |
| `/apps/` | `apps/index.html` | App grid, seven apps |
| `/packlist/` | (none) | 301 redirect to https://www.7kpacklist.com via a Cloudflare Redirect Rule (https only). The page was removed when PackList got its own site. Do not recreate it. |
| `/b/*` | (not in this repo) | 7K PackList QR label page and API, a separate Cloudflare Worker (`packlist-labels`, source in the PackList7K repo `labels-worker/`). Never add files under `/b/` here. |
| `/7kilofm/` | `7kilofm/index.html` | Detail + inline privacy + terms |
| `/7kiloworkout/` | `7kiloworkout/index.html` | Detail + inline privacy + terms |
| `/dyograf/`, `/dyograf/privacy/`, `/dyograf/terms/` | `dyograf/**/index.html` | Forwarding pages only, for old links. Dyograf and its policies live at www.dyograf.com. Do not put content or footer links here |
| `/contact/` | `contact/index.html` | The only page that shows the email address. See "Email addresses" |
| `/zyggly/` | `zyggly/index.html` | Detail + inline privacy + terms |
| `/consulting/` | `consulting/index.html` | Links out to 7kglobalconsulting.com |
| `/clothing/` | `clothing/index.html` | Links out to saintedstreets.com (custom store; replaced the old Wix store at saintedstreetsclothing.com in Nov 2026) |
| `/property/` | `property/index.html` | No external site, contact through `/contact/` |
| `/books/` | `books/index.html` | Publishing division. Seven Kilo Press (an imprint of the LLC, not a registered trade name). Grid of all books (cover, title, one-line description); covers in `assets/img/books/` (300px wide) link to each book page on sevenkilopress.com, never straight to Amazon. Add new books here when they are added to sevenkilopress.com |
| `/privacy/` | `privacy/index.html` | Site-level notice; links to app `#privacy` anchors |
| `/terms/` | `terms/index.html` | Site-level terms |

Korrvox, Mitivox, 7K PackList and Dyograf have separate domains (`korrvox.com`, `mitivox.com`, `7kpacklist.com`, `dyograf.com`) and appear as external links in the apps grid. Dyograf's old pages here only forward to www.dyograf.com.

Apps grid order: published App Store apps first (Mitivox, Korrvox, Zyggly), then apps with their own site, then apps without one.

`index.html` contains a one-line script that redirects `#zyggly-privacy` to `zyggly/#privacy` for legacy App Store listing links. Do not remove it.

## Search and AI visibility (added 7 Dec 2026)

- Canonical host is `https://sevenkilo.com/` (apex, trailing-slash paths); `www` 301-redirects to it. Every canonical, `og:url`, JSON-LD URL, `sitemap.xml`, `robots.txt`, `llms.txt` and `indexnow.py` uses that form.
- `robots.txt` welcomes search and AI crawlers and points at `sitemap.xml`. Cloudflare's "Manage robots.txt" and "Block AI bots" for the zone must stay off, or Cloudflare prepends its own Disallow rules and returns 403 to GPTBot, ClaudeBot and PerplexityBot.
- `sitemap.xml` lists every page. Update `lastmod` when a page changes, and add new pages.
- `llms.txt` is a plain-text summary for AI assistants, with a full Zyggly section. Keep its facts (price, version, games) in step with `zyggly/index.html` and the App Store listing.
- `zyggly/index.html` head carries canonical, Open Graph and Twitter tags (share image `assets/img/zyggly/share.png`, 1200x630), the Smart App Banner (`apple-itunes-app`) and JSON-LD (Organization, WebPage, BreadcrumbList, MobileApplication with both offers). Update `softwareVersion`, `dateModified` and the offers when Zyggly ships a new version or changes price.
- `index.html` holds the Google Search Console verification tag (property `https://sevenkilo.com/`, Seven Kilo Gmail account). Do not remove it. Bing Webmaster Tools was imported from Search Console.
- After each push, once Pages has deployed, run `python3 indexnow.py` (or `python3 indexnow.py zyggly/` for one page). The key file is the 32-character `.txt` in the root; don't delete it.

## Email addresses (owner's rule, 18 Dec 2026)

Never write an email address or a `mailto:` link in any page, structured data, or `llms.txt`. Link to the contact page of the right brand instead. `/contact/` shows the address only after a button press; `assets/js/contact.js` puts it together in the browser. The contact page is `noindex`, is blocked in `robots.txt`, and stays out of `sitemap.xml`.

## Palette

```
--navy:      #142F4E   nav, masthead, contact strip
--navy-deep: #0B1B2E   footer
--rust:      #B4452A   eyebrow labels, accents, CTA buttons
--paper:     #FAF8F4   default section background
--paper-2:   #F2EEE8   alternate section background
--ink:       #191817   body text
--ink-2:     #3E3B38   secondary body text
--muted:     #6E6963   de-emphasized text
--rule:      #DED8CF   dividers

--tech:      #0B0D12   apps/software dark skin
--tech-2:    #151922   app card hover
--tech-line: #242A36   borders inside tech skin
--tech-dim:  #8C93A3   body text inside tech skin
--gold:      #8A6228   unused (legacy consulting skin)

--street:    #0A0A0A   clothing dark skin
--charcoal:  #1A1A1A   unused (legacy consulting skin)

App status colors: #5FCF8E (live), #8C93A3 (in development)
Tech links: #7FB0D8
```

## Typography

- **Body:** IBM Plex Sans 400/500/600 — loaded from Google Fonts
- **Headings (h1–h4):** Space Grotesk 600, `letter-spacing: -.02em`, `line-height: 1.12`
- **Mono accents** (eyebrow `.ey`, buttons, numbered labels, footer h4): IBM Plex Mono 400/500
- **Consulting division** uses the shell palette and type (navy header, rust accents, Space Grotesk) to match the homepage and 7kglobalconsulting.com. No Playfair or gold.

Font size base: `16px`. Body line-height: `1.65`.

## Layout constants

- `--wrap: 1180px` max-width, centered, padding `clamp(20px, 5vw, 56px)`
- `--wrap-narrow: 760px` used for legal text pages
- Nav height: `64px`, sticky, breakpoint at `880px` (hamburger appears)
- Section padding: `clamp(52px, 8vw, 92px) 0`
- Masthead padding: `clamp(72px, 12vw, 132px) 0 clamp(56px, 9vw, 96px)`

## Required markup patterns for new pages

**Nav** — copy verbatim from any existing page; add `class="act"` to the matching nav link:
```html
<nav class="nav">
<div class="ni">
<a class="brand" href="../index.html">
  <img src="../assets/img/logo-7k-white.png" alt="">
  <div><b>Seven Kilo</b><span>Enterprises LLC</span></div>
</a>
<ul class="nlinks">
  <li><a href="../consulting/">Consulting</a></li>
  <li><a href="../apps/" class="act">Software</a></li>
  <li><a href="../clothing/">Ecommerce</a></li>
  <li><a href="../property/">Maintenance</a></li>
  <li><a href="../books/">Publishing</a></li>
</ul>
<button class="hbg" id="hbg" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
</div>
</nav>
<div class="mdrawer" id="md">
  <a href="../consulting/">Consulting</a><a href="../apps/">Software</a>
  <a href="../clothing/">Ecommerce</a><a href="../property/">Maintenance</a>
  <a href="../books/">Publishing</a>
</div>
```

**Interior page header** (`.ph` not `.mast`): wrap in `<section class="ph">`, add `.crumb` breadcrumb, `.ey` eyebrow, `h1`, optional `.lede`.

**Division skin classes** on `<main>`: `tech` (apps), `cons` (consulting, no visual overrides), `street` (clothing). Property and legal pages have no `<main>` class.

**Footer** is identical on every page (Privacy, Terms, Contact). Copy it as-is and update relative paths. Ends with `<script src="../assets/js/site.js"></script>` (mobile drawer toggle). `contact/index.html` also loads `assets/js/contact.js`.

**Font `<link>` tags** must be included on every page. The full Google Fonts URL loads Space Grotesk, IBM Plex Sans, IBM Plex Mono, and Playfair Display in one request.

## Stylesheet version tag
Every page links `assets/css/styles.css?v=YYYYMMDD`. When styles.css changes, bump that date on every page so browsers load the new file instead of an old saved copy.

## Known issues

- `consulting/index.html` section overrides `.sec-paper` with an inline `style="background:#fff"` — the CSS variable for that section is `var(--paper)` (#FAF8F4), not pure white. The inline style wins.
- The `.scope` block in `property/index.html` has `border-left: 3px solid var(--rust)` — the one card-with-colored-left-border on the site, present in existing code.
- Korrvox and Mitivox show `.st-soon` status color but display their domain names as the label rather than "In development" or "On the App Store" — inconsistent with the other four cards.
- No favicon is declared on any page.

---

## Writing rules
Write plain, professional, human-sounding copy. Do not use:
- em dashes
- buzzwords: delve, unlock, elevate, seamless, robust
- repeated heading formulas like "Everything you need to..." or "Built for..."
- the "not just X, it's Y" sentence structure
- generic AI openers

## Design rules
Avoid the default look AI-generated sites fall into:
- no blue-purple gradients
- no default Inter font
- no uniform grids of identical feature cards
- no boilerplate skeleton of hero / features / testimonials / pricing / FAQ
- no cards with colored left borders
Match the palette and typography already in this repo. Do not introduce new colors or fonts without being asked.

## Before making changes
Ask before rewriting existing page copy. Show the plan before editing more than one file.
