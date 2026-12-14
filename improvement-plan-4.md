# Improvement Plan v4 — answer first (2026-12-13)

> Owner brief, 2026-12-13: "completely rethink the design based on where we are in the cycle. Easier to consume, simpler to see, more minimalistic, but keeping all the data somewhere in the file map / site hierarchy." Direction A below was chosen the same day. This file is the handoff: a new session can pick up at the first unchecked step.
>
> Supersedes the nav phases of [improvement-plan-3.md](improvement-plan-3.md). The thesis in [improvement-plan.md](improvement-plan.md) § The thesis still decides what earns a place.

## Where the site was (measured 2026-12-13)

The collecting phase is over: 10 pages, 15 tracked data files, 1,306 stories. Length was already fixed (every page is 5 to 6 phone screens at 375px, 3.4 to 4.9 at 1280px). Density was not:

| Finding | Evidence |
|---|---|
| Flat nav in no order | 10 links; a phone showed 3 plus "More" |
| Chrome before content | `policies.html`: two tab rows, a KPI strip, a list and a filter bar above the first record; 25 headings, 48 collapsibles. `scsp-summit.html`: 28 and 40 |
| No shared page shape | each page mixes its own sub-tabs, chip rows, KPI cards, pills and boxed cards |
| Front page | nine sections: three news blocks, two charts, KPIs, themes, companies, a how-to-read note |
| Themes | five, each with its own pair of web fonts |

## Direction A: three levels

1. **Front page**: one screen. The install multiple, the standing on the tracked measures, four headlines, the section links.
2. **Five section pages**, one shape each: a sentence, three to five figures as plain rows, then its record pages with a line apiece.
3. **Record pages**: today's pages at today's URLs, restyled as tables and lists.

`map.html`, linked from every footer, lists every page, section and data file.

Rejected: B (strip chrome only; pages stay as busy) and C (one long brief plus a file browser; breaks deep links and re-baselines every interaction budget).

## Steps (one PR each)

- [x] **1. Nav and site map (2026-12-13).** `docs/data/nav.json` is the one source. Header: Home, News, Standing, Policy, Industry, Technology. Sibling bar under the header for Policy (All policy, Section 232, SCSP summit) and Industry (Companies, Supply chain, Energy). `map.html` in every footer. `scripts/sync-nav.js` writes the blocks, `scripts/nav.test.js` guards them. Nothing moved or deleted.
- [x] **2. Front page to one screen. Standing first (owner call, 2026-12-13; built 2026-12-13).** `index.html` is masthead, the install multiple, the standing on the tracked measures, four headlines with "All N stories", and the five section links written from nav.json.
  - **Measured at 375x812, after render settled (two equal `scrollHeight` reads), in all five themes:** no scroll, content ends at 733px. The page was 5,272px. Fraunces and Spectral wrapped the title to a second line at 23px (835px total), so the phone title is 21px.
  - **Weight:** 12 requests and 101.4 KB gzip became 9 and 57.3. The page makes one data fetch, `front-summary.json` (2.9 KB raw).
  - **Standing.** "28 tracked measures: 14 favor China, 4 favor the US, 10 contested. Editorial calls, not scores." from `RT.chinaTally`, over one square per measure. `render-static.test.js` fails if the counts drift or the hedge goes.
  - **Moved.** Themes, the how-to-read note and the dot chart with the multiple over time are on `china.html` (`#themes`, `#how-to-read`, closed `#sec-install-multiple`). Three company KPI cards and the ranked six are on `companies.html` (`#kpi-strip`, closed `#sec-top-companies`). `index.html#themes` forwards to `china.html#themes`.
  - **Cut, not moved (owner should know):** the by-section edge board with its per-section links, and the two policy KPI cards (Congress in progress, Executive in effect). policies.html has its own KPI strip; a per-section standing view belongs on the Standing landing page in step 4.
  - **Checks:** `npm test`, `npm run design` (0 FAIL), `npm run design:copy` (no slop) and `python3 scripts/interaction-cost.py` pass.
