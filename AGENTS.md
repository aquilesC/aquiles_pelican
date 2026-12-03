# Project Agent Guidelines

## Python Virtual Environment
- **Always activate the virtual environment before running any Python commands or tools**:
  ```bash
  source .venv/bin/activate
  ```
  Alternatively, explicitly use `.venv/bin/python`, `.venv/bin/pip`, or `.venv/bin/pelican`.
- Never install Python packages globally or outside `.venv`.
- The Python version is pinned in `.python-version` / `runtime.txt` to match Cloudflare's build image (currently 3.14.8). Build the venv with a uv-managed interpreter so Homebrew upgrades cannot break it:
  ```bash
  uv venv --seed --python "$(cat .python-version)" .venv && .venv/bin/pip install -r requirements.txt
  ```

## Project Overview
- Static website built with Pelican and TailwindCSS.
- Node.js / npm is used for building and compiling TailwindCSS styles.
- Main theme is located in `themes/aquiles_theme/`.

## Key Commands
- CSS build: `npm run build:css`
- Site generation: `source .venv/bin/activate && make html` (or `make publish`)
- Open Graph images: `source .venv/bin/activate && make og-images`
- Development server: `source .venv/bin/activate && make serve`
- Link checking: `source .venv/bin/activate && make check-links` (or `make check-links-internal`)

## Owner Decisions (2026-12-02; full log in `../DECISIONS.md`)
- **Articles are personal.** Don't rewrite them. Templates, pages, metadata and schema may be changed.
- **This site is the persona hub.** The canonical Person entity is `https://www.aquiles.me/#person`. Other sites reference that `@id`; define the full node only here.
- **D1: no links out to Venturi Labs or Solbion.** Aquiles is not publicly their founder (it conflicts with his OrangeQS employment). This site never links to venturi-labs.eu or solbion.com, and never lists them in /projects/, llms.txt, `sameAs` or the Person schema. Keep `/solbion` → `/work/`. (They may link here; that is fine.)
- **Two-way links are encouraged** with Python for the Lab (`https://www.pythonforthelab.com/`), the digital garden (`https://notes.aquiles.me/`) and Dispertech: past or disclosed activities.
- **D4: AI crawlers allowed.** robots.txt allows all search and training bots. Don't add AI-bot disallows.
- **D5: workshops.** The most recent was NPL (UK), December 2024 (`github.com/PFTL/NPL_241202`). Earlier workshops (NPL, LMU, VU, TU Delft, FOTEC, Hamburg) are confirmed and listed in `../DECISIONS.md`.
- **D6: LinkedIn is the only social profile.**
  - Person `sameAs`/`rel="me"` = LinkedIn (`https://www.linkedin.com/in/aquic/`), GitHub and ORCID only.
  - No X/Twitter, Mastodon or Bluesky links.
  - Python for the Lab is a project, not a profile. Reference it as a founded Organization or Book, not in `sameAs`. Use its canonical URL `https://www.pythonforthelab.com/` (with www).
