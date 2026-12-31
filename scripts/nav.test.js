#!/usr/bin/env node
// docs/data/nav.json is the one place the site's structure is written down.
// These checks keep the pages, the map and the data folder in step with it.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadNav, listPages, apply, primaryHTML, sectionBarHTML, mapHTML, groupOf } from './sync-nav.js';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const DOCS = resolve(ROOT, 'docs');
const read = (f) => readFileSync(resolve(DOCS, f), 'utf8');

let failed = 0;
function test(name, fn) {
  try { fn(); console.log(`ok   ${name}`); }
  catch (e) { failed++; console.error(`FAIL ${name}\n     ${e.message}`); }
}
const assert = (cond, msg) => { if (!cond) throw new Error(msg); };

const nav = loadNav();
const pages = listPages();
const grouped = nav.groups.flatMap((g) => g.pages);
const all = [nav.home, ...grouped];

test('every page on disk is in nav.json exactly once, and nothing in nav.json is missing', () => {
  const listed = [nav.home.href, nav.map.href, ...grouped.map((p) => p.href)];
  const dupes = listed.filter((h, i) => listed.indexOf(h) !== i);
  assert(!dupes.length, `listed twice: ${dupes.join(', ')}`);
  const unlisted = pages.filter((p) => !listed.includes(p));
  assert(!unlisted.length, `on disk but not in nav.json: ${unlisted.join(', ')}`);
  const gone = listed.filter((h) => !pages.includes(h));
  assert(!gone.length, `in nav.json but not on disk: ${gone.join(', ')}`);
});

test('every page carries the nav blocks nav.json produces (run `npm run nav` to fix)', () => {
  const stale = pages.filter((p) => apply(read(p), p, nav) !== read(p));
  assert(!stale.length, `out of step: ${stale.join(', ')}`);
});

test('the primary nav has one link per group plus the front page, and no page link twice', () => {
  for (const p of pages) {
    const hrefs = [...primaryHTML(nav, p).matchAll(/href="([^"]+)"/g)].map((m) => m[1]);
    assert(hrefs.length === nav.groups.length + 1, `${p}: ${hrefs.length} primary links`);
    assert(new Set(hrefs).size === hrefs.length, `${p}: a primary link repeats`);
  }
});

test('a reader can always see where they are: one current link in the header, and in the bar when there is one', () => {
  for (const p of all.map((x) => x.href)) {
    const primary = primaryHTML(nav, p);
    assert((primary.match(/aria-current=/g) || []).length === 1, `${p}: primary nav marks ${primary.match(/aria-current=/g)?.length || 0} links current`);
    const g = groupOf(nav, p);
    const bar = sectionBarHTML(nav, p);
    if (g && g.pages.length > 1) {
      assert((bar.match(/aria-current="page"/g) || []).length === 1, `${p}: sibling bar does not mark exactly one page`);
      assert(g.pages.every((s) => bar.includes(`href="${s.href}"`)), `${p}: sibling bar is missing a page of ${g.label}`);
      // The header link says "true" (an ancestor) unless it is the page itself.
      const want = g.pages[0].href === p ? 'page' : 'true';
      assert(primary.includes(`aria-current="${want}"`), `${p}: header link should be aria-current="${want}"`);
    } else {
      assert(bar === '', `${p}: a one-page group prints a sibling bar`);
    }
  }
  // The map is in no group, so nothing in its header is current.
  assert(!primaryHTML(nav, nav.map.href).includes('aria-current'), 'map.html marks a header link current');
});

test('every section on the map points at something in its page', () => {
  for (const p of all) {
    const html = read(p.href);
    assert(p.blurb && !/[.]{2}|\s$/.test(p.blurb), `${p.href}: missing or untidy blurb`);
    for (const s of p.sections || []) {
      const tab = s.href.match(/^\?tab=([a-z0-9-]+)$/);
      const hash = s.href.match(/^#([a-z0-9-]+)$/i);
      assert(tab || hash, `${p.href}: section href "${s.href}" is neither #id nor ?tab=name`);
      if (tab) assert(html.includes(`data-subtab="${tab[1]}"`), `${p.href}: no sub-tab "${tab[1]}"`);
      if (hash) assert(html.includes(`id="${hash[1]}"`), `${p.href}: no element with id="${hash[1]}"`);
    }
  }
});

test('the map keeps its data-file list in one closed section (2026-12-31, map 5.6 -> 3.3 phone screens)', () => {
  const map = read('map.html');
  const m = map.match(/<details class="collapsible-section" id="map-data">([\s\S]*?)<\/details>/);
  assert(m, 'map-data is missing or ships open');
  for (const d of [...nav.data, ...nav.derived]) assert(m[1].includes(d.file), `${d.file} is outside the closed section`);
});

test('the map lists every data file: tracked ones linked, deploy-built ones named', () => {
  const dataDir = resolve(DOCS, 'data');
  const onDisk = readdirSync(dataDir).filter((f) => f.endsWith('.json'));
  const tracked = nav.data.map((d) => d.file);
  const derived = nav.derived.map((d) => d.file);
  const missing = tracked.filter((f) => !existsSync(resolve(dataDir, f)));
  assert(!missing.length, `nav.json lists data files that do not exist: ${missing.join(', ')}`);
  const unlisted = onDisk.filter((f) => !tracked.includes(f) && !derived.includes(f));
  assert(!unlisted.length, `data files missing from nav.json: ${unlisted.join(', ')}`);
  const both = tracked.filter((f) => derived.includes(f));
  assert(!both.length, `listed as both tracked and derived: ${both.join(', ')}`);
  // Derived files are gitignored; the map must name them without a link that would 404 locally.
  const ignore = readFileSync(resolve(ROOT, '.gitignore'), 'utf8').split('\n').map((l) => l.trim());
  for (const f of derived) assert(ignore.includes(`docs/data/${f}`), `${f} is called deploy-built but is not gitignored`);
  for (const f of tracked) assert(!ignore.includes(`docs/data/${f}`), `${f} is listed as tracked but is gitignored`);
  const map = mapHTML(nav);
  for (const f of tracked) assert(map.includes(`href="data/${f}"`), `map does not link ${f}`);
  for (const f of derived) assert(map.includes(`>${f}<`) && !map.includes(`data/${f}`), `map should name ${f} without linking it`);
  for (const d of nav.data) {
    const base = d.page.split(/[?#]/)[0];
    assert(pages.includes(base), `${d.file}: shown on a page that does not exist (${d.page})`);
  }
});

test('every page links the map from its footer, and the sheet makes the sibling bar inert', () => {
  for (const p of pages) assert(/<footer[\s\S]*class="footer-map"[\s\S]*href="map\.html"[\s\S]*<\/footer>/.test(read(p)), `${p}: footer has no site-map link`);
  const app = read('assets/app.js');
  const sel = (app.match(/const MODAL_INERT = '([^']+)'/) || [])[1] || '';
  assert(/body > \.section-bar/.test(sel), 'MODAL_INERT does not cover the body-level sibling bar');
  // The priority+ nav must keep the group link inline on a sibling page, where it is aria-current="true".
  assert(/querySelector\('\[aria-current\]'\)/.test(app), 'initResponsiveNav pins only aria-current="page"; a sibling page would lose its group link to More');
});

test('sitemap.xml and llms.txt list the map', () => {
  assert(read('sitemap.xml').includes('/map.html</loc>'), 'sitemap.xml');
  assert(read('llms.txt').includes('/map.html)'), 'llms.txt');
});

if (failed) { console.error(`\n${failed} nav check(s) failed`); process.exit(1); }
console.log('\nnav checks passed');
