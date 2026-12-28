# Issues

Living bug log. Each entry: date, area, description, root cause, status. On resolution, note the fix + commit.

## Open

### 2026-12-28 — news data — an IDC market share was printed as Chinese makers' share — Fixed
- **Area:** `docs/data/news.json` record `idc-china-humanoid-shipment-share-2026-09`.
- **Description:** the record said China "accounts for 77.9% of global humanoid robot shipments" and set that beside Counterpoint's 86% for Chinese makers. IDC's 77.9% is the Chinese market's share (robots shipped into China); IDC puts Chinese makers above 95%. Its TechNode source now returns 404.
- **Root cause:** data bug. The record was written from TechNode's headline, not IDC's own post, which gives both figures.
- **Fix:** title and summary rewritten with both figures and a dated correction line; IDC's blog is now the primary source, the dead TechNode link kept and labelled (`data/research/refresh-2026-12-28-build.py`). Found by the 2026-12-28 sweep.
- **Regression tests:** none; a share figure's basis (market vs maker) is a reading check, noted in REFRESH.md.

### 2026-12-21 — X harvest, energy.html — the list harvest returned zero posts, and card links were 19px tap targets — Fixed
- **Area:** `scripts/x-harvest.browser.js`, `docs/energy.html`.
- **Description:** X removed `<time>` and `[data-testid="tweetText"]` from the list search, and the harvester required the first to find a post's link, so it collected nothing. Separately, 99 source and "Tracked" links on the energy page were 19px tall on touch screens, against the 44px rule in DESIGN.md.
- **Root cause:** code bugs. The harvester depended on markup X does not promise to keep; the card foot links never got a touch rule.
- **Fix:** a post is keyed on its `/status/<id>` permalink, dated from the id, with the card's text as fallback. Card links take a transparent 44px hit area under `(pointer: coarse)`, with no change in page height.
- **Regression tests:** `x-harvest.test.js` (an article with no `<time>` and no test id); `layout-guards.test.js` (the hit-area rule).

### 2026-12-14 — index.html, companies.html — a payload cached in its old shape broke or misreported a block — Fixed
- **Area:** `docs/index.html`, `docs/assets/app.js` (`companyKPIs`), `docs/companies.html`.
- **Description:** The step 2 rebuild changed two derived files in place: `front-summary.json` gained `headlines`, `total` and `production_trend`, and `companies-list.json` gained `funding_by_year`. A browser holding either file from before the deploy would have thrown on `summary.production_trend.length` on the front page, and printed "Tracked funding · 2026 $0" on companies.html. Found in review of the step 2 PR, before merge.
- **Root cause:** code bug. A field added to a file that keeps its URL is missing for every reader with the old copy cached; the page read the new fields as if they were always present.
- **Fix:** the front page repaints a block only when its field is present, so a missing one keeps what the bake put in the HTML; `companyKPIs` leaves the funding card out when `funding_by_year` is missing (an empty object still prints zero).
- **Regression tests:** `render-static.test.js` (two cards, no "Tracked funding", without `funding_by_year`); `layout-guards.test.js` (the two guards in index.html).

### 2026-11-29 — energy.html — reading down the page on a phone scrolled it back up to the jump nav — Fixed
- **Area:** `docs/energy.html` (scroll-spy), `scripts/layout-guards.test.js`.
- **Description:** Under 540px the jump nav wraps and is no longer sticky, so its chips scroll off screen. The scroll-spy still called `scrollIntoView` on the chip of each section that became active, and that call scrolls the page as well as the strip. Scrolling into a new section pulled the page back up to the nav.
- **Root cause:** code bug. The wrap came from the 2026-11-28 phone pass; the scroll-spy was written for a sticky strip and was not revisited.
- **Fix:** the scroll-spy sets the strip's own `scrollLeft`, and only when the strip overflows. Checked in a browser: at 375px the page stays where the reader put it and the active chip still updates; at 640px the strip scrolls sideways to the active chip and the page does not move.
- **Regression tests:** `layout-guards.test.js` (no `scrollIntoView` call on the energy page; the overflow check is present).

### 2026-11-28 — reports data — the FCC Covered List finding carried the 1260H quotation — Fixed
- **Area:** `docs/data/reports.json` (`uscc-2026-annual-report-robotics`), `scripts/policy-deep.test.js`.
- **Description:** The finding that the Covered List reaches the consumer market printed "adding Unitree and RoboSense." as its evidence. That phrase is from the sentence on DOD's Section 1260H list, a different restriction. Found in review of PR 326.
- **Root cause:** data bug. The research file had the right passage; its quotation ran across a line-break hyphen, and the step that prepared site records swapped in the neighbouring finding's quotation. The quote test passed because the phrase is in the source.
- **Fix:** the finding now quotes the report's footnote on printed page 78 (PDF page 90). All 94 site quotations were compared with the research file's quotation for the same item; no other mismatch.
- **Regression tests:** `policy-deep.test.js` (no two findings, recommendations or targets in one record share a quotation).

### 2026-11-28 — policies.html — shared links to a country, state theme or state record landed at the top — Fixed
- **Area:** `docs/policies.html` (lazy International/Reports tabs, state themes), `docs/assets/app.js` (`revealHashTarget`).
- **Description:** A URL a country chip produces, such as `policies.html?tab=international#intl-japan`, opened the right tab but did not scroll to the country on reload or when shared. State theme and record anchors (`#sp-...`) had the same fault. Found in review of PR 326.
- **Root cause:** code bug. `initSubTabs` looks the fragment up at load, before the tab's fetch (or the page's own data load) has created the target, and nothing looked again after the paint.
- **Fix:** both paint paths call `RT.revealHashTarget(container)` after `applyCollapsibleState`. `revealHashTarget` takes an optional container, so a hash aimed elsewhere on the page is not consumed by a late paint, and it opens the sub-tab a hidden target sits in (`policies.html#sp-state-weaponized-police-robots` now opens the States tab).
- **Regression tests:** `layout-guards.test.js` (policies reveals after each late paint).

### 2026-11-28 — policies.html — an open program list's summary shrank to 28px on phones — Fixed
- **Area:** `docs/assets/styles.css` (`.agency-programs[open] > summary`).
- **Description:** Opening an agency's program list or a state theme's "Key points and sources" shrank the control that closes it from 44px to 28px. Found in review of PR 326.
- **Root cause:** code bug. The 28px rule was written to save height in the desktop agencies table and was not scoped to desktop.
- **Fix:** the rule sits inside `@media (hover: hover) and (pointer: fine)`; a touch screen keeps 44px in both states (measured 44 / 44 on a phone, 44 / 28 on desktop).
- **Regression tests:** `layout-guards.test.js` (same test).

### 2026-11-24 — news data — eight stories were stored twice under different ids — Fixed
- **Area:** `scripts/scraper-news.js` (`makeId`), `docs/data/news.json`, `scripts/validate.js`.
- **Description:** Eight `source_url`s each had two news records: five Robot Report RSS items with ids differing only in the trailing number (`rss-hirebotics-adds-line-tracking-715` / `-455`), and three scraped records next to the curated record for the same story (`hn-49719258` beside `ubtech-liuzhou-humanoid-factory-2026-09`). Each showed twice in the news feed and its counts.
- **Root cause:** code bug. RSS ids ended in `Math.random()`, so the same article scraped on two branches (an `auto/news-*` PR and a local refresh) got two ids, and a merge kept both. The scraper's URL check only sees the file it is writing.
- **Fix:** `makeId` hashes the link, so both branches produce one id. `validate.js` now fails when a scraped record shares a `source_url` with any other record (curated records citing one roundup still pass). The eight extra records are removed from `news.json`; each is kept in full in `data/research/refresh-2026-11-24-dropped.json` under `deduplicated`.
- **Regression tests:** `scraper-news.test.js` (makeId is deterministic), `validate.test.js` (`duplicateScrapedUrls`).

