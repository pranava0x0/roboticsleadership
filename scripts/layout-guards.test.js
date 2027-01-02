#!/usr/bin/env node
/**
 * layout-guards.test.js — regression guards for the 2026-09-25 scroll-depth and
 * mobile-overflow fixes. Text-level checks on the page source; the rendered numbers
 * (screens per page) come from scripts/uat-scroll-probe.js in a browser.
 *
 * Usage: node scripts/layout-guards.test.js
 */

import { readFileSync, readdirSync } from 'node:fs';
import { loadRT } from './render-static.js';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const read = (f) => readFileSync(resolve(ROOT, 'docs', f), 'utf8');

let passed = 0;
let failed = 0;
function test(name, fn) {
  try {
    fn();
    passed++;
    console.log(`  ✓ ${name}`);
  } catch (err) {
    failed++;
    console.error(`  ✗ ${name}\n    ${err.message}`);
  }
}
function assert(cond, msg) {
  if (!cond) throw new Error(msg);
}

const supply = read('supply-chain.html');
const companies = read('companies.html');
const supplyData = JSON.parse(read('data/supply_chain.json'));

console.log('layout guards');

test('supply-chain category tables sit inside .table-wrap (a bare table overflowed 375px, 2026-09-25)', () => {
  const block = supply.slice(supply.indexOf('function categoryBlock'));
  const i = block.indexOf('<table class="data-table">');
  assert(i > 0, 'category table template not found');
  assert(/<div class="table-wrap">\s*$/.test(block.slice(0, i)), 'category table is not wrapped in .table-wrap');
});

test('china trade-controls table ships closed, has a jump link, and stacks on phones with a label on every non-first cell (2026-12-08)', () => {
  const china = read('china.html');
  const m = china.match(/<details class="collapsible-section" id="sec-trade-controls">([\s\S]*?)<\/details>/);
  assert(m, 'sec-trade-controls section not found, or it ships open');
  assert(/id="controls-jump" href="#sec-trade-controls"/.test(china), 'jump link to the table is missing');
  assert(/class="data-table s232-stack controls-table"/.test(m[1]), 'table lost .s232-stack, so it scrolls sideways at 375px');
  const rows = m[1].match(/<tr role="row"><td/g) || [];
  assert(rows.length >= 5, `expected at least 5 measure rows, got ${rows.length}`);
  const unlabelled = (m[1].match(/<td(?![^>]*data-label)[^>]*>/g) || []).length;
  assert(unlabelled === rows.length, `${unlabelled - rows.length} cells besides the first in a row have no data-label`);
});

test('the trade-controls closing sentence counts the same measures as the table (2027-01-01)', () => {
  const sec = read('china.html').match(/id="sec-trade-controls">([\s\S]*?)<\/details>/)[1];
  const words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];
  const rows = sec.match(/<tr role="row"><td[\s\S]*?<\/tr>/g);
  const us = rows.filter((r) => /data-label="Issued by">U\.S\./.test(r));
  const cn = rows.filter((r) => /data-label="Issued by">China/.test(r));
  assert(us.length + cn.length === rows.length, 'a measure is issued by neither the U.S. nor China');
  const open = us.filter((r) => /data-label="Status">(Proposed|Suspended|Passed Congress)/.test(r));
  const m = sec.match(/(\w+) of the (\w+) U\.S\. measures are proposals, paused or not yet confirmed as law; ([^.]*)\./);
  assert(m, 'closing sentence not found');
  assert(words.indexOf(m[1].toLowerCase()) === open.length, 'count of U.S. measures not yet in force');
  assert(words.indexOf(m[2].toLowerCase()) === us.length, 'count of U.S. measures');
  const cnSaid = (m[3].match(/\bone\b/g) || []).length;
  assert(cnSaid === cn.length, 'the sentence does not account for every Chinese measure');
});

test('china Unitree case table ships closed, without an id, and opens only from 761px (2026-12-16)', () => {
  const china = read('china.html');
  const m = china.match(/<details class="collapsible-section unitree-case">([\s\S]*?)<\/details>/);
  assert(m, 'the Unitree case is not a closed details.unitree-case (it ran 1,138px on a phone)');
  assert(/id="unitree-table"/.test(m[1]), 'the Unitree table moved out of its details');
  assert(/min-width: 761px[^\n]*unitree-case[^\n]*\.open\s*=\s*true/.test(china),
    'the page script no longer opens the case table on wide screens');
});

test('supply-chain long sections are collapsed by default', () => {
  assert(!/id="sec-us-sites"[^>]*\bopen\b/.test(supply), 'sec-us-sites ships open');
  assert(!/id="stage-\$\{RT\.slug\(stage\.id\)\}"[^>]*\bopen\b/.test(supply), 'stage sections ship open');
});

