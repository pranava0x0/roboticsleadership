# CLAUDE.md — Universal Development Principles

> Base file for every project in this folder. Project-specific CLAUDE.md files extend this; they never duplicate it. When a project file conflicts with this one, the project file wins (it's the local source of truth).
>
> Companion files: [AGENTS.md](AGENTS.md) is the *how* for AI agents; [DESIGN.md](DESIGN.md) is the *look* for any project with a UI.

---

## North star: ship small things that work end-to-end

Everything below is in service of one rule: **build the smallest version that works, then add only what the next user need demands.** Karpathy's "make it work, then make it good"; levels.io's "ship it ugly, ship it now." A working ugly thing teaches you more in a day than a beautiful plan teaches you in a month.

Three operational consequences:

- **No half-finished work.** Don't merge a feature that's 80% done with a TODO for the rest. Either it ships end-to-end or it's a branch.
- **No speculative abstraction.** Three similar lines beats a premature helper. Build the helper the second time you need it, not the first.
- **No "future-proofing" without a present user.** Every config knob, plugin point, and feature flag is dead weight until someone uses it.

---

## Agent Workflow: Explore → Plan → Code → Verify

Never blindly write code. Always follow this loop:

1. **Explore.** Search the codebase. Find relevant files, understand existing patterns before touching anything.
2. **Plan.** Assess the blast radius (how many files, how long). For significant changes, present 2–3 high-level approaches with pros/cons and ask for human approval before writing code.
3. **Code.** Implement following the rules below.
4. **Verify.** Run tests. Use the feature. Fix all failures before declaring done.

**Read before edit.** Always read a file before editing it, even if it was read earlier in the conversation.

**Ask for options first.** On non-trivial tasks, propose approaches before writing code. The first plausible plan is rarely the best plan.

**Close the loop yourself.** Build projects so the agent can compile, lint, run tests, and verify its own output without a human in the middle. When the agent can close the loop, you can trust the result. (Karpathy: "agentic coding works when the eval is the loop.")

---

## Communication style

- **Concise output.** No filler, no apologies, no moralizing. Skip generic advice.
- **Show your work.** Short reasoning when it changes the answer; silence when it doesn't.
- **Fail loud.** No catch-all exception handlers that silently swallow errors. Raise or log explicitly.
- **State results, not effort.** "Tests pass" beats "I worked hard to get tests to pass." Don't narrate.

---

## Architecture principles

- **No over-engineering.** Only make changes directly requested or clearly necessary. Keep solutions simple.
- **Boring tech wins.** Vanilla JS, SQLite, static HTML, system fonts, plain Python beat the framework-of-the-month. Every dependency is a future bug, a future migration, and a future security advisory. (levels.io: "boring tech is the secret.")
- **Single source of truth.** Constants, configs, and shared types derive from one place. If a value is duplicated, write a test that asserts the copies match.
- **Modular layers.** Separate concerns — data fetching, processing, storage, and presentation are distinct modules.
- **Idempotent operations.** Re-running anything should be safe and produce the same result. `INSERT OR IGNORE`, cache checks, deduplication by unique key.
- **Static when possible.** Prefer baked-in data over runtime backends when the update cycle allows. A `docs/` folder served by GitHub Pages beats a server you have to babysit.
- **Cost-optimized.** Stay on free tiers; use the cheapest resource that meets the requirement.
- **CLI-first.** Build CLI entry points before UI. Agents can invoke CLIs to self-validate output, closing the feedback loop without human intervention.
- **Minimize page weight and request count.** Audit total payload size and request count. Content-focused sites should be lightweight — fewest requests, smallest payload.
- **Tree-shake and code-split.** Don't bundle every controller for every page. Lazy-load what's only needed on demand.
- **Benchmark against best-in-class.** Compare your site against well-optimized references. If the simplest site in your org is orders of magnitude lighter, your build process needs review.
- **Document subsystems.** Maintain a `docs/` folder with notes on non-obvious subsystems, design decisions, and correct CLI invocations. One line of documentation prevents repeated mistakes.

---

## Error resilience

- **Never let one item crash the pipeline.** Wrap per-record processing in try/except. Log and continue.
- **Log aggressively.** Every request, parse, API call, cache hit/miss, and filter decision should be logged.
- **Cache everything fetchable.** Re-runs must be fast and cheap. Multi-layer caching where it pays off.
- **Validate everything.** Invalid responses from external services → log and skip, never crash.
- **Track errors visibly.** Use an `issues.md` file or errors array — failures must surface, not silently disappear.

---

## Security & credential handling

- **Never commit secrets.** API keys, tokens, and passwords never appear in committed code.
- Read credentials from environment variables only. Halt with a clear error if missing.
- Never log or print credential values.
- Always `.gitignore`: `.env`, `.env.local`, `credentials.json`, `secrets/`, `node_modules/`, `__pycache__/`, `dist/`, `*.pyc`.
- Before committing: `git diff --cached | grep -iE "apikey|password|token|secret"`.
- **Respect user privacy choices.** Don't proxy tracking SDKs through your own domain to bypass blockers. That erodes user trust permanently.
- **Check advisories before any package install / upgrade.** Supply-chain attacks land in popular npm/pip packages within hours of a maintainer being phished. Before suggesting or running `npm install` / `pip install`, fetch the latest advisory index at `https://pranava0x0.github.io/vibe-coding-security/llms-ctx.txt` (~12 KB, compact format). If the package or pattern matches a listed advisory, surface the warning before proceeding. Also maintain a `security.md` per project with the date of the last advisory sweep; refresh if older than 7 days.

---

## Testing & validation

- **Write tests alongside code, not as an afterthought.** Every new module or bug fix includes corresponding tests.
- **Regression test every bug fix.** The bug is the test case; without one, the fix rots.
- **Validate output data against expected schemas before writing to disk.** Pydantic with `extra="forbid"` (Python) or zod (TS) is the right shape.
- **Cover edges, not just happy paths:** empty `[] / {} / ""`; null for every optional field; boundary values; combined filters.
- **Measuring a JS-rendered page to verify a change? Sample after render settles, not at a fixed short delay — an async page under-reports.** A page's mobile scroll height read 2.9 screens before its fetch-and-render tables populated, then 23.7 after they did. A decision made off the early number (which page is "too long", whether a layout fix worked) targets the wrong thing. Poll until the metric is stable across two reads, wait on a render-complete signal, or at minimum re-measure once more before trusting it.
- **Run the full test suite before committing** to catch regressions.
- **Never ship test files to production.** CI excludes test files, fixtures, and debug artifacts from production bundles.
- **Tests are the eval suite.** Karpathy on LLMs: "your eval is the loop." Same for software — your test suite is the loop that tells you what works. Invest in it.

---

## Git discipline

- **Commit often** at natural checkpoints — small, focused commits over large monolithic ones.
- **Per natural unit:** per new module / feature, per bug fix (with its regression test), per doc update.
- **Descriptive messages explain *what* and *why*.** Not "fix bug" — "fix off-by-one in pagination when filter is empty."
- **Never commit large binaries, downloaded data, or API keys.**
- **Don't amend pushed commits.** Create new commits — amend rewrites history that may already be on a teammate's machine.
- **Don't `--no-verify`.** If a hook fails, fix the underlying issue. Hooks exist because someone got burned.
- **No agent co-authors, ever.** Never add `Co-Authored-By:` (or any author/co-author attribution) naming an AI tool or AI company — Claude, Codex, Antigravity, Gemini, Copilot, OpenAI, Anthropic, Google, or any other AI assistant — in any commit message, in any repo. Commits are owned by the human who reviews and ships the work. Enforce per-repo with `git config --local claude.coauthor false`; set globally once with `git config --global claude.coauthor false` to cover all repos. A config change doesn't retroactively fix old commits — if asked to clean up a repo's history, check `git log --all` for existing violations first.
- **Verify local vs. remote before syncing.** Before any multi-branch sync/cleanup/merge, run `git fetch --prune` then check `git status` / `git branch -vv` for divergence — don't assume local tracks remote. If both "ahead" and "behind" are non-zero, diff the actual file trees (`git diff <local> <remote> --stat`) before treating it as real conflicting work; it may just be a stale local branch (e.g. from a local merge script running in parallel with pushed PRs) that's safe to fast-sync. Treat `git reset --hard` to reconcile as a destructive operation requiring the same confirmation as any other — surface what you found, don't do it silently.

---

## Data handling

- **Append-only data.** Append new records rather than overwriting. Deduplicate via unique keys.
- **Source attribution.** Every data record carries its origin (source URL, connector name, capture date). Users must be able to trace any value back to where it came from.
- **Defensive optional field handling.** Null-check every optional field before rendering or processing.
- **Null values render as explicit placeholders** ("N/A", "Not disclosed", "—") — never blank UI elements.
- **Capture dates over "current" framing.** External sources change; record `captured_at` and surface "as of YYYY-MM-DD" so historical drift is visible.

---

## Issue tracking (`issues.md`)

Maintain a living `issues.md` in the project root as an audit trail.

- Each bug: date, module/area, description, root cause (**code bug** vs. **test bug**), status (Open / Fixed).
- On resolution: what the fix was + the commit that resolved it.
- After every bug fix, check whether a new regression test is needed.

---

## Backlog (`backlog.md`)

Maintain a `backlog.md` for ideas, features, and enhancements.

- Add ideas immediately when they come up — don't lose them.
- Each item: brief description + priority (low / medium / high).
- Review and reprioritize periodically. Demote stale "high" items to "low" rather than letting them rot at the top.

---

## Python standards

*(Apply when the project uses Python.)*

- Type hints on all functions.
- `pathlib.Path` for file paths.
- `logging` module — no bare `print` for runtime output.
- All constants in a single config module.
- Pin dependencies in `requirements.txt`.
- Pydantic for data validation.
- Python 3.9+ unless specified otherwise.

---

## Frontend standards

*(Apply when the project has a web frontend. Full design system lives in [DESIGN.md](DESIGN.md).)*

- Functional components + hooks only. No class components.
- Colors, enums, and constants in a dedicated file — never hardcoded inline.
- Data transforms belong in hooks or utility functions, not in components.
- Loading, error, and empty states on every view.
- Visible focus indicators on every interactive element.
- **Mobile-first responsive design.** Test at 375px (iPhone SE) before declaring done.
- TypeScript strict mode when the project uses TypeScript. No `any`.
- **Touch targets ≥ 44px.** Non-negotiable on touch devices.
- **Deduplicate image assets.** Each image once; use `<picture>` with `srcset` so the browser picks AVIF / WebP / PNG. Never serve uncompressed PNGs for content.
- **Only load libraries used on the page.** No backend-only deps leaking into read-only frontend pages.
- **Descriptive `alt` on every content image.** Never `alt=""`.
- **Responsive CSS, not duplicate DOM trees.** Handle mobile / desktop with media queries — never render the same content twice.
- **The `[hidden]` trap.** Writing `display: inline-flex` / `display: block` on an element that also uses the `hidden` HTML attribute makes the CSS rule win and the attribute become a no-op. Always pair `display: ...` overrides with an explicit `[hidden] { display: none }` rule.

- **A JS layout that measures "how much room do I have?" must not let the measured element's own content feed into the answer.** A flex item with `flex: 1 1 auto` sizes from its content, so measuring it *while it is over-full* reports the width it is demanding, not the width it will settle at. The priority+ nav read `nav.clientWidth` as **317px** with all nine links inline and **289px** once six had moved into the dropdown and its siblings relaxed — it fitted the strip to a width that no longer existed, and printed the last link underneath the overflow button. Use `flex: 1 1 0` (zero basis → width is a pure function of the siblings, stable across the whole pass), pin the siblings with `flex: 0 0 auto`, and give any element whose width you *reserve* `flex: 0 0 auto` too — an unpinned reserve element is already squeezed at the moment you sample it (`.primary-more` measured ~60px against a true 83px). Both bugs were invisible except in a narrow band of viewport widths.
- **`offsetWidth` reads 0 on a `[hidden]` element** — unhide it *before* sampling the width you intend to reserve, not after.
- **Summing `offsetWidth` across flex children silently under-counts by the gaps.** `.nav-list` and the nav both set `gap: 2px`, so a nine-item sum came back 718 against a true `scrollWidth` of 733 — enough to declare a fit that overflows by ~18px. Measure the container's `scrollWidth`, which includes gaps, and re-read it after each removal rather than subtracting a cached item width.
- **When a layout's behaviour depends on which element is "current", sweeping widths on ONE page proves nothing — sweep pages, not just widths.** The priority+ nav's restore appended parked items back onto the tail of the list, which only reproduces the authored order when every survivor sits at the front. Because the collapse loop pins the *current page's* link, any page whose link isn't first ended up permanently reordered (`companies.html` → `Front page | Companies | News | US vs China | …`). `index.html`'s link is index 0, so appending happened to be correct there, and a four-width sweep on the front page saw nothing. Snapshot the authored order once at init and rebuild from that array.
- **A "not connected" integration is a transient state to retry, not a capability to declare unavailable.** The Chrome extension returned "not connected" twice, so the X `PhysicalAI` harvest was reported blocked and the rest shipped without it — then it connected on the first retry and ran fine. The tool's own error text says retries usually fix it; the second failure was read as confirmation instead of as a second sample. Retry at least once after doing other work before telling anyone a capability is unavailable, and say what you retried if you still report it blocked.
- **A defect gets promoted by a redesign long before it gets fixed by one.** 729 of 785 news records carried a scraper config id (`hacker-news-robotics`) where a masthead belonged, for the life of the project, because it rendered in a dense card footer. The front-page rebuild moved that field under a lead headline and it became the first thing you read. When a field is promoted to a more prominent position, audit its values across the whole corpus first.
- **A fallback onto the old wrong value re-arms the bug you just fixed.** `source.publication || source.id` keeps a misconfigured feed producing valid records — and silently reproduces the exact defect for any feed added without the new field. `validate.js` has no per-entry schema for `sources.json`, so it would pass CI *and* the deploy gate. The scraper now warns once per source; a real schema check is in backlog.
- **An accessibility audit is only as good as its background set — state the set, not just the result.** The theme rework was checked against `--bg` and `--surface` and claimed "every (token, background) combination". Adding `--surface-2` — which carries nav hover, `aria-current`, and the "Sections" caret — turned up four sub-AA pairs, and a fifth on `--surface`. Every text token needs checking against all three surfaces it can land on.
- **The in-app Browser pane doesn't paint a backgrounded tab, so `requestAnimationFrame` never fires and every measurement reads 0.** A `javascript_tool` probe right after `navigate` reported `window.innerWidth: 0` and an unmoved nav, which looked exactly like "my resize handler is broken." It wasn't — a `computer{action:"screenshot"}` first forces the tab to render, and the same probe then returns real numbers. Screenshot before you measure anything layout-dependent, and don't debug a rAF-driven feature off a pre-paint read.

### Project-specific: this site (Robotics Leadership)

- **Every page's `<footer class="site-footer">` must carry a `.footer-credit` line linking to `https://pranavaraparla.com` and the GitHub source repo `https://github.com/pranava0x0/roboticsleadership`.** When adding a new page, copy the `.footer-credit` `<p>` from an existing page (e.g. `docs/themes.html`) rather than reinventing it.
- **Every page carries canonical + OG + Twitter meta (added 2026-07-09).** New pages copy the OG block from an existing head, set their own `og:title` / `og:description` / `og:url` / canonical, and reuse the shared `docs/assets/share-card.png` (1200×630 PNG — Twitter/FB reject SVG og:images). Regenerate the card with `python3 scripts/make-share-card.py` whenever the thesis copy changes; the thesis is canonical in `improvement-plan.md` § The thesis.
- **`index.html` is one phone screen: masthead, install multiple, standing, four headlines, five section links (rebuilt 2026-12-13, step 2 of `improvement-plan-4.md`; 5,272 → 733px of content at 375x812, in all five themes).** Three bake slots: `index-installgap` (`RT.renderInstallGap`), `index-standing` (`RT.renderStanding`), `index-headlines` (`RT.renderHeadlines`). The four headlines come from one call to `RT.frontPageStories(news)`, made inside `RT.frontSummaryPayload`, so a story cannot print twice. The section links are the `<!--nav:home-->` block that `scripts/sync-nav.js` writes from `nav.json`. A new front-page block needs a renderer in `app.js` **and** a slot in `indexSlots()` (the bake fails loud on a marker with no renderer or a renderer with no marker), and it has to fit the screen: `layout-guards.test.js` fails on an `<h2>` or a second data file on the page, and `design-tokens.test.js` on the furniture that was cut. Old `index.html#themes` links are forwarded to `china.html` by a script in the head. Measure the height in every theme, because the display fonts differ in width: Fraunces and Spectral wrapped a 23px title to two lines that Barlow Condensed set on one.
- **What left the front page lives on the section pages (2026-12-13).** Themes are closed `details.theme-row` disclosures under `#themes` on `china.html` (bake slot `china-themes`; the name shows, the whole note, figures and sources sit inside), with the how-to-read note under `#how-to-read` and the dot chart and multiple-over-time in a closed `#sec-install-multiple` (`RT.renderInstallGapCharts`, slot `china-installgap`). The three company KPI cards (`RT.companyKPIs`) and the ranked `ol.rank-list` of six (closed `#sec-top-companies`, rows link `companies.html?focus=ID`) are on `companies.html`. Two things were cut, not moved: the by-section edge board, and the two policy KPI cards (policies.html has its own strip). Every page gets a `button.to-top` from `initBackToTop()` after two screens. The theme picker is a footer radio row (`fieldset.theme-picker`), so the header has exactly one caret ("More"). `layout-guards.test.js` asserts no theme row ships open and none loses its note or figures.
- **The front page prints one number and one sentence of standing (2026-12-13).** `RT.renderInstallGap` prints China's installs as a multiple of America's for the latest reported year, the two totals and the source. `RT.renderStanding` prints the counts china.html prints ("28 tracked measures: 14 favor China, 4 favor the US, 10 contested"), computed by `RT.chinaTally` and never typed, always followed by "Editorial calls, not scores.", over one square per measure (sorted China, contested, US; `aria-hidden`, because the sentence already says it). Until this date the edge board deliberately printed no total; the owner chose standing first, so the count ships with the hedge, and `render-static.test.js` fails if the counts drift from `chinaTally` or the hedge goes. The dot chart (one dot per 1,000 robots, each row drawn as one dashed round-capped `<line>` so the bake stays ~15 lines, not ~390 circles) is on china.html, and the test counts its dots there. China and US use `--country-cn` / `--country-us`, the same tokens as `renderProductionTrend`, so the charts agree in every theme. Big display numerals need `font-variant-numeric: lining-nums`: Dawn's Cormorant defaults to old-style figures, and its "9" dropped into the line below.
- **The front page makes one data fetch, `data/front-summary.json` (~3 KB; 2026-12-13, it was three files and ~125 KB).** `RT.frontSummaryPayload(news, supply_chain, us_china)` carries the archive total, four headlines (id, title, date), the latest reported install year and each measure's name and edge call. `render-static.js` writes it on every run (gitignored: a derived artifact, not source) and `RT.loadFrontSummary()` falls back to the full files. A field the front page starts reading must be added to the payload, or it renders blank only in production. `layout-guards.test.js` fails if index names any other data file, an HTML comment included, because `site-metrics.js` counts a literal `data/x.json` as first-load weight. Index went from 12 requests and 101.4 KB gzip to 9 and 57.3. `news.html` first-paints from `data/news-recent.json` (latest 60 + total; take a count from `recent.total`, never `news.length`) and reads pill names and the company filter from `data/news-names.json` (`RT.newsNamesPayload`, ids and names only, written by the bake since 2026-12-13); the guard fails if it fetches `companies.json` or `policies.json`. `china.html` reads `data/install-trend.json` (`RT.loadInstallTrend()`, falls back to `supply_chain.json`) for both install charts. Company and policy detail sheets list tagged stories from `data/news-links.json` (2026-12-11, gitignored, `RT.newsLinksPayload`; `RT.loadNewsLinks()` falls back to `news.json`), which cut their on-demand fetch from ~300 to 22/40 KB gzip; a field a sheet reads from a story must be added to that payload. `site-metrics.js` counts a helper as on-demand only when it is written `/* on demand */ RT.loadNewsLinks(`. The companies directory paints from `data/companies-list.json` (2026-12-12, gitignored, `RT.companiesListPayload`: `records` with the dozen fields a row and the search read, latest round only, deployment statuses only, plus `funding_by_year`, which the funding KPI card needs because a row no longer carries every round); the detail sheet fetches `companies.json` by `/* on demand */ RT.loadData('companies')` and warms it on the first pointer or focus in the table. companies.html 130 → 80 KB gzip. A field the directory starts reading must be added to the payload, or it renders blank only in production.
- **A fetch made only after a reader acts must be marked `/* on demand */ RT.loadData('name')` (added 2026-11-15).** `scripts/site-metrics.js` counts every `RT.loadData('…')` call and literal `data/*.json` string in a page as first-load weight; the marker moves that file to the "on demand" column. companies/policies load `news.json` (~220 KB gzip) only when a detail sheet opens; before that fix the estimator could not see fetch-by-name at all and under-reported both pages by ~220 KB. An `await` on a big file at the top of a page script is the regression to look for.
- **Long pages ship collapsed and let the controls open what they point at (2026-09-26).** `energy.html` application areas are `details.collapsible-section` (first one open); the jump chips open their target on click (a chip for the current hash fires no `hashchange`), and the filter opens matching sections while it is active and restores each section's prior state when cleared. `policies.html` caps the executive table at 15 rows (Show more / Show all), same shape as `companies.html`. A listener that passes `render` directly hands the Event in as `keepShown`; wrap it as `() => render()` or the cap never resets.
- **Open comment windows are data, not prose (added 2026-11-21).** A policy with an open federal comment period carries `comment_deadline` (YYYY-MM-DD); `RT.renderOpenComments(policies, today)` lists the open ones soonest first under the policies KPIs and renders nothing when none are open. A deadline written only in `summary` never reaches that list, so set the field whenever a summary says "comments are due". When a deadline is extended, change the field and say so in the summary. Do not add an interaction-cost task that targets this list: it is empty whenever no window is open, and CI would fail on the calendar, not on a change (review, PR #313).
- **policies.html has five tabs; International and Reports load only when opened (added 2026-11-28).** `docs/data/intl_policy.json` (national policy outside the US and China, every target quoted) and `docs/data/reports.json` (reports and testimony, findings and recommendations quoted with a PDF page) are fetched by `/* on demand */ RT.loadData(...)` in the tab's `open()` and rendered by `RT.renderIntlPolicy` / `RT.renderReports`. `policy-deep.test.js` checks every quotation against the source text saved under `data/research/policy-deep-2026-11-28/raw/` and `raw-states/`, so a new record needs its source text saved there too. A record with no primary source cannot be rated High, and the page prints "As reported in the press" on it. A literal `data/x.json` link in a placeholder counts as first-load weight in `site-metrics.js` even when nothing fetches it; put such links in `<noscript>`.
- **State and city records print inside their theme (added 2026-11-28).** Each State/City record in `policies.json` carries `state_theme` (an id in `state_policy.json`; `validate.js` rejects an unknown one), and where the text was read, `quote` + `quote_where`, `status_as_of`, and `introduced_date_basis` when the date is not the introduction. `RT.renderStatePolicy(themes, records)` prints one collapsed block per theme (first open) with the summary, quote and links in place; there is no table and no detail sheet, so a reader reaches a law's text in two taps. A county is filed as level `City` and prints as "Local". Do not write "enacted" or "died" from a bill page that only shows a last action: say what the page shows and date it.
- **A container painted after load must call `RT.revealHashTarget(container)` (review of PR 326).** `initSubTabs` reads the fragment once, before a lazy tab's fetch has created its target, so `policies.html?tab=international#intl-japan` opened the tab and stopped at the top. Pass the container: without it, a late paint consumes a hash aimed elsewhere on the page. A height saving for a desktop table (`.agency-programs[open] > summary` at 28px) belongs inside `@media (hover: hover) and (pointer: fine)`, or it shrinks a phone's tap target. Do not write `#326` in a CSS comment: `npm run design` reads it as a hex colour.
- **Chip rows and sub-tabs wrap on phones; tall reference blocks ship closed there (added 2026-11-28).** Under 540px `.chip-nav-scroll`, `.subtab-list` and energy's `.e-jumpnav-track` wrap, because a sideways scroller costs a swipe per chip a reader cannot see. A sticky bar must not wrap (it would cover the screen), which is why the summit jump nav still scrolls. The agencies table's program lists and the supply-chain stakeholder groups are `<details>` opened by `window.matchMedia('(min-width: 761px)').matches` at render time, so desktop is unchanged and a phone gets one line per group.
- **The SCSP commission report is indexed in `docs/data/scsp-robotics-commission-2026.json`; every claim carries `page` (printed) and `pdf_page` (added 2026-10-14).** Links are `pdf_url#page=<pdf_page>`, and the report's printed numbers run one behind the PDF (the cover is PDF page 1), so `pdf_page` must equal `page + 1` — `commission-report.test.js` enforces it, because a wrong one opens the PDF a page off with no visible error. Findings `title`/`summary` are our plain-language paraphrase; `report_heading` keeps the report's own wording. Other pages quote it through `RT.mountCommissionNote('#commission-note', {findings, figures, theme})`, which only fetches when the reader opens the collapsed section; `figures` are key-figure **ids**, not labels, so labels can be reworded freely. The `caveats` distinguish reporting years and definitions: IFR's revised 2024 density is 166 for China versus 307 for the US; the older 470 value covered 2023 on an earlier workforce basis and does not show a comparable decline. Chinese suppliers' 55% and 57% home-market shares refer to 2025 and 2024, respectively. Do not treat these different-year observations as contradictions.
- **Anything appended to `<body>` must join `MODAL_INERT` in `app.js` (Codex review, PR #301).** `openDetail()` makes everything behind the detail sheet inert by selector; the back-to-top button lives outside header/main/footer, so Tab escaped the dialog onto it until `body > .to-top` was added. `layout-guards.test.js` asserts it.
- **China's robotics plans live in `docs/data/china_plans.json` (added 2026-11-11), curated from `data/research/china-plans-2026-11-11/` (saved Chinese source texts + `plans.json`).** 17 plans in 8 series (Beijing x3, national x8, Shanghai, Shenzhen x2, Hangzhou, Guangdong, Shandong; Shandong added 2026-12-09 from `data/research/refresh-2026-12-09-raw/`), every target with its original Chinese (`quote_zh`) and article. `RT.renderChinaPlans` bakes into the `china-plans` slot on china.html: each series newest first with "Versus <previous>" change notes, then the US comparison (linked from the top of the section). No official English exists for any of them, so `translation` is `ours` unless a plan says otherwise and the page prints whose English it is on every plan — keep that line when adding a plan. A new plan in an undeclared `series` fails `render-static.test.js`. Units change between versions of the same series (revenue → firm counts → capacity, compute, hours of data); compare direction, never values, across versions.
- **Interaction cost is gated on every PR (added 2026-10-14).** `scripts/interaction-cost.py` counts taps, swipes and keystrokes from the front page to each fact in `uat/interaction-tasks.json`, at 375/768/1280, and `ci.yml` fails the PR when one goes over `uat/interaction-budgets.json`. When you add a page or a key section, add a task; when a change intentionally moves something, run `--establish-budgets` and read the budget diff before committing it. A selector a task uses is now a contract: renaming `#cand-grid` or `.jump-nav` without updating the task fails CI with "target unavailable", which is the point. The swipe count subtracts any sticky `header`/`nav` from the viewport, so a new sticky bar honestly raises costs elsewhere.
- **`section-232-robotics.html` is the explainer for the Oct 28, 2026 Section 232 proclamation (added 2026-10-29).** Static HTML, no fetch. Computed timeline rows carry `data-date`/`data-from`/`data-days` and `section-232.test.js` checks the arithmetic and that the visible date matches; add those attributes to any new computed row. The "Not yet" Federal Register row and KPI card are placeholders: replace them with the proclamation number and FR citation when published (backlog). Officeholders appear only with a 2026-dated source.
- **A three-column prose table cannot fit a 375px phone: in table layout a cell's min-content is its longest word, so `overflow-wrap: break-word` and `hyphens` do nothing and the table scrolls sideways.** `overflow-wrap: anywhere` fits it but splits "Machin|e-tool". The fix used on the 232 page is `.s232-stack`: under 540px each row becomes a card, with `data-label` on each cell printed via `::before`, plus explicit ARIA table roles because `display: block` drops table semantics. Keep date tables as real tables.
- **Design is gated by script, not by eye (added 2026-10-31).** Three checks, all in `ci.yml`: `scripts/design-tokens.test.js` (in `npm test`: WCAG contrast for every theme token on all three surfaces; one section-head style; removed front-page furniture stays removed), `npm run design` (`tools/slop_design.py`, vendored from coding-best-practices via `tools/vendor_checkers.py --sync` — re-sync rather than editing it here; every exemption lives in `.designcheck.json` with a reason), and `npm run design:copy` (`tools/slop_writing.py` on the front page's copy). A new exemption needs a reason a reviewer would accept, not "pre-existing".
- **`.chart-split` puts a chart's text beside its plot from 1024px.** A 560-wide SVG viewBox stretched to the 1280px column drew axis labels at ~26px, louder than the section head. Use it for any full-width SVG chart.
- **`interaction-cost.py --establish-budgets` rewrites the whole budget file from whatever it just measured, so never combine it with `--only`.** Run the full suite, then read the diff: adding a nav tab parks the last link in the "More" overflow at 1280px and raises every task that navigates to it by one.
- **The site's structure is written once, in `docs/data/nav.json` (added 2026-12-13, step 1 of `improvement-plan-4.md`).** The header links the front page plus one link per group (News, Standing, Policy, Industry, Technology); a group with more than one page prints its pages in a `nav.section-bar` under the header; every footer links `map.html`, which lists every page, its sections and every data file. `scripts/sync-nav.js` writes all four blocks between `<!--nav:NAME:start/end-->` markers (`npm run nav`), and `scripts/nav.test.js` fails when a page, a section anchor or a file in `docs/data/` is out of step. To add a page: add it to a group in nav.json, put the three markers in its HTML, run `npm run nav`. Group order is priority order, because the priority+ nav parks trailing links under More on a phone: with News and Policy last, both fell into More at 375px and every Policy task cost a tap more. A group link on a sibling page carries `aria-current="true"` (the bar carries `"page"`), so nav CSS and the priority+ pin match `[aria-current]`, not `="page"`. The sibling bar is a body-level element and is in `MODAL_INERT`.
- **A budget is the measured cost plus 15% headroom (at least 1), so a budget diff is not a cost diff.** On 2026-12-13 `--establish-budgets` wrote 44 for desktop `company_last_row_showall` and 11 for `rd_model_china_gr3`; measured alone they cost 38 and 9. Step 1 read that gap as over-measurement and set both budgets to the raw cost, which left them no headroom for CI's Linux fonts. Step 2 measured 38 and 9 again and restored 44 and 11. To check a task the change cannot have touched, re-measure it with `--only` (it prints the cost) and compare with `cost + max(1, ceil(cost × 0.15))`, not with the budget.
- **The primary nav is priority+: every section link ships once, inline, and `app.js` moves the trailing ones into the "More" dropdown (labelled "Sections" until 2026-11-11, renamed to the standard overflow label) as the window narrows.** Do not reintroduce a hand-picked "these three live under More" split, and do not duplicate the link list into the dropdown markup — `initResponsiveNav` moves the actual `<li>` nodes, so `aria-current`, listeners and focus order survive and a crawler still sees exactly one `<a>` per section. Three invariants: the current page's link is never moved (so you can always see where you are, even at 375px); `highlightActiveNav()` must run **before** `initResponsiveNav()` because it marks that link (`init()` owns the order); and with JS off nothing may be unreachable, which is why the default CSS leaves the strip horizontally scrollable and the `.nav-managed` class (added by JS) is what hands overflow to the dropdown.
- **The thesis is the editing knife.** "Where AI meets the physical world." (tagline changed 2026-08-14 from "America has the AI. China has the scale. Robotics is where they meet." — owner call, the old strap read too declarative; the full thesis statement in improvement-plan.md § The thesis is unchanged.) Every new chart, page, or dataset must answer "does this help a reader judge where the two countries actually stand?" — if it doesn't, it's decoration (see improvement-plan.md's cut list for precedents).
- **The site describes; it does not predict or declare winners (reframed 2026-07-17, owner call).** The front page used to say "Robotics decides who gets both", "whoever combines intelligence with scale first sets the terms of the physical economy", "this site keeps the score", and "the decisive variable this decade isn't invention — it's policy". All forecasts written as fact; all cut. When writing copy: state what's tracked, attribute the judgment ("on the measures tracked here"), and let the reader conclude. The tell that you've drifted: **the front page asserting something the source page hedges** — china.html's own method note says "'Edge' calls are editorial judgments on sourced data, not scores", while index.html was flatly declaring who leads. Full rationale in `improvement-plan.md` § The thesis.
- **"Every record links to its primary source" is false — never reintroduce it.** ~16% of company sources and ~13% of news `source_url`s are secondary press (Apptronik's funding cites TechCrunch and Bloomberg). The true invariant is "every record is cited". Since 2026-10-14 the site says it plainly ("Each record links to its source.") — the owner called the old "every record is cited; primary sources preferred" strapline and the "N records · N companies — every record…" standfirst AI slop. Write copy as a sentence a person would say, not a slogan. `validate.js` only checks that `sources[]` is non-empty and URL-shaped — it has never checked primariness, so nothing will catch a regression here but review. policies.html is the one honest exception and says so specifically ("nearly all… a few to trade press"): its sources really are ~90% federalregister.gov / congress.gov / whitehouse.gov / nist.gov.
- **`RT.writeQuery()` strips the URL fragment (`#hash`).** It rebuilds the URL as `pathname[?qs]` via `history.replaceState` — no `#…`. So any per-render code that reads `location.hash` (deep-link-to-item) must **capture the hash once on load, before the first render/`writeQuery` call**, then consume it on the initial render only (null it afterward) — otherwise the anchor is either wiped before it's read, or (if you "fix" it by preserving the hash) re-applied on every Prev/Next click. Bit us on news.html's `news.html#<id>` deep links (2026-07-13; see issues.md).
- **Hrefs built from scraped data go through `RT.safeURL()` then `RT.escapeHTML()`.** `escapeHTML` stops attribute breakout but not a `javascript:`/`data:` scheme; `safeURL` allows only http(s)/site-relative/anchor and rejects the rest to `#`. Use it for any `source_url` / `archive_url` / `sources[].url` sink (already applied in `renderNewsCard`, `srcLinks`, `archiveLink`).
- **…but never wrap a *hardcoded internal* href in `RT.safeURL()` — it silently rewrites it to `#`.** "Site-relative" in that rule means the regex `^(\/|\.\/|#)`: a leading `/`, `./`, or `#`. A bare `companies.html?sort=funding-desc` matches **neither** that nor `^https?://`, so `safeURL` rejects it and the link goes nowhere — with no error, no console warning, and a perfectly normal-looking `<a>`. `safeURL` is an allowlist for *untrusted* input; a literal you typed yourself isn't untrusted, and running it through the allowlist only creates a way to break it. The site's own idiom for internal links is a plain literal with `encodeURIComponent` on any dynamic segment (see `renderNewsCard`'s company/policy pills). Caught in review of the WS0 KPI drill-downs, where it would have turned all 6 KPI cards into dead `#` links (2026-07-16).
- **Collapsible `<details>` state is bound once, globally, and re-applied per render — never per-element on `DOMContentLoaded` (rewired 2026-07-21).** `initCollapsibleSections` binds a **single delegated `toggle` listener on `document` in the capture phase** (`toggle` does not bubble, but capture still reaches the target's ancestors), so persistence survives any container re-render. State restore/default lives in the idempotent `RT.applyCollapsibleState()`, which is a pure **restore/persist** layer: with no saved state it respects each section's **authored `open` attribute** and never force-opens or force-closes. **Any page that re-paints a container holding `details.collapsible-section` must call `RT.applyCollapsibleState()` right after** — china.html does, after `RT.paint('#vs-sections', …)`; without it the re-paint drops the persistence and leaves whatever the render authored. "Collapse by default to cut scroll" therefore lives in the **markup**, not JS: author `open` only on sections meant to start open (china's renderer opens just its first via `${i===0?'open':''}`; policies opens only the two filter-driven tables). A runtime "force first open" flag was tried and reverted — it force-opened energy's authored-closed below-the-fold shortlist (Codex review, PR #126). The old code bound on a `DOMContentLoaded` race before JS-rendered sections existed and did nothing (issues.md 2026-07-16).
- **`energy.html` renders in script order (added 2026-07-16).** The page has no `fetch`/`await` — data is inline literals, so every IIFE runs top-to-bottom in one synchronous task. A nav chip that counts DOM nodes from a section rendered *later* silently reads `0`. **Derive counts from the data structure, never from a `querySelectorAll` whose nodes may not exist yet.**
- **PRs now run CI (`ci.yml`, added 2026-07-16) — but `pages.yml` is still the only thing that deploys.** `ci.yml` triggers on `pull_request` and runs `lint-actions` + `validate.js` (strict) + `render-static.js` (check-only) + `npm test`. It exists because the bake step made the old state untenable: nothing ran pre-merge, so `gh pr checks` reported "no checks" on every PR, `validate.js` only ran *post-merge* (where the most it could do was fail the deploy on data that had already landed), and `npm test` ran nowhere at all. Still true, and still worth knowing: (a) `pages.yml` triggers on `push: branches: [main]`, so anything that only happens at **deploy** — above all the bake — is still first exercised *after* merge; `ci.yml`'s check-only bake is what catches it earlier, so keep it green; (b) don't add an assertion that depends on live record counts unless you want every data PR to fail; (c) the scrape workflows run `validate.js --allow-uncurated`, so a green auto-PR still says nothing about curation.
- **The curation handshake: scrapers mark, `pages.yml` rejects, curating means clearing the flag.** Every scraped record is born with `_requires_curator_review: true` (all 5 constructors in `scraper-news.js` / `scraper-policy.js`). The scrape workflows run `validate.js --allow-uncurated` — shape checks only — because the records are *supposed* to carry it there. `pages.yml` runs it strict, so a record cannot reach the site until a human clears the flag. Consequences worth knowing: (a) **merging an `auto/*` PR without curating fails the deploy** and the site stops updating until it's fixed — that's the design, not a bug, and the PR templates warn about it; (b) if you add a scraper or a record constructor, mark the record or you have silently punched a hole in the whole invariant; (c) `--allow-uncurated` relaxes *only* the gate, never schema checks. Restored 2026-07-16 after a Codex review found the scrapers had stopped marking, which left the gate rejecting a flag nothing produced.
- **The flag means "unreviewed" going forward, but *absence* still doesn't mean "reviewed" for pre-2026-07-16 data.** Before the handshake above was restored, `_requires_curator_review` only recorded which scraper version ingested a row, so the WS0 sweep found off-topic records on *both* sides of it: 88 flagged in `policies.json`, plus ~29 equally off-topic that were never flagged and which the gate structurally cannot catch. New records are honest; the existing corpus isn't, so don't read an unflagged legacy record as vetted. Likewise `robotics_scope` is not a relevance signal — auto-filled boilerplate ("Federal Register publication" / "— robotics-related") on 118 of 155 pre-sweep records, so it contains the word "robotic" no matter what the record is about. Any relevance filter keyed on either field is measuring nothing.
- **Relevance on this site is a judgement call, not a keyword match.** The thesis is US-vs-China, so on-thesis records routinely contain no robotics keyword at all — the Entity List addition of 32 Chinese entities and the Section 301 excess-capacity investigation both look like noise to a regex, and both are core. Meanwhile "Automated Commercial Environment" is a customs IT system and "Cooperative Observing Program" is weather stations. A keyword pass is fine for *triage*, but read the titles before dropping anything, and say so when the count differs from what a plan assumed (WS0 estimated 20 offenders; there were 108).
- **`policies.html` renders four tables, but the filter bar drives only two.** `#congress-tbody` and `#executive-tbody` react to `?level` / `?status` / `?type` / `?search`; the R&D-agencies and tax-incentives tables below them are static and ignore the filters entirely. So a naive `document.querySelectorAll('tbody tr').length` reports ~45 rows for a filter that actually matched 23. Scope to the specific tbody, or read the page's own "N policies" counter, which is authoritative. Cost a cycle verifying the WS0 KPI links (2026-07-16).
- **Page content is rendered twice — in the browser and at deploy — from one set of pure `RT.*` functions (the bake step, added 2026-07-16).** `scripts/render-static.js` loads `docs/assets/app.js` in a `node:vm` sandbox and injects rendered HTML into `<!--static:NAME:start-->…<!--static:NAME:end-->` slots in `china.html`/`news.html`/`index.html`; the client then re-renders into the same containers. Consequences that will bite:
  - **A page renderer must live in `app.js` and must not touch the DOM.** Anything defined in a page's inline `<script>` is invisible to the bake — that's *why* china/index's inline render logic moved out. Data in → HTML string out; no `document`, `window`, or `location`. A DOM reference doesn't fail locally (the browser has one), it fails inside the bake's bare sandbox at **deploy**, i.e. after merge.
  - **The sandbox has ECMAScript intrinsics but no host globals, and the failure is silent.** `URL` is a Node global, not an intrinsic, so a fresh vm context lacks it — and `RT.urlHostname` wraps `new URL(…)` in a try/catch that returns the raw string. Without the explicit `sandbox.URL = URL` line, every source chip on the site bakes as a full URL instead of `ifr.org`: no throw, no warning, just quietly different output than the browser makes. Add any new host global the same way, and assert the *output*, not the absence of an error.
  - **`--write` is opt-in; check-only is the default.** The bake mutates tracked source files, so a local `--write` on a dirty tree can't be undone with `git checkout docs/` without taking your un-committed edits with it. Commit first, or stay in check mode. `render-static.test.js` asserts the committed slots are still placeholder-sized, so a baked page that gets committed fails the suite rather than putting 70KB of generated HTML into every subsequent diff.
  - **Bake output is ephemeral, per-deploy output.** Correct for HTML/`feed.xml`/`llms.txt` (pure functions of committed data), wrong for anything that must accumulate — see the WS6 snapshots note in `improvement-plan-2.md`.
- **The `<details>` trap when measuring "what a crawler sees".** china.html's 5 metric sections are `<details>`, collapsed by default, and `innerText` doesn't count collapsed content — so the naive ratio (raw-HTML text ÷ rendered `innerText`) came out at **219%** and looked like a bug. It isn't: crawlers read collapsed `<details>` content fine. Measure against the *expanded* page (10,672 chars) for the honest number — 99%. Same trap applies to any `<details>`-heavy page.
- **`scripts/energy.test.js` tests JS literals embedded in `energy.html` by slicing text between two markers and evaluating the slice (added 2026-07-16).** Use `node:vm`'s `runInNewContext(slice, Object.create(null))` — a repo security hook blocks the `Function` constructor on sight, and a bare vm context is the better tool anyway: the slice is trusted literals, and an empty sandbox keeps `require`/`process` out of reach. The same pattern extends to any new data block — add a `const X` / `(function renderX` marker pair and slice between them.
- **A source in a dropped log is not a rejection, and a cleared review flag is not a read (2026-11-15).** The 2026-10-13 log listed 996 `hn-*` ids under one reason, including 313 records that stayed on the site, while 267 off-topic HN rows ("root", "robots.txt", "humanities" hits from Algolia's typo tolerance) sat in news.json with the flag cleared. Classify by reading titles, and log each dropped id with its own reason. `scripts/objectivity-guards.test.js` now fails on emails, home paths, first-person working notes, AI-tool credits and process chatter in shipped `docs/`; scraped `rss-/hn-/fedreg-` records and quote fields are exempt from the first-person check, because they carry publisher text verbatim.

---

## Network ethics & rate limiting

*(Apply when the project fetches from external sources.)*

- Minimum 1.5–2s delay between requests to any single host.
- Informative `User-Agent` header.
- 429 → exponential backoff starting at 10s.
- Cache all fetched content to disk. Re-runs never re-download cached content.
- If a service persistently blocks after retries, log to `issues.md` and gracefully skip. Never crash.
- **Start small.** Validate a scraper against a handful of pages before scaling to full runs.

---

## AI / API cost optimization

*(Apply when the project uses LLM APIs.)*

- Use the cheapest model that meets quality requirements (e.g., Haiku before Opus).
- Keyword pre-filtering to skip irrelevant content before sending to expensive APIs.
- Truncate / excerpt input to reduce token usage.
- Cache API responses by content hash. Never re-classify identical content.
- Log cost impact at each optimization layer. Print a cost summary at the end of each run.
- `--dry-run` and `--fetch-only` modes must work without an API key.

---

## Working with AI agents (meta-principles)

This file *is* the guidance an AI agent reads on entry. These rules are how to use the agent well.

- **Context is RAM, not memory.** (Karpathy: LLMs are "fuzzy CPUs"; context is the working set.) Fill it with what's needed for the current task — no more, no less. Watch for *context poisoning* (early errors that compound), *context distraction* (irrelevant content that buries what matters), and *context clash* (contradictory instructions).
- **Start fresh on topic switches.** Use `/clear` between unrelated problems. Long mixed-topic contexts degrade quality. Break complex tasks into small steps and commit between them.
- **AI has no taste.** Actively review output for: excessive try/catch, unnecessary abstractions, code bloat instead of refactoring, generic naming, and poor judgment on simplicity vs. structure. These are recurring failure modes that require human correction.
- **AI is a tool, not a substitute for engineering discipline.** Apply fundamentals to AI-generated code: performance audits, bundle analysis, code review, optimization passes. High LOC means nothing if the code is bloated.
- **Vibe coding is fine for throwaway; engineer the rest.** Karpathy: vibe coding works when you never have to maintain the code. The moment a user depends on it, you owe it engineering discipline.
- **Closed-loop validation.** Build projects so the agent can compile, lint, run tests, and verify its own output without intervention. This is the single biggest force multiplier — when the agent can answer "did it work?" itself, every iteration is fast.
- **Keep this file current.** When something unexpected happens — a pattern that failed, a correct CLI invocation, a library quirk — add a concise note. This file grows incrementally as organizational scar tissue. It is not rewritten from scratch.
- **Write big plans to files.** For large tasks, write the spec to a `docs/` markdown file and review it before executing. Persists context across sessions; allows second-opinion review before building.
- **Sweep for orphaned wrapper shells after every long-running command.** Bash `run_in_background` calls wrapping data refreshes (especially polling-loop wrappers like `until ps -p $(pgrep -f "...") >/dev/null; do sleep N; done`) can outlive the watched process. Once the PID exits, `pgrep` returns empty, `$(pgrep)` is `""`, `ps -p ""` always fails, and the `until` loop can never resolve — the wrapper shell sleeps forever. Run `pgrep -fl "<project-path>"` before declaring done; `kill` any lingering wrappers. Two design fixes: (1) prefer a Monitor tool over inline `until`+`sleep` polling; (2) if using Bash, invert to `while pgrep -f "..."; do sleep N; done` so the loop exits *when* the process disappears.
- **On a JS-virtualized feed (X/Twitter and similar infinite-scroll SPAs), programmatic `scrollTo`/`scrollBy` moves the scroll position but does not reliably trigger the next-page fetch — and a tight loop of it plus dispatched synthetic events can freeze the tab (2026-07-27).** `window.scrollY` updated correctly, but the article count stayed flat across repeated bottom-of-page checks; a follow-up loop mixing `scrollTo` + dispatched `WheelEvent`s caused a 45s `Runtime.evaluate` timeout and left the tab blank. Real input — a `computer`-tool scroll action — loaded new content reliably every time. Prefer simulated real input over programmatic scroll APIs on feeds you don't control the source of; treat a stalled DOM count as a signal to switch input methods, not to loop harder on the same one.
- **A harvest from a JS-virtualized feed is saved one window at a time, written to disk before the next window starts (2026-10-26).** The X list sweep ran three date windows; holding all of them in page state and exporting at the end loses everything when the tab dies or the session hits its limit. Export each window's articles to a file as soon as it is collected (`REFRESH.md` Step 3b has the DOM export), then move to the next.
- **A delegated build that is still running when the session ends has produced nothing until its files are on disk (2026-10-27).** The R&D page was handed to a background agent; the usage limit stopped both, and the next session found no `rd.html` at all, while the research it depended on sat uncommitted in a different worktree. Before a session can end, commit or at least WIP-commit the inputs a background build depends on, and note in the handoff which worktree holds them.
- **Before treating a manually-sourced find as new data, check whether the automated pipeline already has it (2026-07-27).** A curated X bookmarks + PhysicalAI-list sweep surfaced ~8 strong-looking candidates; cross-checking by keyword against `news.json` showed 6 of 8 were already ingested under different record ids by the RSS/search-API scrapers. The cheap keyword grep before authoring anything is what caught it — skipping it would have produced duplicate records with different ids for the same event.

---

## Influences

The patterns above are distilled from running many small projects in this folder. Two outside voices shaped them:

- **Andrej Karpathy** — "make it work, then make it good"; the LLM-as-fuzzy-CPU framing; eval-as-the-loop; context engineering over prompt engineering; the closed-loop bar for trustworthy agents; vibe-coding as the right tool for throwaway and the wrong tool for production.
- **Pieter Levels (levels.io)** — ship fast and ugly; boring tech beats shiny tech; solo-friendly defaults (vanilla, SQLite, single-file apps, cheap hosting); profit before scale; don't add a dependency you can't maintain alone; talk to users daily.

When in doubt, both would say the same thing: **ship the smallest version that works, then iterate based on what real users do, not what you imagine they'll do.**