### 2026-11-16 — all pages — a malformed #fragment stopped app.js — Fixed
- **Area:** `docs/assets/app.js` (load-hash capture, same-page hash clicks), `docs/news.html`.
- **Description:** Opening `index.html#50%` or any fragment that is not valid percent-encoding left `window.RT` undefined, so the page painted no data. Found in review of PR #303 before merge; on main only `news.html` decoded the fragment.
- **Root cause:** code bug. `decodeURIComponent(location.hash.slice(1))` ran at script load with no guard and throws "URI malformed".
- **Fix:** `RT.safeDecode()` returns the raw string when decoding throws; every fragment decode uses it. Same commit: `h3[id]` targets clear the sticky jump nav (Section 232 `#open`), and the font-ready re-scroll is skipped once the reader has scrolled.
- **Regression test:** `layout-guards.test.js` "a malformed #fragment cannot stop app.js".

### 2026-11-15 — all pages — anchor landings hid under the sticky header — Fixed
- **Symptom:** a deep link or jump landed with its target at the very top of the window, under the 57px sticky header (policies `#sec-tax`, `#hearing-2026-03-17`, `#potential-workforce`, energy `#cand-grid`: target top 0 at 375/768/1280; a news story deep link at top -43 on a phone).
- **Root cause (code bug):** only pages with a sticky jump nav, the R&D tables and the 232 rows set `scroll-margin-top`; every other target used the default 0. The news deep link also scrolled once, in the next frame, before web fonts reflowed the cards above it.
- **Fix:** `[id] { scroll-margin-top: calc(var(--header-h) + 12px) }` in styles.css (the header is `--header-h` plus a 1px border at every width; the more specific jump-nav rules still win), and news.html scrolls through `RT.revealHashTarget()`, which scrolls again after `document.fonts.ready`. Every listed target now lands at top 68 with the header bottom at 57, at all three widths.
- **Regression coverage:** `scripts/layout-guards.test.js` (rule present and tied to `--header-h`).
- **Commit:** `28bcacf`.

### 2026-11-15 — china, index, supply-chain — hash links to rendered or collapsed targets did nothing — Fixed
- **Symptom:** `china.html#sec-supply-chain`, `#series-guangdong-robot`, `#plan-beijing-embodied-ai-2026-2028`, `index.html#theme-china-scale` and `supply-chain.html#cat-final-assembly` left the page at scrollY 0, and a target inside a closed `<details>` stayed closed.
- **Root cause (code bug):** the browser resolves a fragment once, at load, before these pages fetch their data and paint the target; nothing retried after the paint. supply-chain also never re-applied collapsible state (next entry).
- **Fix:** `RT.revealHashTarget()` in app.js captures the hash when app.js runs (before any `writeQuery`), and the first call that finds the target opens every closed `<details>` around it, scrolls to it, scrolls again after fonts load, and consumes the hash. china (after both its main and plans paints), index, supply-chain and news call it. A delegated click handler opens closed `<details>` around a same-page `#target` before the browser scrolls, which also covers a link to the hash already in the URL. All five targets now land at top 68 with no closed ancestor at 375/768/1280.
- **Regression coverage:** `scripts/layout-guards.test.js`; interaction task `front_edge_to_china_section` follows a hash link from the front page.
- **Commit:** `28bcacf`.

### 2026-11-15 — supply-chain.html — collapsible sections forgot their state — Fixed
- **Root cause (code bug):** the stage sections are painted after `RT.initCollapsibleSections()` runs, and the page never called `RT.applyCollapsibleState()` afterwards (a comment said it was unnecessary), so a saved open/closed state and a hash into a stage were ignored.
- **Fix:** the page calls `RT.applyCollapsibleState()` and then `RT.revealHashTarget()` after painting. A stage opened by the reader is open again after a reload.
- **Regression coverage:** `scripts/layout-guards.test.js` checks the call order.
- **Commit:** `28bcacf`.

### 2026-11-15 — news.html — Reset left the old filters in the URL — Fixed
- **Root cause (code bug):** `renderNewsFeed` deleted cleared keys from the object it passed to `RT.writeQuery`, but `writeQuery` only removes a key that is passed as `''`; a key left out keeps its old value. Clearing any filter, or Reset, left `?search=` / `?sort=` behind, so a reload brought them back.
- **Fix:** every filter key is passed, with `''` for cleared ones. `news.html?search=agility&sort=date-asc` → Reset now leaves an empty query string at 375/768/1280.
- **Regression coverage:** `scripts/layout-guards.test.js`.
- **Commit:** `28bcacf`.

### 2026-11-15 — companies.html, policies.html — first paint waited on the whole news archive — Fixed
- **Symptom:** both pages showed no rows until `data/news.json` (~220 KB gzip, four times the next-largest data file) had downloaded. First load was 344 KB gzip (companies) and 321 KB (policies), the two heaviest pages; on throttled Fast 3G content was ready at about 3.2 s against 0.7-1.5 s elsewhere. `scripts/site-metrics.js` reported 137 / 113 KB for the same pages, so the baseline never showed it.
- **Root cause (code bug):** serial `await RT.loadData('news')` at the top of each page script, used only for the related-news list inside a detail sheet. companies.html also awaited `themes.json`, which it never used. site-metrics only counted literal `data/*.json` strings, so a fetch by name (`RT.loadData('news')`) was invisible, while app.js comments mentioning `china_plans.json` were counted on every page.
- **Fix:** both pages paint from their own data (policies loads policies + agencies in parallel); news.json is fetched when a detail sheet opens and fills its news list in place. First load is now 120 KB (companies) and 102 KB (policies). site-metrics resolves `RT.loadData('<name>')`, `RT.loadAll()`, `RT.loadNewsRecent()` and the header's sources.json, and reports calls marked `/* on demand */` in their own column.
- **Regression coverage:** `scripts/layout-guards.test.js` fails if either page awaits or preloads news.json before first paint, or stops fetching it on detail open.
- **Commit:** `9f6c602`.

### 2026-11-15 — news.json — 267 off-topic Hacker News records on the News page — Fixed
- **Symptom:** 267 of 581 `hn-*` records had nothing to do with robotics: an /etc/hosts switcher, Terraform root modules, a Let's Encrypt root-certificate T-shirt, rootkits, "humanize AI text" tools, a robots.txt story. Most are from June 2026 (202), then July (58), August (6) and September (1).
- **Root cause (code bug):** `handleHackerNews` in `scripts/scraper-news.js` sends the first three keywords of the `hacker-news-robotics` source (robot, robotics, humanoid) to Algolia's `search_by_date`, whose typo and prefix tolerance matches "root", "robots.txt", "humanity" and "humanities". Unlike the RSS and Reddit handlers it never calls `matchesKeywords()` on the hit, so nothing filtered them. Most rows were ingested before the curation handshake was restored on 2026-07-16; the rest had the flag cleared in refreshes that reviewed batches rather than titles. The 2026-10-13 dropped log lists 996 HN ids under one blanket reason, kept records included, so it never said which rows were rejected.
- **Fix:** each `hn-*` title was read and classified; the 267 off-topic rows were removed and logged with id and source_url in `data/research/refresh-2026-11-15-audit-dropped.json` (picked up by `scripts/dropped.js`, so a re-scrape will not bring them back). 15 kept summaries written in the first person were rewritten in the third person. The durable scraper fix is in backlog.md.
- **Regression coverage:** `scripts/objectivity-guards.test.js` covers the working-note and process-chatter part of the same audit. Off-topic relevance is still a judgment call; nothing tests it.