- [x] **3. Visual strip (2026-12-14).** Stylesheet only (option A, owner call): every class name and all markup stay, so no renderer, bake slot or interaction-task selector changed.
  - **Entries** (`.card`, `.feed-card`, `.e-cand`, `.stakeholder-group`, `.rd-bench/-area/-bom`, `.chart`, `.table-wrap`): no box, fill, radius or shadow; each sits under a hairline, columns set apart by space.
  - **Figures** (`.kpi-strip`): a number over its label, ruled above. The phone carousel is gone, so all of them are on screen, two to a row (three for `.cols-3`).
  - **Labels** (`.pill`, `.e-region`): small capitals in the muted ink, a middle dot between neighbours. The category, status and direction tints are gone; a country label takes the country colour.
  - **Jump chips and sub-tabs** are text links; the current one is underlined in the accent.
  - Kept: form controls, buttons, the More menu, the detail sheet and the back-to-top button (things you press or that float over the page), and chart encodings (`--cat-*` still colours the segment and shipment bars).
  - **Checks:** `npm test` (new guard in `design-tokens.test.js` fails on a boxed entry, a tinted label or a carousel), `npm run design` 0 FAIL / 0 WARN with `.designcheck.json` unchanged, `npm run design:copy`, and all 73 interaction tasks within budget on 3 devices.
- [ ] **4. Section pages.** Standing, Technology, Industry and Policy each get a landing page; the header link moves from the group's first record page to it (change `pages[0]` in nav.json or add a `landing` field).
- [ ] **5. Busiest record pages.** `policies.html` and `scsp-summit.html`: first record on the first screen.

## Owner decisions still open

- ~~News-first front page (owner call 2026-07-28).~~ Decided 2026-12-13: standing first, news as four headlines. See step 2.
- **Five Asimov themes (owner call 2026-10-14).** Minimal argues for one light and one dark theme on system fonts. Leave the five alone through step 4, then decide with the stripped design in front of the owner.

## What step 1 cost, measured

Interaction budgets (`uat/interaction-budgets.json`, sum over the 68 tasks that existed before):

| Device | Before | After | Why |
|---|---|---|---|
| Phone 375 | 508 | 522 | Supply chain, Energy, Section 232 and the summit are one tap deeper (two when Industry is under More); US vs China and R&D tasks got cheaper |
| Tablet 768 | 424 | 425 | same trade, nearly even |
| Desktop 1280 | 387 | 417 | the old header fitted all ten links inline, so every sibling page now costs a tap, and the 45px bar costs some a swipe |

Step 4 is where this is paid back: a section page puts each record page's key figures one tap from the header.

Two new tasks: `map_from_footer` (18 on a phone, because the footer is at the bottom of the front page; step 2 shortens it) and `map_to_supply_shares`.

## What step 2 cost, measured

Budgets are the measured cost plus 15% headroom (at least 1). Sum over the 63 tasks that exist before and after:

| Device | Before | After | Why |
|---|---|---|---|
| Phone 375 | 489 | 473 | the install figure and "All stories" are on the first screen (5 and 4 down to 1); the site map link is 7, was 18 |
| Tablet 768 | 402 | 389 | same |
| Desktop 1280 | 396 | 398 | 390 like for like; the other 8 is headroom restored on `company_last_row_showall` (44) and `rd_model_china_gr3` (11), which step 1 had set to their raw costs of 38 and 9 |

What moved off the front page costs more to reach, measured alone (taps, swipes and keystrokes; phone / tablet / desktop):

| Fact | Before, on the front page | After | Where |
|---|---|---|---|
| Last theme | 7 / 6 / 5 | 9 / 7 / 7 | `china.html#themes` |
| How to read | 9 / 6 / 6 | 10 / 7 / 7 | `china.html#how-to-read` |
| A theme's figures | 9 / 7 / 6 | 10 / 7 / 8 | `china.html` |
| Ranked companies | 8 / 6 / 5 | 10 / 9 / 10 | `companies.html`, a closed section under the directory |

The "before" column is the old budget less its headroom. One real cost on untouched tasks: the KPI strip on companies.html and the install section on china.html each push the page down, so `company_last_row_showall` is one swipe dearer on a phone and a tablet, and `company_figure_detail` and `china_last_metric` one dearer on desktop.

Seven tasks left the file and ten joined it; the reasons are under `_changed_2026-12-13` in `uat/interaction-tasks.json`.
