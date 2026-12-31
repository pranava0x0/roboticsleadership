#!/usr/bin/env node
// Writes the navigation blocks in docs/*.html from docs/data/nav.json.
//
//   node scripts/sync-nav.js           check only: exit 1 and list the pages out of step
//   node scripts/sync-nav.js --write   rewrite the marked blocks
//
// Five blocks, each between <!--nav:NAME:start--> and <!--nav:NAME:end-->:
//   primary   the header's link list: the front page, then one link per group
//   home      the front page's section links: one per group (index.html only)
//   section   the sibling bar under the header, for groups with more than one page
//   footer    the site-map link
//   map       map.html's body: every page, its sections, every data file
//
// The blocks are committed HTML, not rendered in the browser, so they work with
// JavaScript off and a crawler reads them. A page with a missing marker is an
// error, never a silent skip.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const DOCS = resolve(ROOT, 'docs');

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export function loadNav() {
  return JSON.parse(readFileSync(resolve(DOCS, 'data/nav.json'), 'utf8'));
}

export function listPages() {
  return readdirSync(DOCS).filter((f) => f.endsWith('.html')).sort();
}

export function groupOf(nav, page) {
  return nav.groups.find((g) => g.pages.some((p) => p.href === page)) || null;
}

// A section href is "#id" or "?tab=name"; the map needs it joined to its page.
export const sectionURL = (page, href) => page + href;

export function primaryHTML(nav, page) {
  const own = groupOf(nav, page);
  const link = (href, label, current) =>
    `          <li><a href="${esc(href)}"${current ? ` aria-current="${current}"` : ''}>${esc(label)}</a></li>`;
  // The header says "Home" (short) so one more group fits on a phone; the map uses the full label.
  const rows = [link(nav.home.href, nav.home.short || nav.home.label, page === nav.home.href ? 'page' : '')];
  for (const g of nav.groups) {
    const first = g.pages[0].href;
    // "page" when this link is the page itself, "true" when the page is a
    // sibling inside the group: the sibling bar carries "page" for that one.
    rows.push(link(first, g.label, own === g ? (first === page ? 'page' : 'true') : ''));
  }
  return `\n        <ul class="nav-list">\n${rows.join('\n')}\n        </ul>\n        `;
}

export function sectionBarHTML(nav, page) {
  const g = groupOf(nav, page);
  if (!g || g.pages.length < 2) return '';
  const rows = g.pages.map((p) =>
    `      <li><a href="${esc(p.href)}"${p.href === page ? ' aria-current="page"' : ''}>${esc(p.label)}</a></li>`);
  return `\n  <nav class="section-bar" aria-label="${esc(g.label)} pages">\n    <ul>\n${rows.join('\n')}\n    </ul>\n  </nav>\n  `;
}

// The front page's section links: the same groups, in the same order, as the header.
export function homeHTML(nav) {
  const rows = nav.groups.map((g) => `        <li><a href="${esc(g.pages[0].href)}">${esc(g.label)}</a></li>`);
  return `\n      <ul>\n${rows.join('\n')}\n      </ul>\n    `;
}

export function footerHTML(nav) {
  return `<p class="footer-map"><a href="${esc(nav.map.href)}">${esc(nav.map.label)}</a></p>`;
}

export function mapHTML(nav) {
  const labelOf = new Map([[nav.home.href, nav.home.label]]);
  nav.groups.forEach((g) => g.pages.forEach((p) => labelOf.set(p.href, p.label)));
  labelOf.set(nav.map.href, nav.map.label);

  const pageItem = (p) => {
    const sections = (p.sections || []).map((s) =>
      `<li><a href="${esc(sectionURL(p.href, s.href))}">${esc(s.label)}</a></li>`).join('');
    return `      <li><a class="map-page" href="${esc(p.href)}">${esc(p.label)}</a><span class="map-blurb">${esc(p.blurb)}</span>`
      + (sections ? `\n        <ul class="map-sections">${sections}</ul>\n      ` : '') + '</li>';
  };
  const out = [`    <ul class="map-pages">\n${pageItem(nav.home)}\n    </ul>`];
  for (const g of nav.groups) {
    out.push(`    <h2 class="section-title rule" id="map-${esc(g.id)}">${esc(g.label)}</h2>\n    <ul class="map-pages">\n${g.pages.map(pageItem).join('\n')}\n    </ul>`);
  }
  const dataItem = (d) => {
    const base = d.page.split(/[?#]/)[0];
    return `      <li><a href="data/${esc(d.file)}">${esc(d.file)}</a><span class="map-blurb">${esc(d.label)}. Shown on <a href="${esc(d.page)}">${esc(labelOf.get(base) || base)}</a>.</span></li>`;
  };
  out.push(`    <details class="collapsible-section" id="map-data">\n    <summary><h2 class="section-title">Data files</h2></summary>\n    <p class="map-note">The pages draw from these JSON files. Each one opens as plain data.</p>\n    <ul class="map-data">\n${nav.data.map(dataItem).join('\n')}\n    </ul>`);
  // No data/ prefix and no link on these: they are built at deploy and are not
  // in the repository, so a local link would 404.
  out.push(`    <h3 class="map-sub">Built from the files above at each deploy</h3>\n    <ul class="map-data">\n${nav.derived.map((d) =>
    `      <li><span class="map-file">${esc(d.file)}</span><span class="map-blurb">${esc(d.label)}.</span></li>`).join('\n')}\n    </ul>\n    </details>`);
  return `\n${out.join('\n\n')}\n    `;
}

function fill(html, name, inner, page) {
  const start = `<!--nav:${name}:start-->`;
  const end = `<!--nav:${name}:end-->`;
  const a = html.indexOf(start);
  const b = html.indexOf(end);
  if (a === -1 || b === -1 || b < a) throw new Error(`${page}: missing ${start} … ${end}`);
  return html.slice(0, a + start.length) + inner + html.slice(b);
}

export function apply(html, page, nav) {
  let out = fill(html, 'primary', primaryHTML(nav, page), page);
  out = fill(out, 'section', sectionBarHTML(nav, page), page);
  out = fill(out, 'footer', footerHTML(nav), page);
  if (page === nav.home.href) out = fill(out, 'home', homeHTML(nav), page);
  if (page === nav.map.href) out = fill(out, 'map', mapHTML(nav), page);
  return out;
}

// Returns the pages whose committed HTML differs from what nav.json produces.
export function syncAll({ write = false } = {}) {
  const nav = loadNav();
  const stale = [];
  for (const page of listPages()) {
    const file = resolve(DOCS, page);
    const html = readFileSync(file, 'utf8');
    const next = apply(html, page, nav);
    if (next !== html) {
      stale.push(page);
      if (write) writeFileSync(file, next);
    }
  }
  return stale;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const write = process.argv.includes('--write');
  const stale = syncAll({ write });
  if (!stale.length) console.log('nav: every page matches docs/data/nav.json');
  else if (write) console.log(`nav: rewrote ${stale.join(', ')}`);
  else {
    console.error(`nav: out of step with docs/data/nav.json: ${stale.join(', ')}\n  run: npm run nav`);
    process.exit(1);
  }
}
