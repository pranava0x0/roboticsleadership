# Robotics Industry & Policy Tracker

A live-updating dashboard consolidating robotics startups, government policy, industry data, and market signals. Built for investors, policymakers, founders, and congressional staffers tracking the robotics acceleration.

**The thesis (adopted 2026-07-09, reframed 2026-07-17, see `improvement-plan.md`):** Robotics is where America's AI lead meets China's manufacturing lead. Neither side holds both today, and whether either advantage decides the decade is an open question — this site tracks what's measurable and shows its sources. Short form: "Where AI meets the physical world." Every page is a chapter of that argument; every chart must move the scoreboard.

**Stack:** vanilla HTML / CSS / JS + JSON files. No build step, no npm install, no backend. Serve `docs/` from any static host (GitHub Pages, Vercel, Netlify, Cloudflare Pages, or a local `python -m http.server`).

---

## What's in here

```
docs/                  static site, publish root
  index.html           dashboard
  companies.html       directory + detail panel
  policies.html        federal bills and agencies (collapsible sections)
  news.html            news + research items feed (filter/search)
  china.html           US vs. China robotics metrics & comparisons
  supply-chain.html    supply-chain ecosystem, manufacturing, capacity
  energy.html          energy systems & robotics data
  assets/
    styles.css         design system tokens + components (incl. BLUF callout)
    app.js             shared utilities (fetch, format, theme toggle)
  data/
    companies.json     101 companies, funding rounds, deployments
    policies.json      federal bills, state incentive programs
    state_policy.json  curated state-policy themes; State/City records in policies.json point at one via state_theme
    intl_policy.json   national robotics policy outside the US and China, targets quoted from each source
    reports.json       reports and testimony: findings, recommendations and figures, quoted with page numbers
    news.json          news + research items
    themes.json        cross-cutting narratives
    sources.json       scraper config
    supply_chain.json  supply-chain stages, companies, financing, chokepoints
    us_china.json      US vs. China robotics metrics & comparisons
    (energy data is embedded in energy.html as JS literals — no energy.json;
     integrity-checked by scripts/energy.test.js)

scripts/               Node.js scrapers (Node 18+, no deps)
  scraper-news.js      RSS aggregator (Federal Register, IEEE Spectrum, TechCrunch)
  scraper-policy.js    Federal Register search
  validate.js          schema check across all data files (now incl. state_policy)
  make-share-card.py   regenerates docs/assets/share-card.png (OG image) — run after thesis copy changes
  site-metrics.js      page weight (gzip), request count and internal-link check; `npm run metrics`, `--append` logs to data/metrics/
  uat-scroll-probe.js  paste-in browser probe: screens of scroll per page at desktop and phone width (history in data/metrics/uat-scroll.jsonl)
  layout-guards.test.js  regression guards for the scroll-depth and mobile-overflow fixes
```

---

## Running locally

Any static server works. Three options:

```bash
# Option 1: Python
python3 -m http.server -d docs 8000

# Option 2: Node (no deps)
npx --yes serve docs

# Option 3: just open docs/index.html in a browser
# (Note: fetch() of local files needs a server. Option 1 or 2.)
```

Then visit <http://localhost:8000>.

---

## Updating data

### Manual edit

Edit `docs/data/*.json` directly. Every record needs:
- a stable `id` (kebab-case slug)
- at least one `source_url` (entries without sources are rejected by reviewers)
- today's date in `last_updated`

Validate after editing:

```bash
node scripts/validate.js
```

### Scraping

```bash
# News: Federal Register, IEEE Spectrum, TechCrunch
node scripts/scraper-news.js

# Policy: Federal Register robotics-related rules
node scripts/scraper-policy.js
```

Scrapers append to the JSON files in-place. Diff before committing.

GitHub Actions wiring is planned (see `backlog.md`); for now, the cadence is manual:
- News: daily-ish
- Policy: weekly (Monday)
- Companies: weekly + ad-hoc as funding rounds break

---

## Conventions

- **Read-before-edit.** See `AGENTS.md`.
- **Cite primary sources.** Every numeric claim has a `sources[]` entry. No source → record doesn't ship.
- **No paraphrasing.** News summaries quote verbatim or are curator-written; never LLM-paraphrased.
- **Curator-only classifications.** `impact_tier`, `sentiment`, `data_confidence` are human calls, not LLM-generated.
- **Append-only news.** New articles append; deduplicate by `source_url`.
- **Source attribution.** Every record carries its origin (`source_url` or `sources[]`).

---

## Project hygiene

- **`backlog.md`** — what's next
- **`issues.md`** — what's broken
- **`security.md`** — supply-chain advisory sweep log
- **`CLAUDE.md`**, **`AGENTS.md`**, **`DESIGN.md`** — folder-level principles + this project's overrides
