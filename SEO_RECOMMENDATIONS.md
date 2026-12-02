# SEO recommendations: www.aquiles.me

*From the December 2026 portfolio audit. Evidence and file:line references: [`../seo-reports/aquiles.md`](../seo-reports/aquiles.md). Portfolio overview: [`../SEO_REPORT_2026-12.md`](../SEO_REPORT_2026-12.md). Owner decisions: [`../DECISIONS.md`](../DECISIONS.md).*

## Goal

This site is the **hub of Aquiles Carattino's online identity**. The aim is not topical traffic; that belongs to PFTL and the garden. The aim is to **own the results for "Aquiles Carattino"** and be the page that Google, LinkedIn, ORCID and AI assistants treat as the canonical profile.

**Where it stands (Nov 2026):**
- About 500–1,500 impressions and under 10 clicks a month.
- Your name never shows up as a query in Search Console, and LinkedIn ranks first for it.
- No other site links here, except the garden's about page, which links to the non-www URL.

## Decisions that apply

- **Articles are personal:** don't rewrite them. Templates, pages, metadata and schema are in scope.
- **D1:** never link to Venturi Labs or Solbion, and never list them in /projects/, llms.txt or the schema. They may link here.
- **Two-way links** with Python for the Lab, the digital garden and Dispertech are encouraged.
- **D4:** allow all AI search and training bots.
- **D5:** workshops: NPL Dec 2024 and Apr 2024, Uni Hamburg Mar 2020, FOTEC Jun 2019, LMU Munich Apr 2019, VU Amsterdam Jan 2019 and Dec 2018, TU Delft Aug 2018.
- **D6:** LinkedIn is the only social profile. `sameAs`/`rel="me"` = LinkedIn, GitHub, ORCID.

## Already working (verified Dec 2026)

- [x] Legacy 301s (1,217 rules) work on Cloudflare, and all sampled garden targets return 200.
- [x] apex → www redirect; `aquiles-pelican.pages.dev` is noindexed.
- [x] Homepage ProfilePage/Person passes Google's rich-result test.
- [x] llms.txt exists and is the best in the portfolio.
- [x] Tag and category pages are `noindex, follow`.

## 1. Code fixes (this repo)

- [x] **Fix the escaping in the structured data.** `"{{ x|e }}"` writes `&amp;` and `&#39;` into JSON. Replace it with `{{ x|tojson }}` (no surrounding quotes) in:
  - `work-page.html`, `service_page.html`, `article.html`, `work.html`
  - `contact.html`, `archives.html`, `index.html`
  - Live on `/phd/`, `/services/workshop/`, `/python-for-the-lab/`, `/vsparticle/` and `/services/golden-hour/`.
  - *S effort, M impact.*
- [x] **Shared Person include** (`includes/person_jsonld.html`). Output the full node on `/` and `/work/` (the `/work/` ProfilePage currently points to a Person defined only on `/`), and a `{@type, @id, name, url}` stub wherever `#person` is referenced. *S, M.*
- [x] **Clean up `sameAs` and `rel="me"`** (D6). Set `PERSON_PROFILE.same_as` in `pelicanconf.py` and `base.html:56-64` to LinkedIn `https://www.linkedin.com/in/aquic/`, GitHub and ORCID.
  - Remove `pythonforthelab.com` from `sameAs`: it's a project, not a profile. Reference it as an Organization or Book instead.
  - Add Scholar and Wikidata once they exist. *S, M.*
- [x] **Book schema:** the URL currently goes through a redirect. Use `https://pythonforthelab.com/books/` and add:
  - `isbn: 9781716517686`, `publisher: Lulu.com`, `numberOfPages: 190`, `bookFormat: Paperback`.
  - Change `PYTHON_FOR_THE_LAB_URL` to the URL without www. *S, L–M.*
- [x] **DOIs on the ScholarlyArticles:** add `identifier` (DOI) and `sameAs: https://doi.org/…` for each paper. Add the PyNTA preprint (doi `10.20944/preprints201906.0251.v1`). *S, M.*
- [x] **Advertise the full-text Atom feed.** Add `<link rel="alternate" type="application/atom+xml" href="/feeds/all.atom.xml">` in `base.html` and a footer link. Disable or link the category feeds. *S, L.*
- [x] **OG images for pages:** extend `generate_og_images.py` to `content/pages`. Today 12 pages use `default.png`, including home, /work/ and services. *S, L–M.*
- [x] **BlogPosting `description`** (`article.html:40`): use the same expression as the meta description (`seo_description`). *S, L.*
- [x] **llms.txt** (`templates/llms.html`):
  - Add a "Projects" section (PFTL, garden, Dispertech, Scipreneurs; **not** Venturi or Solbion).
  - Add disambiguation: "not Marcelo D. Carattino (renal physiology)".
  - Add DOIs, the ISBN and the thesis link.
  - Change "LinkedIn (Source of Truth)" to "canonical profile: www.aquiles.me". *S, M.*
- [x] **robots.txt:** it already allows all. Optionally add explicit allow groups for the AI bots (D4). *S, L.*