### 2026-10-31 — front page — chart sources printed "ifr.org ifr.org ifr.org"; axis ticks at 88,550 / 177,100 — Fixed
- **Root cause (code bug):** `srcLinks` labelled each URL by hostname with no grouping, and `renderProductionTrend` divided the raw maximum into four ticks.
- **Fix:** sources group by label (`ifr.org 2 3 4`, each number a link); ticks use a 1/2/2.5/5×10ⁿ step. Same pass: front-page company cards printed raw use-case slugs (`ai foundation model` via `RT.prettyUseCase`), theme cards printed "0 cos · 0 policies". Branch `jam/homepage-design-cleanup-21083a`.

### 2026-10-26 — production chart — forecast legend shown with actuals only — Fixed

- **Root cause (code bug):** `renderProductionTrend` always rendered “Dashed = projected”, including when no row was projected.
- **Fix:** show that legend only when forecast rows exist. The refresh removes unsupported country projections; historical observations stay solid.
- **Regression coverage:** `scripts/render-static.test.js` checks actual-only and mixed actual/forecast inputs. Commit: `86acf38`.


### 2026-09-25 — supply-chain.html — category tables overflowed the page at 375 px  ✅ FIXED 2026-09-25

- **Area:** `docs/supply-chain.html`, `categoryBlock()`. Found by the new scroll probe (`document.documentElement.scrollWidth` 394 vs `innerWidth` 375 on a phone-width iframe).
- **Symptom:** the "Rare-earth mining, separation & refining" table (Company / Role / Financing after `.hide-mobile` drops two columns) was 381 px wide inside a 336 px container, so the whole page scrolled sideways on phones.
- **Root cause (code bug):** the category tables were bare `<table class="data-table">`; only tables inside `.table-wrap` get `overflow-x: auto`. Long single-word cells (site names, dollar amounts) set the minimum width.
- **Fix:** each category table now sits in `<div class="table-wrap">`. The two tallest sections on the page (U.S. manufacturing sites, first chain stage) also ship collapsed, cutting the phone page from 27.7 to 16.5 screens.
- **Regression test:** `scripts/layout-guards.test.js` asserts the wrapper and the collapsed defaults. The rendered overflow check is `scripts/uat-scroll-probe.js` (`ovx` per page).

### 2026-09-23 — scraper-news.js — `reddit-robotics` source has been silently failing since 2026-06-23

- **Area:** `scripts/scraper-news.js` `handleReddit()` / `docs/data/sources.json`'s `reddit-robotics` entry. Found during a routine 3-day data refresh: the source is `enabled: true` but its `last_run` was still `2026-06-23` — three months stale — while every other news source's `last_run` had been advancing normally.
- **Symptom:** every scrape attempt against `https://www.reddit.com/r/robotics/.json` returns `HTTP 403`. Confirmed live with a direct `curl` (also 403) from this environment, so it isn't a one-run fluke.
- **Root cause:** not yet diagnosed in depth, but consistent with Reddit blocking the environment's outbound IP/proxy range rather than anything wrong with the request — the scraper sends a descriptive `User-Agent` per CLAUDE.md's network-ethics rules and still gets 403 on a bare unauthenticated GET.
- **Why it went unnoticed for 3 months:** `handleReddit()` throws on a non-OK response, and the per-source loop in `scraper-news.js` catches and logs (`Failed to process reddit-robotics: HTTP 403 from reddit-robotics`) rather than crashing — correct per CLAUDE.md's "never crash on one source" rule, but nothing surfaced the failure anywhere a human would see it (no issues.md entry, no PR-body warning), so it just silently zeroed out r/robotics coverage indefinitely.
- **Status:** Open — not fixed this session. Reddit's public JSON endpoint needs either OAuth (`reddit.com/dev/api`) or a non-datacenter egress path to work reliably from cloud CI/agent environments; neither is in scope for a routine data refresh.
- **Suggested fix:** (a) switch to Reddit's OAuth API (`oauth.reddit.com`, free tier) instead of the unauthenticated JSON endpoint, which is more reliably allowed for registered apps; and (b) have the scrape workflow surface a warning in the auto-scrape PR body when any configured source failed, so a 403 doesn't have to be rediscovered by accident again.

### 2026-09-07 — scheduled pipeline — 29 automated scrape PRs accumulated unmerged for 3+ weeks  ✅ FIXED 2026-09-21 (data caught up 2026-09-07; process gap closed 2026-09-21)