test('companies directory is capped and offers Show more / Show all', () => {
  assert(/const PAGE = 25;/.test(companies), 'PAGE cap missing');
  assert(/rows\.slice\(0, shown\)/.test(companies), 'rows are not sliced by the cap');
  assert(/id="more-btn"/.test(companies) && /id="all-btn"/.test(companies), 'more/all buttons missing');
});

test('companies filter listeners reset the cap (they must not pass the Event as keepShown)', () => {
  assert(/addEventListener\(ev, \(\) => render\(\)\)/.test(companies), 'filter listener passes its event to render()');
});

test('policies executive table is capped, offers Show more / Show all, and filter listeners reset the cap', () => {
  const policies = read('policies.html');
  assert(/const EXEC_PAGE = window\.matchMedia\('\(max-width: 760px\)'\)\.matches \? 8 : 15;/.test(policies), 'EXEC_PAGE cap missing (8 on phones, 15 from 761px)');
  assert(/executiveRows\.slice\(0, execShown\)/.test(policies), 'executive rows are not sliced by the cap');
  assert(/id="exec-more-btn"/.test(policies) && /id="exec-all-btn"/.test(policies), 'more/all buttons missing');
  assert(/addEventListener\(ev, \(\) => render\(\)\)/.test(policies), 'filter listener passes its event to render()');
});

test('policies scope lines clamp to two lines on phones and the detail sheet still prints the full scope', () => {
  const css = read('assets/styles.css');
  assert(/#congress-table td \.secondary-line,\s*#executive-table td \.secondary-line \{[^}]*-webkit-line-clamp: 2/.test(css), 'policies scope-line clamp missing');
  assert(/<dt>Scope<\/dt><dd>\$\{RT\.escapeHTML\(p\.robotics_scope\)\}/.test(read('policies.html')), 'detail sheet no longer prints the full scope the clamp hides');
});

test('energy application areas are collapsible <details>, only the first ships open (desktop only), and the filter restores their state', () => {
  const energy = read('energy.html');
  assert(/<details class="collapsible-section e-section" id="\$\{id\}" \$\{firstSection && openFirst \? 'open' : ''\}>/.test(energy), 'sections are not details with a first-only open flag');
  assert(/const openFirst = window\.matchMedia\('\(min-width: 761px\)'\)\.matches/.test(energy), 'first area is not closed on phones');
  assert(/prevOpen/.test(energy), 'filter does not remember and restore section state');
  assert(/target\.tagName === 'DETAILS'\) target\.open = true/.test(energy), 'jump chips do not open their target');
  assert(/autoOpened/.test(energy) && /!d\.dataset\.autoOpened/.test(read('assets/app.js')), 'filter-opened sections are persisted as if the reader chose them');
});

