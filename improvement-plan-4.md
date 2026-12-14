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
- [ ] **2. Front page to one screen.** Lead with the install multiple and the standing bar, then four headlines, then the section links. Themes, the KPI strip, ranked companies and the how-to-read note move to their section pages (Standing takes themes and how-to-read; Industry takes KPIs and ranked companies). Bake slots and `RT.frontPageStories` change together; every removed `front_*` interaction task needs a new home or a deletion with a reason.
- [ ] **3. Visual strip.** Remove card boxes, pills and KPI tiles sitewide; type, hairlines, one accent, the two country colours. `design-tokens.test.js` and `.designcheck.json` will need updating.
- [ ] **4. Section pages.** Standing, Technology, Industry and Policy each get a landing page; the header link moves from the group's first record page to it (change `pages[0]` in nav.json or add a `landing` field).
- [ ] **5. Busiest record pages.** `policies.html` and `scsp-summit.html`: first record on the first screen.

## Owner decisions still open

- **News-first front page (owner call 2026-07-28).** Step 2 as drawn puts the standing first and news as four headlines. Alternative: the lead story stays on top and the standing drops to second. Ask before building step 2.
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