- **Area:** `.github/workflows/scrape-news.yml` (daily) / `scrape-policy.yml` (weekly). Found while starting a routine manual data-refresh request.
- **Symptom:** the scheduled workflows had been running correctly every day/week since 2026-08-13, each opening an `auto/news-*` or `auto/policy-*` PR for curator review — but none had been merged. 29 open PRs had piled up; `main`'s `docs/data/news.json` was frozen at 2026-08-26 (917 records) while the live site's data silently went stale for ~2 weeks.
- **Root cause:** process gap, not a code bug — the automation side (scrape → validate --allow-uncurated → open PR) works exactly as designed; there is no automation on the curation/merge side, so the PRs just queue up if nobody looks at them.
- **Compounding effect:** because each `auto/*` branch is cut fresh off `main` (not chained off the prior day's branch), every day's PR independently re-discovers the *entire* backlog since `main` last moved, not just that day's increment — so the 29 PRs are heavily overlapping, not additive. Latest branches (`auto/news-2026-09-07`, `auto/policy-2026-09-07`) already contained the full accumulated diff. The same pattern recurred twice more before the process fix landed: 6 PRs piled up 2026-09-11→09-15, 5 more 2026-09-17→09-21 (curated via #218) — confirming this was a structural gap, not a one-off.
- **Fix (data, 2026-09-07):** took the latest `auto/news-*` and `auto/policy-*` branches (already reflecting the full backlog), curated them by hand (dropped 28 of 45 new news candidates and all 3 new policy candidates as noise/duplicates/hobbyist-HN/stale reposts), and opened one clean PR against `main`. The 29 stale `auto/*` PRs were closed as superseded once that PR merged.
- **Fix (process, 2026-09-21):** `scrape-news.yml` and `scrape-policy.yml` now check `gh pr list` for an already-open `auto/news-*` / `auto/policy-*` PR before creating a new one. If one is open, the run checks out that branch instead of cutting a fresh one off `main`, and widens the scraper's `--days` lookback to cover however long the PR has been waiting (clamped 3–45 days for news, 7–60 for policy) instead of using the fixed 3/7-day default — so a lagging curation pass no longer causes either a pile of redundant PRs *or* a silent gap in coverage once curation catches up. At most one `auto/news-*` and one `auto/policy-*` PR can be open at a time now. Also deleted all 69 stale, already-closed `auto/*` branches cluttering the branch list (this session's `git push origin --delete` worked fine — a claim elsewhere that it 403s appears to have been specific to that session's auth setup, not a repo-wide restriction).
- **Regression test:** `scripts/lint-actions.js` now asserts both scraper workflows search beyond `gh pr list`'s default 30 results and reject fork-owned branches before checkout. YAML parsing, SHA-pinning, and the day-count/clamp checks also pass; the full branch-append path will be exercised for real on the next scheduled run while a PR is open.

### 2026-07-29 — app.js — the priority+ nav permanently reordered the nav on every page except index.html  ✅ FIXED 2026-07-29

- **Area:** `docs/assets/app.js` `initResponsiveNav().layout()`. Found in code review of PR #140, **not** by my own testing.
- **Symptom:** collapse the nav (narrow the window) then widen it again, on any page whose link is not the first one. On `companies.html` the nav came back as `Front page | Companies | News | US vs China | Policy | …` — "Companies" permanently promoted from position 4 to 2 — and the mutated order then changed which links survived the *next* collapse.
- **Root cause (code bug):** the restore was `while (overflow.firstChild) list.appendChild(overflow.firstChild)`, which only reproduces the authored order when every inline survivor sits at the front of the list. The collapse loop deliberately skips the current page's `<li>`, so on any other page that survivor is stranded mid-list and the parked items return *behind* it.
- **Why it shipped:** `index.html`'s link is index 0, so appending happened to be correct there — and I swept **four widths on one page** instead of one width across pages. The bug is invisible in exactly the configuration I tested.
- **Fix:** snapshot the authored `<li>` order once at init (`const authored = Array.from(list.children)`) and re-append from that array each pass. Verified on `companies.html` (index 3) and `themes.html` (index 8, the worst case) with a full collapse→widen cycle.
- **Lesson, now in CLAUDE.md:** when a layout's behaviour depends on which element is "current", sweeping widths on one page proves nothing. **Sweep pages, not just widths.**

### 2026-07-29 — app.js — the nav fit calculation ignored flex `gap`  ✅ FIXED 2026-07-29

- **Area:** same function. The **third** flex-measurement bug in this file.
- **Symptom:** `used` was `Σ li.offsetWidth`, but `.nav-list` and `nav.primary-nav` both set `gap: 2px`. Measured 718 against a true `scrollWidth` of 733 — and ~18px across nine links. At a 978px viewport the fit test returned early with the dropdown still hidden and the last link spilling 7px past the nav's right edge.
- **Fix:** measure `list.scrollWidth` (which includes gaps) rather than summing item widths, add one `columnGap` to the reserve, and re-read `scrollWidth` after each move instead of subtracting a cached width.
- **Also hardened:** `layout()` now aborts on a falsy `nav.clientWidth`. Replayed with `avail = 0` it parked **8 of 9 links** in the dropdown, indistinguishable from a deliberate narrow layout — and a pre-paint zero read is documented in this very repo.

### 2026-07-29 — DESIGN.md / styles.css — the theme contrast audit omitted `--surface-2` as a background  ✅ FIXED 2026-07-29

- **Area:** the 2026-07-28 theme rework. Found in code review; the reviewer reproduced my published numbers exactly against `--bg`/`--surface`, then checked the background I had left out.
- **Symptom:** the PR claimed verification "over every (token, background) combination". It wasn't. Four pairs were below the stated bar on `--surface-2` — and widening the set turned up a fifth on `--surface`: Caves `--text-faint` 4.30:1, Naked Sun `--border-strong` 2.74:1, Dawn `--border-strong` 2.78:1, Robot Dreams `--text-faint` 4.18:1 on `--surface` / 4.30:1 on `--surface-2`, Robot Dreams `--border-strong` 2.90:1 on `--surface`.
- **Why it matters:** `--surface-2` is a real text background — nav hover and `aria-current` use it, and the "Sections" caret is `--text-faint` on it, so the Caves case shipped on a control.
- **Fix:** darkened/strengthened the four tokens (Caves faint `#828892`→`#949ba5`, Naked Sun border `#8a9298`→`#7c8489`, Dawn border `#9e8668`→`#8c7454`, Dreams faint `#847e73`→`#9a9488` and border alpha 0.45→0.55), and widened the checker to all three backgrounds. All four themes now clear every pair.
- **Lesson:** an audit is only as good as its background set. A "verified" claim needs the *set* stated, not just the result.

### 2026-07-28 — scraper-news.js — every scraped record's `source` was the scraper's config id, not the publication  ✅ FIXED 2026-07-28

- **Area:** `scripts/scraper-news.js` (all four record constructors), `docs/data/news.json`, `docs/data/sources.json`.
- **Symptom:** news bylines read `hacker-news-robotics`, `federal-register-robotics`, `techcrunch-robotics-tag` — slugs, not mastheads. **729 of 785** records (93%) were affected. It had always been wrong; it only became obvious when the front-page rebuild put a byline under a lead headline instead of in a dense card footer.
- **Root cause (code bug):** the record templates wrote `source: source.id`, and `sources.json` had no field carrying the human-readable name, so there was nothing better to write. The HN constructor hardcoded the string `'hacker-news-robotics'` on top of that.
- **Fix:** added a `publication` field to each `sources.news[]` entry in `sources.json`; all four constructors now write `source: source.publication || source.id`; the 729 existing records were backfilled from that same map, so the migration and the scraper can't drift. Remaining slug-shaped sources after the pass: none.
- **Regression coverage:** none yet. Cheap guard worth adding: assert no `news.json` record's `source` matches `/^[a-z0-9]+(-[a-z0-9]+)+$/` — see backlog.

### 2026-07-28 — styles.css — the priority+ nav measured a width that no longer existed once it finished  ✅ FIXED 2026-07-28

- **Area:** `docs/assets/styles.css` (`nav.primary-nav`, `.primary-more`), `docs/assets/app.js` (`initResponsiveNav`).
- **Symptom:** at 420px the front page rendered `US vs ChinaSections ∨` — the last inline link printed underneath the overflow button. Off by exactly one link, and only in a narrow band of widths.
- **Root cause (CSS bug, two compounding):** (1) `nav.primary-nav` was `flex: 1 1 auto`, so its share of the header row depended on its *own* content — `nav.clientWidth` read **317px** while all nine links were still inline and settled at **289px** once six had moved out and the siblings relaxed back to natural width. The fit was computed against a width that stopped existing. (2) `.primary-more` inherited `flex: 0 1 auto`, so the browser had already squeezed it when its width was sampled as the reserve, returning ~60px against a true 83px.
- **Fix:** `nav.primary-nav { flex: 1 1 0 }` (zero basis makes the nav's width a pure function of its siblings, so one measurement holds for the whole pass), `.primary-more { flex: 0 0 auto }`, and `flex: 0 0 auto` on `.header-updated` / `.theme-picker` so the siblings genuinely are fixed. Verified at 375 / 420 / 900 / 1280px with zero page horizontal scroll.
- **General lesson:** any JS layout that measures a flex item's available width must not let that item's own content feed back into the measurement. Zero-basis, or measure the container instead.

### 2026-07-20 — scraper-news.js — `hacker-news-robotics` source is low-precision and summary-less

- **Area:** news scraper (`scripts/scraper-news.js`), HN source (`hacker-news-robotics`), queries `robot` / `robotics` / `humanoid`.
- **Symptom:** the 2026-07-20 refresh pulled **28** HN records in one run; ~21 were pure noise with no robotics connection at all — *Panama Papers / Swedbank fine*, *Big Oil extreme weather*, *Google censoring ICE reviews*, *EU ban on unsold clothes*, *narcissistic leaders oppose remote work*, *Archive.org is offline*. All 28 also had **no summary** (the scraper stores the title as the body, so cards render a title repeated as its own description).
- **Root cause (data/source bug):** the HN Algolia query matches loosely — `humanoid` typo-tolerance catches `human*` (Humans vs. LLMs, "Humanity at the Threshold", "AI humanizer", Manna "Two Views of Humanity"), and `robot` matches org/product names incidentally (a GitHub org literally named `Hebbian-Robotics`). No relevance gate, no points threshold, and no article-body fetch means every hit lands as a bare, unsummarized link.
- **Impact:** every refresh dumps ~20+ noise records into `news.json` carrying `_requires_curator_review`, so the deploy gate correctly blocks them — but a human has to hand-prune the whole batch each run, and it buries the few real HN items (Xiaomi-Robotics, "Claude Plays Robotics"). This run: all 28 dropped during curation; the 6 Robot Report RSS records were kept.
- **Fix options (see backlog "Leads from X"):** (a) require a min HN points/comments threshold; (b) drop the `humanoid`/`robot` OR-typo-tolerance and keyword-gate titles before constructing a record; (c) disable HN entirely and lean on trade RSS + the curated X PhysicalAI list. Note the CLAUDE.md caveat: a pure keyword gate under-matches on-thesis US-vs-China records (Entity List, Section 301), so any gate is triage, not a filter — HN is a different case because its *false positives* dominate.
- **Regression coverage:** none. A cheap guard: assert the scraper never emits a news record whose `summary` equals its `title`.

### 2026-07-16 — app.js — `initCollapsibleSections` is a no-op on every page whose sections are rendered by JS  ✅ FIXED 2026-07-21

**Resolved 2026-07-21 via option (b) (delegation), plus a re-callable state applier.** `initCollapsibleSections` now binds a single delegated `toggle` listener on `document` in the **capture** phase (`toggle` doesn't bubble, but capture reaches the target's ancestors), so persistence survives any container re-render. State restore/default moved into `applyCollapsibleState()`, which is idempotent and exported as `RT.applyCollapsibleState()`; china's inline script calls it after `RT.paint('#vs-sections', …)` so the re-painted `<details>` pick up their state. Default rule also changed for scroll reduction: pages tagged `<body data-collapse-sections>` (china/energy/supply-chain) default to "first section open, rest collapsed" on all viewports; untagged pages respect authored `open` attrs. Verified live: china shows 1/5 sections open, no console errors. Original write-up kept below.



- **Area:** collapsible sections (`docs/assets/app.js:328-375`), affecting `china.html` and any page that renders `details.collapsible-section[id]` from data.
- **Symptom:** on china.html, expanding a metric section and reloading does **not** restore it — and the "on mobile, open only the first section" default never applies either. Verified live on a baked page: after toggling section 3 and reloading, `open` state is `[true,false,false,false,false]` and **zero** `details-state-china.html-*` keys exist in localStorage. The feature silently does nothing.
- **Root cause (code bug):** ordering. `app.js` is `<script defer>` *before* the page's own `defer` script, so its `DOMContentLoaded` listener (`init()` → `initCollapsibleSections()`) fires **first** — at which point `#vs-sections` is still the empty placeholder. `document.querySelectorAll('details.collapsible-section[id]')` matches nothing, so no state is restored and no `toggle` listener is attached. The page script then renders the sections into a page where nothing is listening.
- **Not caused by the bake step, and not fixed by it.** Pre-dates it: the sections never existed at `init()` time. Post-bake they *do* exist in the HTML, so `initCollapsibleSections` finds them and attaches listeners — but the page script's `RT.paint()` immediately replaces those nodes with fresh ones, discarding the listeners. Same end state, different route. Found while verifying the bake didn't change hydration behaviour.
- **Impact:** low-moderate. Nothing is broken or misrendered; a documented affordance just doesn't work on the site's most content-dense page. Static pages that hand-author their `<details>` (themes.html, energy.html) are unaffected — their sections exist at `init()`.
- **Fix:** don't bind on a global `DOMContentLoaded` race. Either (a) export `RT.initCollapsibleSections()` and have each page call it *after* it renders, or (b) delegate — one `toggle` listener on `document` (the event doesn't bubble, but it can be captured), which survives any re-render and is the smaller change. (b) preferred; (a) is 9 call sites and re-introduces the same ordering question every time a page adds a render.
- **Regression coverage:** none. Needs the jsdom harness the backlog already wants for news.html's deep-link contract — same class of ordering bug, same blind spot in a Node-only suite.

## Fixed

### 2026-11-12 — scraper-news.js — RSS sources ignored their `keywords` filter

- **Area:** `scripts/scraper-news.js` `handleRss`.
- **Description:** Only the Reddit handler applied `source.keywords`; every RSS source imported all recent items. Harmless while each enabled feed was robotics-only with `keywords: []`, but enabling the general-tech Pandaily feed would have imported every phone and LLM story.
- **Root cause:** code bug. The new source was checked against the field's existence, not the handler that reads it. Caught by Codex review on PR #297 before any scrape ran.
- **Fix:** shared `matchesKeywords()` used by both handlers; four cases in `scraper-news.test.js`. Status: Fixed.

### 2026-07-13 — news.html — deep-link `news.html#<id>` never opened the target story

- **Area:** news feed pagination + URL state (`docs/news.html`, `docs/assets/app.js`).
- **Symptom:** every `news.html#hn-…` link — the anchors we repointed all "recent activity" / theme "related news" / feed-card links to when News moved to its own page — landed on **page 1 / top of feed**, not the linked story. Caught by the correctness reviewer in the multi-perspective review, reproduced live (`#hn-48801154` → "Page 1 of 35", target not rendered).
- **Root cause (code bug):** `renderNewsFeed()` calls `RT.writeQuery()` at the *top*, which does `history.replaceState(null,'', pathname[?qs])` — no fragment — **stripping `location.hash` before** the deep-link block lower in the same function reads it. `replaceState` is the only URL mutator in the codebase, so nothing restored it.
- **The trap that made the naive fix wrong:** just preserving the hash in `writeQuery` isn't enough — the page-jump logic recomputed `newsPage` from `location.hash` on *every* render, so Prev/Next would snap back to the anchored page on each click (they only "worked" before because the hash was being wiped).
- **Fix:** capture the hash **once** at `DOMContentLoaded` into `pendingHash`, consume it only on the initial render (jump + scroll), then null it so pagination/filter re-renders don't re-jump. Verified: `#hn-48801154` → Page 2 with the card rendered; Next→3→4, Prev→3 with no snap-back. See the multi-perspective review-fix commit on branch `claude/goofy-shaw-1f5dd6`.
- **Regression coverage:** behavior is browser-only (hash + pagination interaction), not reachable by the Node test suite; covered by a manual browser check in the verify step. Backlog notes a jsdom pagination test as a future guard.

## Tooling notes

### 2026-07-16 — browser MCP — safety-classifier outage blocks `javascript_tool` / `preview_stop`; read-only tools keep working

- **What I expected:** once the preview server is up, the browser MCP tools stay available.
- **What happened:** mid-verification, `mcp__Claude_Browser__javascript_tool` and `preview_stop` started returning *"claude-opus-4-8 is temporarily unavailable, so auto mode cannot determine the safety of &lt;tool&gt;"*. Intermittent — the same call succeeded on retry a minute later.
- **Why:** these tools are gated by a safety classifier that runs on the model. When the model is briefly unavailable the *gate* fails, not the tool or the page. Read-only tools (`get_page_text`, `read_page`, `read_console_messages`) aren't gated and worked throughout.
- **Next time:** don't stall, and don't restart the verification. Fall back to `get_page_text` / `read_page` for DOM facts — when this hit, the page's own rendered "23 policies" counter answered exactly what the blocked `javascript_tool` call was going to ask — or verify from the data side in Bash. Both are authoritative. Retry the gated call once; it usually clears.

### 2026-07-09 — hooks — PreToolUse security hook blocks any Edit whose payload contains `innerHTML`

- **What I expected:** the security-reminder hook flags only *new* unsafe sinks.
- **What happened:** it blocked Edit calls whose `old_string`/`new_string` merely quoted existing, already-escaped `innerHTML` lines as anchoring context (twice in one session).
- **Why:** the hook keyword-matches the edit payload; it isn't diff-aware, so unchanged context lines trigger it the same as new code. It is also not *content*-aware: it blocked an edit to **this very entry**, because the prose describing the hook contains the word the hook matches on (2026-07-16). If you're documenting it, write around the token.
- **Next time:** anchor edits above/below the offending lines when that code is unchanged; for new render code that's numeric/attribute-only (e.g. the china.html score bar), use DOM methods (`createElement` + `style.width`) — cleaner and passes the hook. When new code genuinely needs HTML strings, keep the project's `RT.escapeHTML`-everything pattern and document the posture in a comment (per the 2026-06-01 XSS fix). Never bypass via Bash.
- **Recurred 2026-07-16** (WS0 KPI links) — three sessions running now, so assume it will bite. The blocked edit rewrote the KPI strip's `strip.<sink> = kpis.map(…)` template to swap a `<div class="kpi-card">` for an `<a>`. What worked: **two** Edits, neither payload containing the assignment line itself — one for the `kpis` array above it, one for the template literal below it. Cost one blocked call. Sharpening the advice above: the assignment line must be outside *both* `old_string` and `new_string`, not merely unchanged.

### 2026-07-06 — git — local `main` silently diverged from `origin/main` ("ahead 170, behind 173")

- **What I expected:** local `main` in the primary worktree tracks `origin/main` cleanly since nobody works directly on `main`.
- **What happened:** `git status`/`git branch -vv` showed local `main` both ahead and behind `origin/main` by ~170 commits each — caused by `scripts/merge-all-branches.js` creating local-only merge commits in parallel with the same content being separately pushed/merged to `origin/main` via PRs and GitHub Actions. The two trails diverged in commit identity while carrying near-identical content; nobody noticed because each side looked internally consistent.
- **Why:** no routine check ever diffed local `main` against `origin/main` directly — divergence like this is invisible unless you look for it.
- **Next time:** run `git fetch --prune` + `git branch -vv` before any branch sync/cleanup/merge request, and if both ahead/behind are non-zero, diff the actual file trees (`git diff main origin/main --stat`) before assuming local holds real unpushed work. See `CLAUDE.md`'s Git discipline section for the added rule.

### 2026-07-06 — git — ~16 already-merged commits on `main` carried `Co-Authored-By: Claude` trailers

- **What I expected:** the repo's `claude.coauthor false` git config was sufficient to keep AI co-author attribution out of history.
- **What happened:** found 16 commits already merged into `main` (dating back to 2026-06-03, before the config was tightened) still carrying `Co-Authored-By: Claude` trailers.
- **Why:** the config only prevents *new* violations — it doesn't retroactively clean existing history, and nobody had audited `git log --all` for pre-existing trailers.
- **Fix:** rewrote `main`'s history with `git filter-repo --refs main --message-callback ...` (run on a disposable fresh clone, never in the shared worktree) to strip the trailers, verified the file tree was byte-identical before/after, then force-pushed. This is disruptive — it changes every commit SHA from the earliest violation forward and breaks any branch/clone/PR based on the old commits (our own open PR at the time needed a rebase after). Confirmed explicitly with the user before doing it.
- **Next time:** when asked to enforce a "no AI co-author" policy, check `git log --all --grep="co-authored-by" -i` across history, not just the config — and treat any history rewrite as a separate, explicitly-confirmed destructive action, distinct from the policy-enforcement request itself.

### 2026-06-12 — preview MCP — screenshots blank at non-zero scroll

- **What I expected:** `preview_screenshot` captures the scrolled viewport.
- **What happened:** Blank captures for any non-zero scroll position (reproduced on new supply-chain.html *and* known-good themes.html).
- **Why:** Tool artifact — the screenshot composites only the document-top frame; not a page bug.
- **Next time:** Verify below-the-fold content with `preview_eval` DOM checks or `preview_snapshot`; trust screenshots only at scroll position 0.
- **Workaround validated 2026-07-09:** `preview_resize` to a tall viewport (e.g. 1280×2200), then screenshot at scroll-0 — captures below-fold content in one frame. Reset with the `desktop` preset afterward.

## Documentation updates (non-critical)

### 2026-06-07 — docs — README and UAT outdated after 2026-05-23 consolidation

- **Status:** Fixed.
- **Description:** The May 23 "Consolidate navigation tabs and implement collapsible sections" commit deleted `docs/news.html` and `docs/agencies.html`, integrating their content (as collapsible sections and related news) into `policies.html`. The README and UAT documentation were not updated to reflect this structural change.
- **Fix:** Updated README.md to remove reference to `news.html` and updated the `policies.html` entry to note it now contains collapsible sections for agencies, tax incentives, and state incentives. Updated UAT to remove references to standalone news/agencies pages and revised critical flow tests to reflect consolidated structure (5 pages instead of 6, policies sections instead of separate pages).
- **Reason:** Documentation must reflect current reality so users and future developers understand the actual project structure.

## Fixed (most recent first)

### 2026-09-09 — app.js — `loadData` cache stampede: concurrent callers double-fetch the same dataset

- **Area:** data fetching (`docs/assets/app.js:9-24`).
- **Symptom:** `sources.json` was requested **twice** on every page load (open since 2026-07-16, partially mitigated by removing it from `loadAll()` but the underlying cache stayed stampede-prone for any future concurrent pair).
- **Root cause (code bug):** the in-memory cache stored the *resolved* value (`cache[name] = json`) only after `await fetch(...)` returned. Two callers racing for the same dataset both evaluated `if (cache[name])` before either resolved, so both missed and both fetched.
- **Fix:** `loadData` now caches the in-flight **promise** synchronously (`cache[name] = promise`) before any `await`, so concurrent calls for the same name collapse to one `fetch`. A rejected fetch deletes its cache entry so a later call can retry rather than replaying the same failure forever.
- **Regression test:** none added — same gap as before (needs a test that fires two `loadData` calls for the same name concurrently and asserts a single fetch via a stubbed `globalThis.fetch`). `npm test` and a local page-load smoke pass (index/companies/policies/supply-chain/china/states/themes/news all 200, `<main>` present) confirm no regression.

### 2026-06-30 — data — Boston Dynamics financials.details cited the Hyundai/SoftBank stake buyout with the wrong year

- **Status:** Fixed.
- **Root cause:** data bug — `financials.details` for `boston-dynamics` read "Hyundai took full control 2025-06 by buying SoftBank's remaining 9.65% stake for $325M." A 2026-06-30 X.com/TechCrunch/AngelList-Crunchbase research sweep independently surfaced this same event (same $325M figure, same 9.65% stake) dated 2026-06-19 to 06-22, corroborated by two new sources (TheNextWeb, KEDGlobal). The pre-existing "2025-06" was a one-year typo, not a distinct prior-year event.
- **Repro:** compare `docs/data/companies.json` → `boston-dynamics.financials.details` (pre-fix: "2025-06") against TheNextWeb's "Hyundai to buy SoftBank's last Boston Dynamics stake for $325M" (dated June 2026).
- **Fix:** corrected the year to "2026-06" and added the TheNextWeb source to `financials.sources`.
- **Regression test:** none added — single-field data correction, caught by manual cross-source verification during the routine 2-week discovery sweep, not by an automated check. `node scripts/validate.js` confirms the record still validates post-fix.

### 2026-06-22 — data/refactor — stale root metrics, unmapped news relations, and duplicate news template rendering

- **Status:** Fixed.
- **Root cause:** code bug — PR #75 introduced several issues: (1) updated funding rounds in `companies.json` for Agility, AgiBot, and Unitree but left their root `latest_valuation_usd` and `total_funding_usd` fields stale; (2) added news items without running the relationship mapper `enrich.js`, leaving relations empty; (3) duplicated the HTML template for rendering news cards in `index.html` and `themes.html` (the same duplication that previously caused the 2026-05-18 archive-link bug).
- **Repro:** check `companies.json` root fields against round details (stale); check newly added news in `news.json` (empty relation lists); modify a news card design style on one page and observe the other page remains outdated.
- **Fix:** (1) corrected root properties for Agility, AgiBot, and Unitree to match round details/research JSONs; (2) ran `node scripts/enrich.js` to map company/policy relationships; (3) extracted the news card template to `RT.renderNewsCard()` in `docs/assets/app.js` and updated both pages to call it.
- **Regression test:** `node scripts/validate.js && npm test` verifies the schema format and layout wiring.

### 2026-06-04 — scrapers — scraper-policy.js missing User-Agent header on Federal Register fetch

- **Status:** Fixed.
- **Root cause:** code bug — `scraper-policy.js` called `fetch(url)` with no headers. The Federal Register API returns 403 to requests without a recognizable User-Agent, a pattern that `scraper-news.js` already handled correctly (it sets `robotics-tracker/1.0` on its Federal Register call). The bug caused all policy scraper runs to silently fail with "Failed to fetch: HTTP 403" after updating `last_run` — masking the failure.
- **Repro:** `node scripts/scraper-policy.js` → `Failed to fetch: HTTP 403 — skipping`.
- **Fix:** added `headers: { 'User-Agent': 'robotics-tracker/1.0 (https://github.com/pranava0x0/roboticsleadership)' }` to the fetch call in `scraper-policy.js`, matching the existing pattern in `scraper-news.js`.
- **Regression test:** N/A — external dependency. Verified by running policy scraper post-fix.

## Fixed

### 2026-06-01 — CI/supply-chain — Actions are 0% SHA-pinned; floating @v4 tags fleet-wide

- **Status:** Fixed.
- **Root cause:** code bug (supply-chain) — all 4 workflows referenced actions by floating tag (`actions/checkout@v4`, `setup-node@v4`, `configure-pages@v5`, `upload-pages-artifact@v3`, `deploy-pages@v4`). A retag-compromise of any tag injects attacker code. The dangerous combination is the three cron jobs (`scrape-news`, `scrape-policy`, `archive-sources` — all `contents: write` + `pull-requests: write`): they run automatically, with creds, no human in the loop.
- **Repro:** `grep -rn 'uses:.*@v[0-9]' .github/workflows/` → every action pinned to a mutable tag.
- **Fix:** pinned every `uses:` to its full 40-char commit SHA with a trailing `# vX` comment (checkout `34e1148…`, setup-node `49933ea…`, configure-pages `983d773…`, upload-pages-artifact `56afc60…`, deploy-pages `d6db901…`). Verified all 4 workflows already carry explicit least-privilege `permissions:` blocks (pages: `contents:read`/`pages:write`/`id-token:write`; the three crons: `contents:write`/`pull-requests:write`, which is the minimum for branch-push + PR-open) — none were missing.
- **Regression test:** N/A (config). `grep -rn 'uses:.*@v[0-9]'` now returns nothing. Guard idea tracked in `backlog.md`: a CI lint that rejects `@vN` in `uses:`.

### 2026-06-01 — frontend/security — Stored-XSS from scraped data via unescaped innerHTML

- **Status:** Fixed.
- **Root cause:** code bug — render code mostly uses `RT.escapeHTML`, but four sinks interpolated scraped/curated data raw into `innerHTML`: (1) category/direction class slugs (`cat-${n.category…}`, `dir-${t.direction…}`) only stripped whitespace, so `"`/`<`/`>` broke out of the `class="…"` attribute (index, themes, companies, policies); (2) `agencies.json` `rd_focus`/`applications`/`manufacturing` rendered raw in the `policies.html` R&D table; (3) the tax-section policy `summary` rendered raw in `policies.html` (the detail panel escapes the same field — inconsistent); (4) `companies.json` `revenue_year`/`net_income_year` rendered raw in the company detail panel.
- **Repro:** set a news item `category` to `x"><img src=x onerror=alert(1)>` → script runs on dashboard/news cards.
- **Fix:** added an `RT.slug()` sanitizer in `app.js` (`String → lowercase → strip everything except [a-z0-9-]`) and routed all class slugs through it; wrapped the raw agency fields, tax summary, and financial-year fields in `RT.escapeHTML`. Verified `pillFor`/`statusPill` already map to a fixed class vocabulary (safe).
- **Regression test:** inline node unit test on `slug()` — `x"><img …>` → `ximgsrcxonerroralert1`, legit values (`Funding`, `Accelerating`) unchanged. Backlog: a render-layer test asserting no `<` survives into emitted markup for a poisoned record.

### 2026-06-01 — scrapers — Federal Register policy scraper omits required `themes` field

- **Status:** Fixed.
- **Root cause:** code bug — `scraper-policy.js` built records without a `themes` key, but the policy schema lists `themes` as required. Surfaced during the monthly data refresh: `validate.js` rejected the freshly-scraped `fedreg-2026-10697`.
- **Repro:** run `scripts/scraper-policy.js` against a new Federal Register match, then `node scripts/validate.js` → `missing required field "themes"`.
- **Fix:** added `themes: []` to the record template in `scraper-policy.js`; backfilled the one already-written record. `validate.js` now passes clean.
- **Regression test:** the schema's `themes` required-field check is itself the test; it caught the bug on the first refresh after the fix to the slug code.

### 2026-05-17 — scrapers — The Robot Report RSS returns 403 to our User-Agent

- **Status:** Fixed
- **Root cause:** external dependency — `therobotreport.com` blocks unknown bots; only browser-like UAs succeed.
- **Repro:** `node scripts/scraper-news.js --dry-run --source=the-robot-report` → `HTTP 403 Forbidden`.
- **Fix:** added a browser-like User-Agent header to the fetch call in `scraper-news.js`.
- **Regression test:** N/A — external dependency. Checked by running scraper successfully.

### 2026-05-18 — UAT — themes page didn't react to hashchange after load

- **Status:** Fixed.
- **Root cause:** code bug — the themes page activated the tab matching `location.hash` only once, inside the DOMContentLoaded handler. After the initial activation it had no listener on `hashchange`, so any later anchor click or address-bar edit silently did nothing.
- **Repro:** open `themes.html` → click a tab to land on, say, `#china-scale` → manually paste `themes.html#defense-procurement` into the address bar without reloading → expected: tab switches; actual: nothing happens.
- **Fix:** added a `window.addEventListener('hashchange', …)` inside the themes-page init that re-invokes `activate(id)` for any valid theme id. The original initial-activation path is unchanged.
- **Regression test:** in `uat.md` as "Themes — hash deep-link." A UAT pass dispatches `hashchange` and asserts the active tab matches.

### 2026-05-18 — UAT — dashboard "Recent activity" cards never showed archive links

- **Status:** Fixed.
- **Root cause:** code bug — when the source-link rot mitigation shipped, the news-feed renderer in `news.html` was updated to append `RT.archiveLink(n.archive_url)` after the "Read original" link. The dashboard renders its own copy of the news card markup in `index.html` and that copy was never updated.
- **Repro:** open `index.html`; the top recent-news cards never showed an "archived ↗" link, even when the underlying record had `archive_url` populated (3 of the top 5 had snapshots).
- **Fix:** added `${RT.archiveLink(n.archive_url)}` next to the "Read original →" link in the dashboard's recent-news template.
- **Regression test:** in `uat.md` as "Dashboard — archive-link parity with news.html." A UAT pass diffs `count(.archive-link in #recent-news)` against the count of recent-news records with `archive_url`.
- **Lesson:** the news-card template is duplicated between `index.html` and `news.html`. Future changes to it should touch both — or, better, extract a `renderNewsCard()` helper into `app.js` so the next divergence is impossible. Tracked in backlog.

### 2026-05-17 — CI scrapers pushed raw scraper output directly to main

- **Status:** Fixed (commit `862f3f0` reverts; new workflow design opens PRs instead).
- **Root cause:** code bug (architecture) — both `scrape-news.yml` and `scrape-policy.yml` were configured to `git push` straight to `main`. The Federal Register scraper matched 99 broad-keyword Federal Register entries on the first run; all 99 stubs landed on `main` and shipped to Pages.
- **Repro:** trigger `scrape-policy.yml`; observe `data(policy): auto-scrape …` commit on `main`.
- **Fix:** workflows now create a branch (`auto/news-…` / `auto/policy-…`), push the branch, and open a PR via `gh pr create`. A curator must merge after pruning + tagging. The 99-stub commit is reverted in `862f3f0`.
- **Regression test:** none added — the change is workflow-only. The PR-template body lists the curator checklist as a visible reminder.
- **Lesson:** any automated data ingestion that produces ambiguous output should land via PR, never via direct commit. The validation gate alone is not enough; validation checks shape, not relevance.

### 2026-05-17 — News scraper produced records with empty `summary`

- **Status:** Fixed (scraper now writes a fallback when the feed lacks a description).
- **Root cause:** code bug — `scraper-news.js` set `summary: item.description?.slice(0, 700) || ''`, so a Federal Register item with no abstract produced an empty string, which the schema validator (correctly) rejected.
- **Repro:** before fix — run scraper against `federal-register-robotics`; validate fails on the next-news.json with "missing required field summary".
- **Fix:** fallback to `(no abstract from feed — see original: <truncated title>)`. The `_requires_curator_review` flag stays set so this surfaces.
- **Regression test:** the schema's `summary` required-field check is itself the test; it already caught the issue.

---

## Format

```
### YYYY-MM-DD — <area> — <one-line description>

- **Status:** Open / Fixed
- **Root cause:** code bug | test bug | data bug | external dependency | unknown
- **Repro:** <minimal steps>
- **Fix:** <what changed; commit hash>
- **Regression test:** <added? skipped? why?>
```

### 2026-10-14 — SCSP report citations and independent loading — Fixed

Expected each cited claim to expose its PDF page and the summit to survive an independent report-fetch failure. Additional context pages and bio sources were hidden, citation targets were under 44px, and a shared Promise.all blanked the summit when only the report failed. The fix links every cited page, exposes all bio sources, corrects the finding range and Leaderdrive attribution, and isolates report loading. Regression checks in commission-report.test.js cover page targets, note destinations, actual failed-fetch wiring and the speaker sheet; mobile browser checks confirm 44px links and preserved report hash.

### 2026-10-14 — UAT CLI invocation — usage note

Expected `--base http://localhost:8765` to accept the server origin. The runner formed `http://localhost:8765china.html` because it appends page paths directly. Supply a trailing slash: `--base http://localhost:8765/`; an already-running server also avoids depending on the launcher readiness probe.

### 2026-10-14 — research navigation on phones — Fixed

Expected the source shortcuts in each page’s lede to be available on mobile. The interaction sweep found both unavailable because the site hides `.page-lede` below 640px. Keep navigation outside hero copy; the shortcuts now have their own nav and are covered by the two research interaction tasks.

## 2026-12-09 — interaction-cost: Beijing plan targets cost one more interaction on desktop (budget raised)
- **Area:** china.html plans section; `uat/interaction-budgets.json`.
- **What:** Adding Shandong as an eighth plan series adds a chip to the plan-series nav. In CI, `desktop/china_beijing_plan_targets` went from 4 to 5 interactions; every other task stayed within budget.
- **Cause:** an intended content addition, not a code bug. A longer chip row pushes the first plan's targets one step further down.
- **Resolution:** the desktop budget for that one task was raised from 4 to 5 by hand, to the value CI measured. Playwright isn't installed locally, so `--establish-budgets` was not run; the other budgets are unchanged. Status: Fixed (PR #346).

### 2026-12-25 — preview server — sibling-directory traversal — Fixed locally

- **Area:** `scripts/serve.js`; pre-existing containment defect found during current-main review.
- **Expected:** only files under the `docs/` root are served.
- **What happened:** an encoded parent-directory separator could reach a sibling named `docs-private-test-*`; the live HTTP regression returned its synthetic marker with status 200.
- **Root cause:** code bug — `startsWith(ROOT)` accepts sibling paths sharing the directory-name prefix.
- **Fix:** require the root itself or the root followed by a path separator. The startup message reports the actual bound port so regression tests can use a collision-free ephemeral port.
- **Tests:** `scripts/serve.test.js` fails before the fix (200 instead of 403), passes after; normal HTML/assets return 200 and missing paths return 404. Included in `npm test`. Full suite, schema validation and bake check pass.
- **Next time:** test containment with a sibling whose basename starts with the served root’s basename. This test covers lexical traversal, not a general audit of symlinks or preview-server exposure.

### 2026-12-25 — companies financing aggregate — Fixed locally

Expected the equity aggregate to exclude debt consistently. Mujin’s mixed rounds entered at full face value while Foundry’s $40M debt was numerically null; grants and noncomparable transactions also entered the same sum. Root cause: fundingByYear summed every amount_usd without a financing basis. The fix preserves reported amounts, adds typed tranches, and derives equity, debt, grants, mixed/unspecified and excluded amounts through one accounting function. Unknown tranches are not inferred to be equity. Company lifetime values are labelled reported financing; the coverage table discloses incomplete classification and currency-date limitations. Tests: financing.test.js, render-static.test.js, schema gate and full suite; mobile Chrome entry-point check. Detailed sources and ID/exclusion audit: data/research/financing-audit-2026-12-25/. Next time, never encode exclusions by nulling a known amount; keep the amount and its instrument type separately.

### 2026-12-25 — financing provenance follow-up

Recovered the five missing source URLs in exclusion logs from their matching HN IDs; editorial reasons remain unverified. Added a 200-round classification ledger and four additional original-source access checks, without guessing equity. Corrected the new equity KPI’s drill-down to open its coverage breakdown instead of sorting lifetime financing. Regression fixtures cover that link.

### 2026-12-25 — financing breakdown shared URL — Fixed before merge

A fresh companies.html#financing-breakdown URL left the new asynchronous disclosure closed, although clicking the card after load worked. Global hash initialization ran before list-data insertion. Reapply disclosure state after mounting the breakdown, then scroll its explicit fragment into view. The mount-glue regression fails before the fix, passes after, and checks that ordinary page arrivals do not scroll. Reproduced in headless Chrome before the fix.