test('front page makes one data fetch, front-summary.json, and no other (2026-12-13; it was three files)', () => {
  const index = read('index.html');
  assert(!/RT\.loadAll\(\)/.test(index), 'index.html loads everything via loadAll()');
  assert(/RT\.loadFrontSummary\(\)/.test(index), 'index.html does not use loadFrontSummary()');
  // A front-summary.json cached before 2026-12-13 has no production_trend and no
  // headlines: the page must neither throw nor paint "No stories" over the bake.
  assert(/\(summary\.production_trend \|\| \[\]\)\.length/.test(index), 'index.html reads production_trend.length unguarded: an old cached summary throws');
  assert(/if \(Array\.isArray\(summary\.headlines\)\)/.test(index), 'index.html paints headlines from a summary that may have none');
  // Four headlines, one install year and the edge calls are all in the summary.
  // Any other loader or data file here is the regression: news.json alone is ~300 KB gzip.
  const loaders = [...index.matchAll(/RT\.(load[A-Z]\w*)\(/g)].map((m) => m[1]);
  assert(loaders.every((l) => l === 'loadFrontSummary'), `index.html calls ${loaders.join(', ')}`);
  const files = [...index.matchAll(/data\/([a-z0-9_-]+)\.json/g)].map((m) => m[1]);
  assert(files.every((f) => f === 'front-summary'), `index.html names data files other than front-summary.json: ${files.join(', ')}`);
  // china.html's production chart and install charts need production_trend only (2026-12-13).
  const chinaPage = read('china.html');
  assert(!/loadData\('supply_chain'\)|href="data\/supply_chain\.json"/.test(chinaPage), 'china.html fetches all of supply_chain.json for one chart');
  assert(/RT\.loadInstallTrend\(\)/.test(chinaPage), 'china.html does not use loadInstallTrend()');
});

test('front page is five blocks in a fixed order, with no heading below the masthead (2026-12-13, 5,272 -> 733px at 375px)', () => {
  const index = read('index.html');
  const order = ['class="masthead"', 'id="install-gap"', 'id="standing"', 'id="headlines"', 'class="home-sections"'].map((m) => index.indexOf(m));
  assert(order.every((i) => i > 0), 'a front-page block is missing');
  assert(order.every((i, n) => n === 0 || i > order[n - 1]), 'front-page blocks are out of order: masthead, install gap, standing, headlines, section links');
  assert(!/<h2/.test(index), 'index.html grew a section heading; a new block belongs on a section page');
  assert(/<!--nav:home:start-->/.test(index), 'the section links are no longer generated from nav.json');
  // Old deep links to the themes that lived here are sent to their new page.
  assert(/location\.replace\('china\.html' \+ location\.hash\)/.test(index), 'index.html no longer forwards #themes links to china.html');
});

test('companies and policies paint without the news archive; tagged news loads only when a detail sheet opens (2026-11-15, B1; news-links 2026-12-11)', () => {
  // Both pages awaited news.json (~220 KB gzip) before painting any row, only
  // to show a detail sheet's related-news list. First load was 344 / 321 KB gzip.
  for (const page of ['companies', 'policies']) {
    const html = read(`${page}.html`);
    assert(!/RT\.loadAll\(\)/.test(html), `${page}.html loads everything via loadAll()`);
    assert(!/await RT\.loadData\(['"]news['"]\)/.test(html), `${page}.html awaits news.json before first paint`);
    assert(!/Promise\.all\(\[[^\]]*loadData\(['"]news['"]\)/.test(html), `${page}.html puts news.json in its first-paint Promise.all`);
    assert(!/href="data\/news\.json"/.test(html), `${page}.html preloads data/news.json`);
    // 2026-12-11: the sheet reads data/news-links.json (~23 KB gzip), not the archive (~300 KB).
    assert(!/RT\.loadData\(['"]news['"]\)/.test(html), `${page}.html fetches the whole news archive for its detail sheet`);
    const lazy = html.indexOf('/* on demand */ RT.loadNewsLinks().then');
    assert(lazy > html.indexOf('RT.openDetail('), `${page}.html no longer fetches tagged news after opening the detail sheet`);
    assert(/id="detail-news"/.test(html), `${page}.html detail sheet lost its news slot`);
  }
});

test('companies.html paints from companies-list.json and fetches full records only for a detail sheet (2026-12-12)', () => {
  const html = read('companies.html');
  assert(/href="data\/companies-list\.json"/.test(html), 'companies.html does not preload data/companies-list.json');
  assert(!/href="data\/companies\.json"[^>]*crossorigin/.test(html), 'companies.html preloads the full companies.json');
  assert(/await RT\.loadCompaniesList\(\)/.test(html), 'companies.html does not paint from RT.loadCompaniesList()');
  for (const m of html.matchAll(/RT\.loadData\(['"]companies['"]\)/g)) {
    assert(/\/\* on demand \*\/\s*$/.test(html.slice(0, m.index)), 'companies.html fetches companies.json without the on-demand marker');
  }
});

test('news page first-paints from the trimmed payload and only fetches the full archive on demand (2026-10-02, was 259/260 KB gzip)', () => {
  const news = read('news.html');
  assert(!/href="data\/news\.json"/.test(news), 'news.html still preloads the full archive instead of data/news-recent.json');
  assert(/href="data\/news-recent\.json"/.test(news), 'news.html does not preload data/news-recent.json');
  assert(/RT\.loadNewsRecent\(\)/.test(news), 'news.html does not call RT.loadNewsRecent() for first paint');
  // 2026-11-20: pill names and the company filter come from a names-only payload (news-names.json since 2026-12-13), not the full files (~95 KB gzip).
  assert(!/loadData\('(companies|policies)'\)|href="data\/(companies|policies)\.json"/.test(news), 'news.html fetches all of companies.json or policies.json');
  assert(/RT\.loadNewsNames\(\)/.test(news), 'news.html does not use loadNewsNames()');
  assert(/href="data\/news-names\.json"/.test(news), 'news.html does not preload data/news-names.json');
  assert(/function ensureFullNews/.test(news), 'news.html has no lazy full-archive loader');
  assert(/await ensureFullNews\(\)/.test(news), 'renderNewsFeed never awaits the lazy full-archive loader');

  // A <select>'s .value assignment silently no-ops when no <option> has that
  // value yet. Since the company/category <select>s are now built from the
  // recent-60 window first, restoring ?company=<id> for the ~80% of tracked
  // companies absent from that window would otherwise revert to "All
  // companies" with no error, no warning, and no visible difference from a
  // typo'd id — caught in review of this same change, not by the test suite.
  assert(/some\(\(o\) => o\.value === q\[k\]\)/.test(news), 'query-string filter restore no longer guards against a missing <option> for the recent-60-only select');
});

test('production_trend: one row per year, ascending, projections only after actuals, latest actual matches the industrial shipments row', () => {
  const t = supplyData.production_trend;
  const years = t.map((r) => Number(r.year));
  assert(years.every((y, i) => i === 0 || y === years[i - 1] + 1), `years not consecutive ascending: ${years.join(',')}`);
  const firstProjected = t.findIndex((r) => r.projected);
  assert(firstProjected === -1 || t.slice(firstProjected).every((r) => r.projected), 'an actual row follows a projected row');
  const lastActual = [...t].reverse().find((r) => !r.projected);
  const ship = supplyData.shipments.find((s) => s.id === 'industrial');
  assert(String(lastActual.year) === String(ship.year), `latest actual year ${lastActual.year} != shipments.industrial.year ${ship.year}`);
  const sum = lastActual.us_units + lastActual.china_units + lastActual.row_units;
  assert(Math.abs(sum - ship.units) <= 1, `latest actual row sums to ${sum}, shipments.industrial.units is ${ship.units}`);
});

test('policy is one page with Federal, States and Potential sub-tabs; removed pages stay removed (2026-11-02)', () => {
  // states.html, themes.html and the drafted executive order were folded in.
  // A nav link or href to any of them would now 404.
  const html = read('policies.html');
  for (const id of ['panel-federal', 'panel-states', 'panel-potential']) {
    assert(html.includes(`id="${id}"`), `policies.html lost #${id}`);
  }
  assert(/RT\.initSubTabs\('\[data-subtabs\]'/.test(html), 'policies.html no longer wires its sub-tabs');
  const ids = [...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]);
  const dup = ids.filter((id, i) => ids.indexOf(id) !== i);
  assert(!dup.length, `duplicate ids after merging the States page: ${dup.join(', ')}`);
  for (const f of readdirSync(resolve(ROOT, 'docs')).filter((n) => n.endsWith('.html'))) {
    const page = read(f);
    const bad = page.match(/href="(states|themes)\.html/);
    assert(!bad, `${f} still links to ${bad && bad[1]}.html`);
  }
});

test('china.html carries every theme, with figures and sources (moved from the front page 2026-12-13)', () => {
  const themes = JSON.parse(read('data/themes.json'));
  const out = loadRT().renderThemeCards(themes);
  // One closed disclosure row per theme (2026-11-11): the name shows; the whole
  // note, figures and sources sit inside, and none of it is lost.
  const n = (out.match(/<details class="theme-row"/g) || []).length;
  assert(n === themes.length, `rendered ${n} of ${themes.length} themes`);
  assert(!/<details class="theme-row"[^>]*\bopen\b/.test(out), 'a theme row ships open');
  const RT = loadRT();
  const norm = (s) => s.replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&#39;/g, "'").replace(/&quot;/g, '"').replace(/\s+/g, ' ').trim();
  for (const t of themes) {
    const row = RT.renderThemeCards([t]);
    const body = norm((row.match(/<div class="theme-body">\s*<p>([\s\S]*?)<\/p>/) || [])[1] || '');
    assert(body === norm(t.narrative), `${t.id}: the row no longer carries the whole note`);
    const metrics = (row.match(/<ul class="theme-metrics">[\s\S]*?<\/ul>/) || [''])[0];
    assert((metrics.match(/<li>/g) || []).length === (t.key_metrics || []).length, `${t.id}: figures dropped`);
  }
  assert(read('china.html').includes('id="themes"'), 'china.html lost the #themes anchor news.html links to');
  assert(read('news.html').includes('href="china.html#themes"'), 'news.html no longer links the themes where they live');
  assert(!read('index.html').includes('id="themes"'), 'themes are back on the front page');
});

test('energy: the scroll-spy moves the chip strip sideways, never the page', () => {
  // Under 540px the jump nav wraps and is not sticky. scrollIntoView on the
  // active chip scrolled the page back up to it whenever a section changed.
  const html = read('energy.html');
  assert(!html.includes('.scrollIntoView('), 'energy.html calls scrollIntoView again');
  assert(/navEl\.scrollWidth > navEl\.clientWidth/.test(html), 'energy scroll-spy lost its overflow check');
});

test('energy: collapsed sections still open for print', () => {
  const html = read('energy.html');
  assert(/beforeprint/.test(html) && /afterprint/.test(html), 'energy.html lost its print handler for collapsed sections');
});

test('section 232: the agencies table ships collapsed, with a jump chip that opens it', () => {
  // The 11-row agencies table was 1,812px on a phone, the page's longest block (8.4 screens total).
  const html = read('section-232-robotics.html');
  assert(/<details class="collapsible-section" id="agencies"(?![^>]*\bopen\b)/.test(html), 'agencies is not a closed details');
  assert(/<nav[^>]*id="s232-jump"[\s\S]*?href="#agencies"/.test(html), 'jump nav has no chip for #agencies');
  assert(/beforeprint/.test(html), 'section-232 page lost its print handler for collapsed sections');
});

test('news cards tighten on a phone without hiding the summary (2026-11-12, 9.5 -> 8.8 screens)', () => {
  const css = read('assets/styles.css');
  const block = (css.match(/\/\* Phone feed cards[\s\S]*?@media \(max-width: 540px\) \{([\s\S]*?)\n\}/) || [])[1] || '';
  assert(/\.feed-card \{ padding: 12px 0 10px; \}/.test(block), 'phone feed-card padding rule missing');
  assert(/\.row-end > \.faint \{ display: none; \}/.test(block), 'phone rule no longer drops the duplicate relative date');
  assert(!/\.summary[^}]*display:\s*none/.test(block), 'phone rule must not hide card summaries');
});

test('top companies are a ranked list of six rows, on companies.html since 2026-12-13 (2026-11-15, replaced the 2026-11-13 two-up cards)', () => {
  // Six stacked cards ran 1,027px on a phone; two-up cards cut that, and a
  // one-line-per-company ranked list cuts it further with every row still a 44px+ target.
  const RT = loadRT();
  const html = RT.renderTopCompanies([{ id: 'a', name: 'A', hq: { country: 'USA' }, latest_valuation_usd: 1e9 }]);
  assert(/<li><a href="companies\.html\?focus=a" data-id="a">/.test(html), 'row does not link to the company, or lost the id the page opens in place');
  assert(/class="rank-value tnum"/.test(html), 'row lost its valuation');
  const cos = read('companies.html');
  assert(/<ol id="top-companies" class="rank-list">/.test(cos), 'companies.html #top-companies is no longer an ordered rank list');
  // Review of PR 357: a ranked row reloaded the page it was already on. It opens the
  // sheet in place and leaves a modified click to the href.
  const handler = (cos.match(/getElementById\('top-companies'\)\.addEventListener\('click',[\s\S]*?\n    \}\);/) || [])[0] || '';
  assert(/e\.preventDefault\(\);\s*openDetail\(a\.dataset\.id\)/.test(handler), 'a ranked row no longer opens the detail sheet in place');
  assert(/e\.metaKey \|\| e\.ctrlKey/.test(handler), 'a ranked row swallows a modified click, which should open the href in a new tab');
  // aria-label on a div with no role is ignored.
  assert(/id="kpi-strip" role="group" aria-label="[^"]+"/.test(cos), 'the KPI strip has an aria-label but no role to carry it');
  assert(/<details class="collapsible-section" id="sec-top-companies">/.test(cos), 'the ranked list no longer ships closed below the directory');
  assert(/id="kpi-strip"/.test(cos) && /RT\.companyKPIs\(/.test(cos), 'companies.html lost the KPI cards moved from the front page');
  assert(/\.rank-list a \{[^}]*min-height: 52px/.test(read('assets/styles.css')), 'rank rows lost their touch-target height');
});

test('phone filter bars put the result count beside the last button (2026-11-14, news bar 229 -> 198px)', () => {
  const css = read('assets/styles.css');
  const phone = css.slice(css.indexOf('Clean responsive 2-column grid for filters'));
  const rule = phone.match(/\.filter-result-count \{[^}]*grid-column:\s*([^;]+);/g) || [];
  assert(rule.some((r) => /grid-column:\s*auto/.test(r)), 'phone .filter-result-count must use grid-column: auto, not span a full row');
  for (const page of ['news', 'companies', 'policies']) {
    const html = read(`${page}.html`);
    const form = html.slice(html.indexOf('id="filter-form"'), html.indexOf('</form>'));
    const last = form.lastIndexOf('<button'), count = form.indexOf('filter-result-count');
    assert(last > -1 && count > last, `${page}: result count must follow the last filter button`);
    // Search spans both columns; the count only fills a half-empty row when the
    // one-column controls (selects + buttons) are odd in number.
    const singles = (form.match(/<select\b/g) || []).length + (form.match(/<button\b/g) || []).length;
    assert(singles % 2 === 1, `${page}: ${singles} one-column filter controls; an even count puts the result count on its own row`);
  }
});

test('scsp-summit report directions and caveats ship collapsed (2026-11-15, ~1,450px of phone scroll)', () => {
  const html = read('scsp-summit.html');
  for (const [wrap, list] of [['report-headed', 'report-directions'], ['report-disagree', 'report-caveats']]) {
    const open = html.match(new RegExp(`<details class="collapsible-section" id="${wrap}"([^>]*)>`));
    assert(open, `${wrap} must be a details.collapsible-section`);
    assert(!/\bopen\b/.test(open[1]), `${wrap} must not be authored open`);
    const body = html.slice(open.index, html.indexOf('</details>', open.index));
    assert(body.includes(`id="${list}"`), `#${list} must sit inside #${wrap}`);
  }
});

test('an open detail sheet makes the back-to-top button inert too (Codex review, PR #301)', () => {
  const app = read('assets/app.js');
  const sel = (app.match(/const MODAL_INERT = '([^']+)'/) || [])[1] || '';
  assert(/body > \.to-top/.test(sel), 'MODAL_INERT does not cover the body-level .to-top button');
  assert((app.match(/querySelectorAll\(MODAL_INERT\)/g) || []).length === 2, 'open and close no longer share MODAL_INERT');
});

test('anchor targets clear the sticky header at every width (2026-11-15, C1: landings at top 0 under a 57px header)', () => {
  const css = read('assets/styles.css');
  assert(/\n\[id\] \{ scroll-margin-top: calc\(var\(--header-h\) \+ \d+px\); \}/.test(css), 'generic [id] scroll-margin-top rule derived from --header-h is missing');
  assert(/\.site-header-inner \{[^}]*height: var\(--header-h\)/.test(css), 'the header height no longer comes from --header-h, so the scroll margin can drift from it');
});

test('hash links to rendered or collapsed targets open and land (2026-11-15, C2)', () => {
  const app = read('assets/app.js');
  // Captured when app.js runs, before any page script can call writeQuery (which strips it).
  const capture = app.indexOf("const loadHash = typeof location !== 'undefined' && location.hash");
  assert(capture > 0 && capture < app.indexOf('function revealHashTarget'), 'app.js no longer captures the load hash once, up front');
  assert(/loadHashPending = false;\s*openAround\(el\)/.test(app), 'revealHashTarget no longer consumes the hash before opening and scrolling');
  assert(/document\.addEventListener\('click', onHashLinkClick\)/.test(app), 'same-page hash clicks no longer open a closed <details> around the target');
  assert(/\n    revealHashTarget,\n/.test(app), 'RT.revealHashTarget is not exported');
  for (const page of ['china', 'supply-chain', 'news']) {
    assert(/RT\.revealHashTarget\(\)/.test(read(`${page}.html`)), `${page}.html no longer reveals its hash target after painting`);
  }
  // china's plans and themes paint asynchronously; revealing before they land would scroll to nodes the re-paint replaces.
  assert(/Promise\.all\(\[plansPainted, themesPainted\]\)\.then\(\(\) => RT\.revealHashTarget\(\)\)/.test(read('china.html')), 'china.html reveals before its plans and themes paint');
});

test('policies reveals a hash target after each late paint, and open disclosures keep a 44px target on touch (review, PR #326)', () => {
  const pol = read('policies.html');
  // International and Reports paint after a fetch; the state themes paint after the page's own data loads.
  assert(/RT\.applyCollapsibleState\(\); RT\.revealHashTarget\(el\);/.test(pol), 'the lazy tabs no longer reveal a #target after painting');
  assert(/RT\.applyCollapsibleState\(\);\s*\/\/[^\n]*\n\s*RT\.revealHashTarget\(document\.getElementById\('sp-body'\)\);/.test(pol), 'the state themes no longer reveal a #target after painting');
  const app = read('assets/app.js');
  assert(/if \(within && !within\.contains\(el\)\) return false;\s*loadHashPending = false;/.test(app), 'a container paint may consume a hash aimed elsewhere on the page');
  assert(/el\.closest\('\[role="tabpanel"\]\[hidden\]'\)/.test(app), 'a target in an unselected sub-tab panel no longer opens its tab');
  // The 28px open summary is a desktop-table saving only; unscoped, it shrinks the tap target a phone uses to close the list.
  const css = read('assets/styles.css');
  const shrink = css.indexOf('.agency-programs[open] > summary { min-height: 28px; }');
  assert(shrink > 0, 'the open-summary rule moved; update this guard');
  assert(/@media \(hover: hover\) and \(pointer: fine\) \{\s*$/.test(css.slice(0, shrink)), 'the 28px open summary applies to touch screens');
  assert(/\.agency-programs > summary \{[^}]*min-height: 44px/.test(css), 'disclosure summaries lost their 44px touch target');
});

test('a malformed #fragment cannot stop app.js (2026-11-16 review: index.html#50% left window.RT undefined on every page)', () => {
  const app = read('assets/app.js');
  assert(/function safeDecode\(s\) \{\s*try \{ return decodeURIComponent\(s\); \} catch \(e\) \{ return s; \}/.test(app), 'safeDecode is missing or no longer catches');
  assert((app.match(/decodeURIComponent\(/g) || []).length === 1, 'app.js decodes a fragment outside safeDecode');
  assert(!/decodeURIComponent\(location\.hash/.test(read('news.html')), 'news.html decodes the fragment without a guard');
  assert(/:is\(h2, h3, section, details\)\[id\]/.test(read('assets/styles.css')), 'h3 targets no longer clear the sticky jump nav (section-232 #open)');
});

test('supply-chain restores collapsible state after painting its stage sections, then reveals the hash (2026-11-15, C4)', () => {
  const at = (s) => supply.indexOf(s);
  assert(at('renderCategories(sc);') > 0, 'renderCategories call not found');
  assert(at('RT.applyCollapsibleState();') > at('renderCategories(sc);'), 'applyCollapsibleState must run after the stage sections are painted');
  assert(at('RT.revealHashTarget();') > at('RT.applyCollapsibleState();'), 'revealHashTarget must run after applyCollapsibleState, or a restore can close what it opened');
});

test('news Reset and cleared filters drop their keys from the URL (2026-11-15, C3)', () => {
  // RT.writeQuery removes a key only when it is passed as ''; leaving a key out keeps its old value.
  const news = read('news.html');
  assert(!/delete newQ\./.test(news), 'news.html omits cleared keys from writeQuery again, which leaves them in the URL');
  assert(/RT\.writeQuery\(\{ search, category, company, sort: [^}]*\}\)/.test(news), 'news.html no longer passes every filter key to writeQuery');
});

test('KPI labels wrap instead of clipping at 375px (2026-11-15, C7)', () => {
  const rule = (read('assets/styles.css').match(/\.kpi-label \{[^}]*\}/) || [''])[0];
  assert(rule && !/nowrap|text-overflow/.test(rule), '.kpi-label clips its text again');
});

test('pages that are not baked tell no-JS readers where the data is (2026-11-15, C5)', () => {
  const data = { companies: ['companies'], policies: ['policies', 'state_policy', 'agencies', 'intl_policy', 'reports'], 'supply-chain': ['supply_chain'], energy: [], 'scsp-summit': ['scsp-ai-robotics-2026', 'scsp-robotics-commission-2026'] };
  for (const [page, files] of Object.entries(data)) {
    const html = read(`${page}.html`);
    const main = html.slice(html.indexOf('<main'), html.indexOf('</main>'));
    const note = (main.match(/<noscript>([\s\S]*?)<\/noscript>/) || [])[1];
    assert(note, `${page}.html has no <noscript> note inside <main>`);
    for (const f of files) assert(note.includes(`href="data/${f}.json"`), `${page}.html noscript note does not link data/${f}.json`);
    for (const baked of ['index.html', 'news.html', 'china.html', 'rd.html']) assert(note.includes(`href="${baked}"`), `${page}.html noscript note does not link ${baked}`);
  }
});

test('supply-chain sends every data href through RT.safeURL before escaping it (2026-11-15 objectivity audit)', () => {
  // escapeHTML stops attribute breakout but lets a javascript: or data: URL through.
  const hrefs = supply.match(/href="\$\{[^"]*\}"/g) || [];
  assert(hrefs.length >= 6, `expected the six data-driven hrefs, found ${hrefs.length}`);
  for (const h of hrefs) assert(/^href="\$\{RT\.escapeHTML\(RT\.safeURL\(/.test(h), `unsafe data href in supply-chain.html: ${h}`);
});

test('phone news summaries clamp to three lines and open on tap (2026-11-16, summaries were 48% of the feed)', () => {
  const css = read('assets/styles.css');
  const news = read('news.html');
  const phone = css.slice(css.indexOf('@media (max-width: 540px)', css.indexOf('Phone feed cards')));
  const block = phone.slice(0, phone.indexOf('\n}\n'));
  assert(/\.feed\[data-density="card"\] \.feed-card \.summary:not\(\.is-open\)/.test(block), 'clamp rule missing from the phone feed-card block');
  assert(/-webkit-line-clamp:\s*3/.test(block), 'clamp is no longer three lines');
  assert(/classList\.toggle\('is-open'\)/.test(news), 'news.html no longer toggles .is-open on tap');
  // Codex review (PR #302): a clamped summary must be reachable by keyboard and expose its state.
  assert(/setAttribute\('role', 'button'\)/.test(news) && /aria-expanded/.test(news), 'clamped summaries are not exposed as a control');
  assert(/addEventListener\('keydown'[\s\S]{0,200}'Enter'[\s\S]{0,40}' '/.test(news), 'Enter/Space no longer open a summary');
  assert(/pendingHash[\s\S]{0,200}\.summary'\)\?\.classList\.add\('is-open'\)/.test(news), 'a deep-linked story no longer opens its summary');
});

test('supply-chain shipment definitions ship closed behind one summary (2026-11-19)', () => {
  const sc = read('supply-chain.html');
  assert(/<details class="shipments-notes">\s*<summary>[^<]+<\/summary>\s*<div id="shipments-defs"/.test(sc), 'shipment definitions are not inside a closed details.shipments-notes');
  assert(!/<details class="shipments-notes" open/.test(sc), 'shipment definitions ship open');
});

test('front-page headlines are 44px rows clamped to two lines, ending in the archive link (2026-12-13)', () => {
  const css = read('assets/styles.css');
  const row = (css.match(/\.headline-list a \{[^}]*\}/) || [''])[0];
  assert(/min-height: 44px/.test(row), 'headline rows lost their touch-target height');
  assert(/\.headline-title \{[^}]*-webkit-line-clamp: 2/.test(css), 'headlines are no longer clamped to two lines');
  assert(/headline-all/.test(read('assets/app.js')), 'renderHeadlines lost its all-stories row');
  // The sentence links are 15px text: touch screens get a 44px hit area.
  assert(/\.standing-more::after, \.gap-body a::after \{[^}]*height: 44px/.test(css), 'the standing and source links lost their touch hit area');
});

test('header nav links are 44px tap targets on phones and touch screens (2026-12-15, were 31 to 36px)', () => {
  const css = read('assets/styles.css');
  const phone = (css.match(/\/\* Mobile nav adjustment \*\/[\s\S]*?\.primary-more \{ position: static; \}/) || [''])[0];
  assert(/\.primary-more > summary \{ padding: 13px 7px;/.test(phone), 'phone nav padding is no longer 13px top and bottom');
  assert(/\.nav-list > li > a \{ display: inline-block; \}/.test(phone), 'phone nav links went back to inline, so padding no longer adds height');
  // The rule must not reach the More menu, whose links are full-width block rows.
  assert(!/nav\.primary-nav a \{ display: inline-block/.test(css), 'inline-block reaches the More menu links');
  const coarse = [...css.matchAll(/@media \(pointer: coarse\) \{[\s\S]*?\n\}/g)].map((m) => m[0]).find((b) => b.includes('primary-nav')) || '';
  assert(/\.nav-list > li > a \{ display: inline-block; \}/.test(coarse) && /padding-top: 12px; padding-bottom: 12px;/.test(coarse), 'touch screens above 540px lost the 44px nav target');
});

test('energy card source links get a 44px hit area on touch screens without adding height (2026-12-21, were 19px)', () => {
  const coarse = (read('energy.html').match(/@media \(pointer: coarse\) \{[\s\S]*?\n    \}/) || [''])[0];
  assert(/\.e-card-foot a, \.e-cand-foot a \{ position: relative; \}/.test(coarse), 'card foot links no longer anchor their hit area');
  assert(/\.e-card-foot a::after, \.e-cand-foot a::after \{[^}]*height: 44px/.test(coarse), 'card foot links lost their 44px hit area');
});

test('supply-chain share rows stay compact on phones and no page asks a phone reader to hover (2026-12-20, 6.3 -> 6.1 phone screens)', () => {
  const phone = (supply.match(/@media \(max-width: 640px\) \{[\s\S]*?\n    \}/) || [''])[0];
  assert(/\.share-bar \{ height: 10px; \}/.test(phone), 'phone share bar lost its 10px height');
  assert(/\.share-row \{[^}]*margin-bottom: 8px;/.test(phone), 'phone share rows lost their 8px spacing');
  const pages = readdirSync(resolve(ROOT, 'docs')).filter((f) => f.endsWith('.html'));
  const hovers = pages.filter((f) => /\bhover (a|on|over|for|to|the)\b/i.test(read(f).replace(/<(style|script)[\s\S]*?<\/\1>/g, '')));
  assert(!hovers.length, `copy tells readers to hover, which a phone cannot: ${hovers.join(', ')}`);
});

test('rd method note ships closed with its bake slot inside (2026-12-25, 5.8 -> 5.1 phone screens)', () => {
  const rd = read('rd.html');
  const note = (rd.match(/<details class="collapsible-section rd-method" id="rd-method-note">[\s\S]*?<\/details>/) || [''])[0];
  assert(note, 'rd method note is no longer a collapsible <details>');
  assert(/<summary>[\s\S]*How to read this page[\s\S]*<\/summary>/.test(note), 'rd method note lost its heading in the summary');
  assert(note.includes('<!--static:rd-method:start-->'), 'rd-method bake slot moved out of the note');
});

test('a figure cell keeps its number on one line but lets its label wrap (2026-12-26, companies 5.7 -> 4.5 desktop screens)', () => {
  const css = read('assets/styles.css');
  assert(/\.data-table td\.num \{[^}]*white-space: nowrap/.test(css), 'figure cells no longer keep the number on one line');
  assert(/\.data-table td\.num \.secondary-line \{ white-space: normal; \}/.test(css), 'a long round label can widen the funding column again');
});

console.log(`\n${passed} passed, ${failed} failed`);
if (failed) process.exit(1);