## 2. New hub pages

- [x] **/projects/**: one card per property with role, years and an outbound link: OrangeQS (current employer), Python for the Lab (book, blog, courses), the digital garden, Dispertech, Scipreneurs, open source (`experimentor`, PyNTA, `static_website_builder`).
  - Schema: an `ItemList` of Organization/CreativeWork/SoftwareSourceCode with `founder`/`author` = `#person`.
  - Link it from the header and the footer.
  - **No Venturi or Solbion.** *S, H.*
- [x] **/publications/**: the book (ISBN), 5 papers with DOIs, the PhD thesis (Leiden handle `hdl.handle.net/1887/46596`) and the PyNTA preprint, with links to ORCID and Scholar. Use ScholarlyArticle, Thesis and Book schema. This page is the key to telling you apart from Marcelo Carattino. *S, H.*
- [x] **Fix /phd/** ("Crawled – currently not indexed"). Add the thesis handle, defence date (9 March 2017), supervisor (Prof. Michel Orrit) and a `Thesis` JSON-LD node, and link it from /publications/. *S, M.*
- [x] **Speaking / workshops** (D5). Rename the nav item to "Speaking" and put it in the header. Add a past-engagements list with an `Event` node each (`performer: #person`):
  - NPL Dec 2024 + Apr 2024
  - Uni Hamburg Mar 2020
  - FOTEC Jun 2019
  - LMU Munich Apr 2019
  - VU Amsterdam Jan 2019 + Dec 2018
  - TU Delft Aug 2018
  - Rename `/services/golden-hour/` → `/services/sparring/` with a 301. *M, M.*
- [x] **/media-kit/**: a 50-word and a 200-word bio, approved titles, a high-resolution **colour** headshot and the preferred URL "www.aquiles.me". Organisers copy it verbatim, which earns links with the right anchor text. *S, M.*
- [x] **/now/**: already exists in the garden; `/now/` 301s to `https://notes.aquiles.me/now/`. *S, L–M.*
- [ ] **Garden block:** a "Notes" nav item plus a "Recently tended notes" block built from `notes.aquiles.me/feed.rss`. On articles, a "Related notes" block keyed by tag, so article text stays untouched. *S–M, M.*

## 3. Metadata only (no article text)

- [ ] **Effectual reasoning** (849 impressions at position 6.9): its metadata changed on Dec 1, so re-check CTR around **5 Jan 2027**. If it's still under 1% at positions 5–7, test a meta description that leads with the definition. *S, L–M.*
- [ ] **Homepage title:** consider "Aquiles Carattino, PhD – Quantum & Deep-Tech Product Leader" to set you apart from other Carattinos. *S, L.*

## 4. Manual tasks (dashboards and accounts)

- [ ] **Search Console:**
  - Resubmit `https://www.aquiles.me/sitemap.xml`. GSC holds the old 37-URL version; it's 32 now.
  - Request indexing for `/phd/` after the fix, and for `/work/`.
- [ ] **ORCID** (0000-0002-1781-7565): import the works through the Crossref wizard, add a bio, add OrangeQS and VSParticle, add education, and settle the Utrecht University entry. *About 30 minutes; high impact.*
- [ ] **Google Scholar:** create or claim a profile and set its homepage to `https://www.aquiles.me/`. Then add it to `sameAs`.
- [ ] **Wikidata:** create items for the papers (from DOIs), then the book (from the ISBN), then you (ORCID, Leiden PhD, official website). Keep it factual; no Wikipedia autobiography.
- [ ] **LinkedIn:**
  - Set Website = `https://www.aquiles.me/` ("Personal").
  - Add the book with its ISBN and the papers with DOIs under Publications.
  - Feature /projects/.
- [ ] **GitHub:** align your location (the profile says Amsterdam, the site says Delft).
- [ ] **Goodreads / Amazon Author Central:** claim them for *Python for the Lab*.
- [ ] **D6 clean-up:** delete or park X (`@aquicarattino`), Mastodon (`@aquic@mastodon.social`) and Bluesky (`aquic.bsky.social`), or at least point their bios to www.aquiles.me.
- [ ] **Cloudflare:**
  - Add a one-hop redirect `http(s)://aquiles.me/*` → `https://www.aquiles.me/$1` (today it's two hops on http).
  - Before the garden adds more legacy paths, move the ~1,100 garden redirects into a Bulk Redirect list (the Pages limit is 2,000 rules).
  - Check the AI-bot settings (D4).
- [ ] **GA4:** add a hostname filter (exclude `*.pages.dev` and `localhost`) and filter the `aocr.org` referral spam.
- [ ] **Monthly check:** search "Aquiles Carattino" and "Carattino physicist" in an incognito window, and ask ChatGPT, Perplexity and Claude "who is Aquiles Carattino". Log which URLs show up.

## Success measures (by mid-2027)

- "Aquiles Carattino" → www.aquiles.me ranks #1–2, ideally with a knowledge panel.
- /phd/ and /publications/ are indexed.
- PFTL, the garden and Scipreneurs all link here. Venturi optionally does too, through its author box.
