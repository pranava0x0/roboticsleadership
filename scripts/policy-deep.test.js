#!/usr/bin/env node
/**
 * policy-deep.test.js — checks for docs/data/intl_policy.json and
 * docs/data/reports.json (policies.html, International and Reports tabs).
 *
 *   1. Every quotation is present in the source text saved under
 *      data/research/policy-deep-2026-11-28/raw/. PDF extraction breaks words
 *      across lines, so both sides are compared with whitespace and hyphens removed.
 *   2. The renderers run in the bake's bare sandbox and print every record,
 *      one closed block per country or report after the first.
 *   3. policies.html fetches both files only when their tab opens.
 *   4. State and city records (policies.json) are filed under a theme in
 *      state_policy.json, their quotations are in raw-states/, and
 *      RT.renderStatePolicy prints each one once, one closed block per theme after the first.
 *
 * No dependencies. node scripts/policy-deep.test.js
 */
import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadRT } from './render-static.js';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const json = (f) => JSON.parse(readFileSync(resolve(ROOT, 'docs/data', f), 'utf8'));
const intl = json('intl_policy.json');
const reports = json('reports.json');
const rawDir = resolve(ROOT, 'data/research/policy-deep-2026-11-28/raw');
const squash = (s) => s.replace(/[\s\-­‐‑]+/g, '');
const corpus = squash(readdirSync(rawDir).map((f) => readFileSync(resolve(rawDir, f), 'utf8')).join('\n'));

let passed = 0;
let failed = 0;
function test(name, fn) {
  try { fn(); passed++; } catch (err) { failed++; console.error(`✗ ${name}\n  ${err.message}`); }
}

test('every quotation is in the saved source text', () => {
  const missing = [];
  for (const r of intl) for (const t of r.targets) if (t.quote && !corpus.includes(squash(t.quote))) missing.push(`${r.id}: ${t.quote.slice(0, 60)}`);
  for (const r of reports) for (const x of [...r.findings, ...r.recommendations]) if (x.quote && !corpus.includes(squash(x.quote))) missing.push(`${r.id}: ${x.quote.slice(0, 60)}`);
  assert.deepEqual(missing, [], `quotations absent from raw/:\n  ${missing.join('\n  ')}`);
});

// A copied quotation is in the source, so the test above passes it, while it supports a
// different claim (review of PR 326: the FCC Covered List finding carried the 1260H quote).
test('no two findings, recommendations or targets in one record share a quotation', () => {
  const repeated = [];
  const check = (id, items) => {
    const seen = new Set();
    for (const x of items) {
      if (!x.quote) continue;
      const q = squash(x.quote);
      if (seen.has(q)) repeated.push(`${id}: ${x.quote.slice(0, 60)}`);
      seen.add(q);
    }
  };
  for (const r of reports) check(r.id, [...r.findings, ...r.recommendations]);
  for (const r of intl) check(r.id, r.targets);
  assert.deepEqual(repeated, [], `the same quotation backs two claims:\n  ${repeated.join('\n  ')}`);
});

test('a record with no primary source is not rated High', () => {
  for (const r of intl) if (!r.sources.some((s) => s.primary)) assert.notEqual(r.confidence, 'High', `${r.id} is press-sourced and rated High`);
});

test('a non-English quotation says whose English it is', () => {
  for (const r of intl) if (r.targets.some((t) => t.quote_lang !== 'en')) assert.equal(r.translation, 'ours', `${r.id} quotes a non-English text; translation should be "ours" unless an official English exists`);
});

const RT = loadRT();

test('renderIntlPolicy prints every record, one block per country, first one open', () => {
  const html = RT.renderIntlPolicy(intl);
  const countries = [...new Set(intl.map((r) => r.country))];
  assert.equal((html.match(/<details class="collapsible-section intl-country"/g) || []).length, countries.length);
  assert.equal((html.match(/intl-country" id="[^"]+" open/g) || []).length, 1, 'exactly one country ships open');
  assert.equal((html.match(/<nav class="chip-nav chip-nav-scroll" id="intl-jump"/g) || []).length, 1);
  for (const r of intl) {
    assert(html.includes(`id="intl-${r.id}"`), `${r.id} not rendered`);
    for (const s of r.sources) assert(html.includes(RT.escapeHTML(s.url)), `${r.id} source link missing`);
  }
  assert(!/undefined|\bnull\b|NaN/.test(html), 'a missing field leaked into the page');
  // The note belongs to a record with no primary source, and to no other.
  const pressOnly = { ...intl[0], sources: intl[0].sources.map((s) => ({ ...s, primary: false })) };
  assert(RT.renderIntlPolicy([pressOnly]).includes('As reported in the press'), 'a press-sourced record lost its note');
  const withPrimary = intl.filter((r) => r.sources.some((s) => s.primary));
  assert(!RT.renderIntlPolicy(withPrimary).includes('As reported in the press'), 'a record with a government source carries the press note');
});

test('renderReports prints every report newest first and links quotes to their PDF page', () => {
  const html = RT.renderReports(reports);
  assert.equal((html.match(/<details class="collapsible-section report-entry"/g) || []).length, reports.length);
  assert.equal((html.match(/report-entry" id="[^"]+" open/g) || []).length, 1, 'exactly one report ships open');
  const order = [...html.matchAll(/report-entry" id="report-([^"]+)"/g)].map((m) => m[1]);
  const dates = order.map((id) => reports.find((r) => r.id === id).date);
  assert.deepEqual(dates, dates.slice().sort().reverse(), 'reports are not newest first');
  for (const r of reports) for (const x of [...r.findings, ...r.recommendations]) {
    if (x.pdf_page) assert(html.includes(RT.escapeHTML(`${r.pdf_url}#page=${x.pdf_page}`)), `${r.id} p.${x.pdf_page} is not linked`);
  }
  assert(!/undefined|\bnull\b|NaN/.test(html), 'a missing field leaked into the page');
});

test('an empty file renders nothing rather than an empty shell', () => {
  assert.equal(RT.renderIntlPolicy([]), '');
  assert.equal(RT.renderReports([]), '');
});

test('policies.html loads both files only when their tab opens', () => {
  const page = readFileSync(resolve(ROOT, 'docs/policies.html'), 'utf8');
  for (const f of ['intl_policy', 'reports']) {
    assert(page.includes(`/* on demand */ RT.loadData('${f}')`), `${f} is fetched on first load again`);
    assert.equal((page.match(new RegExp(`RT\\.loadData\\('${f}'\\)`, 'g')) || []).length, 1, `${f} is fetched twice`);
  }
  for (const id of ['panel-international', 'panel-reports', 'intl-body', 'reports-body']) assert(page.includes(`id="${id}"`), `#${id} is gone`);
});

const themes = json('state_policy.json');
const stateRecs = json('policies.json').filter((p) => p.level === 'State' || p.level === 'City');
const rawStates = resolve(ROOT, 'data/research/policy-deep-2026-11-28/raw-states');
// Bill PDFs print a line number at the start of every line and web pages use curly quotes,
// so both sides drop standalone one- or two-digit numbers and all quotation marks before comparing.
const loose = (s) => squash(s.replace(/(^|\s)\d{1,2}(?=\s)/g, ' ').replace(/[\u2018\u2019\u201C\u201D"']/g, ''));
const stateCorpus = loose(readdirSync(rawStates).map((f) => readFileSync(resolve(rawStates, f), 'utf8')).join('\n'));

test('every state or city record is filed under a state_policy theme', () => {
  const ids = new Set(themes.map((t) => t.id));
  for (const r of stateRecs) assert(ids.has(r.state_theme), `${r.id}: state_theme "${r.state_theme}" is not a theme in state_policy.json, so it would fall into "Other"`);
});

test('every state quotation is in the saved source text and says where it is from', () => {
  const missing = [];
  for (const r of stateRecs) {
    if (!r.quote) continue;
    assert(r.quote_where, `${r.id} has a quote and no quote_where`);
    if (!stateCorpus.includes(loose(r.quote))) missing.push(`${r.id}: ${r.quote.slice(0, 60)}`);
  }
  assert.deepEqual(missing, [], `quotations absent from raw-states/:\n  ${missing.join('\n  ')}`);
});

test('a date that is not the introduction says what it is', () => {
  for (const r of stateRecs) if (r.introduced_date_basis !== undefined) assert(r.introduced_date_basis.length > 3, `${r.id} has an empty introduced_date_basis`);
  for (const r of stateRecs) if (r.status_as_of) assert.match(r.status_as_of, /^\d{4}-\d{2}-\d{2}$/, `${r.id} status_as_of`);
});

test('renderStatePolicy prints every record once, one block per theme, first one open', () => {
  const html = RT.renderStatePolicy(themes, stateRecs);
  assert.equal((html.match(/<details class="collapsible-section sp-group"/g) || []).length, themes.length);
  assert.equal((html.match(/sp-group" id="[^"]+" open/g) || []).length, 1, 'exactly one theme ships open');
  assert.equal((html.match(/<li class="plan-version" id="sp-/g) || []).length, stateRecs.length);
  assert.equal((html.match(/<nav class="chip-nav chip-nav-scroll" id="sp-jump"/g) || []).length, 1);
  for (const r of stateRecs) {
    assert(html.includes(`id="sp-${r.id}"`), `${r.id} not rendered`);
    if (r.full_text_url) assert(html.includes(RT.escapeHTML(r.full_text_url)), `${r.id} full text link missing`);
    if (r.quote) assert(html.includes(RT.escapeHTML(r.quote)), `${r.id} quote missing`);
  }
  assert(!/undefined|\bnull\b|NaN/.test(html), 'a missing field leaked into the page');
  assert(!html.includes('id="sp-state-other"'), 'a record fell into "Other"');
});

test('a record with an unknown theme is still printed, under Other', () => {
  const html = RT.renderStatePolicy(themes.slice(0, 1), [{ id: 'x', level: 'State', state: 'ZZ', title: 'T', type: 'Bill', status: 'Committee', summary: 'S', sources: [], state_theme: 'nope' }]);
  assert(html.includes('id="sp-state-other"') && html.includes('id="sp-x"'));
  assert.equal(RT.renderStatePolicy([], []), '');
  assert.equal(RT.renderStatePolicy(themes, [{ id: 'f', level: 'Federal', title: 'T' }]).includes('id="sp-f"'), false, 'a federal record was printed on the States tab');
});

console.log(`policy-deep: ${passed} passed, ${failed} failed`);
process.exit(failed ? 1 : 0);
