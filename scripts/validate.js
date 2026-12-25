#!/usr/bin/env node
/**
 * validate.js — schema check across docs/data/*.json
 *
 * No dependencies. Run with Node 18+.
 *
 * Usage:
 *   node scripts/validate.js                # check all
 *   node scripts/validate.js companies      # check one file
 */

import { readFileSync, existsSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const __filename = fileURLToPath(import.meta.url);
const ROOT = resolve(dirname(__filename), '..');
const DATA_DIR = resolve(ROOT, 'docs/data');

const SCHEMAS = {
  companies: {
    required: ['id', 'name', 'founded', 'hq', 'website', 'funding_rounds', 'tags', 'data_confidence', 'sources', 'last_updated', 'themes', 'map_category'],
    types: {
      id: 'string',
      name: 'string',
      funding_rounds: 'array',
      deployments: 'array',
      tags: 'array',
      sources: 'array',
      themes: 'array',
      financials: 'object',
    },
    custom: (rec, addError) => {
      if (rec.data_confidence && !['high', 'medium', 'low'].includes(rec.data_confidence)) {
        addError(`data_confidence "${rec.data_confidence}" not in {high, medium, low}`);
      }
      // Canonical market-map segments. Mirrored by SEGMENTS in docs/companies.html —
      // the frontend builds its dropdown/map from record values, so a new id here
      // shows up there automatically; only the display label needs adding.
      const validSegments = ['humanoid', 'brains', 'industrial', 'defense', 'field', 'service', 'enablers'];
      if (rec.map_category && !validSegments.includes(rec.map_category)) {
        addError(`map_category "${rec.map_category}" not in canonical set {${validSegments.join(', ')}}`);
      }
      // companies.html reads f.name / f.role; a bare string renders an empty <li>
      // and drops the founder from search (Codex, PR #298).
      (rec.founders || []).forEach((f, i) => {
        if (!f || typeof f !== 'object' || typeof f.name !== 'string' || !f.name) {
          addError(`founders[${i}] must be an object with a non-empty name`);
        }
      });
      if (!Array.isArray(rec.sources) || rec.sources.length === 0) {
        addError('record has no sources[] — every record must cite at least one primary source');
      }
      // sources[] entries may be a string (legacy) or { url, archive_url? } (current)
      (rec.sources || []).forEach((s, i) => {
        if (typeof s === 'string') return;
        if (s && typeof s === 'object' && typeof s.url === 'string') return;
        addError(`sources[${i}] must be a URL string or { url, archive_url? } object`);
      });
      (rec.funding_rounds || []).forEach((r, i) => {
        if (!r.date) addError(`funding_rounds[${i}] missing date`);
        if (r.financing_type && !['equity', 'debt', 'mixed', 'grant', 'unspecified', 'noncomparable'].includes(r.financing_type)) addError(`funding_rounds[${i}] invalid financing_type`);
        for (const key of ['amount_usd', 'equity_usd', 'debt_usd']) {
          if (r[key] != null && (!Number.isFinite(r[key]) || r[key] < 0)) addError(`funding_rounds[${i}] invalid ${key}`);
        }
        if (r.financing_type === 'mixed' && (r.equity_usd || 0) + (r.debt_usd || 0) > (r.amount_usd || 0)) addError(`funding_rounds[${i}] tranches exceed financing amount`);

        if (!r.round) addError(`funding_rounds[${i}] missing round name`);
        if (r.confidence && !['confirmed', 'reported', 'rumored'].includes(r.confidence)) {
          addError(`funding_rounds[${i}].confidence "${r.confidence}" not in {confirmed, reported, rumored}`);
        }
      });
    },
  },
  policies: {
    required: ['id', 'title', 'type', 'level', 'introduced_date', 'status', 'summary', 'robotics_scope', 'sources', 'last_updated', 'themes'],
    types: {
      themes: 'array'
    },
    custom: (rec, addError) => {
      const validStatuses = ['Introduced', 'Committee', 'Passed House', 'Passed Senate', 'Passed Congress', 'Signed', 'In effect', 'Expired', 'Active', 'In development', 'Draft'];
      if (!validStatuses.includes(rec.status)) {
        addError(`status "${rec.status}" not in canonical set`);
      }
      const validTypes = ['Bill', 'Executive Order', 'Regulation', 'Incentive Program', 'Procurement', 'Initiative', 'Standard'];
      if (!validTypes.includes(rec.type)) {
        addError(`type "${rec.type}" not in canonical set`);
      }
      const validLevels = ['Federal', 'State', 'City'];
      if (!validLevels.includes(rec.level)) {
        addError(`level "${rec.level}" not in canonical set`);
      }
      if (!Array.isArray(rec.sources) || rec.sources.length === 0) {
        addError('record has no sources[]');
      }
      (rec.sources || []).forEach((s, i) => {
        if (typeof s === 'string') return;
        if (s && typeof s === 'object' && typeof s.url === 'string') return;
        addError(`sources[${i}] must be a URL string or { url, archive_url? } object`);
      });
    },
  },
  news: {
    required: ['id', 'title', 'date', 'source', 'source_url', 'summary', 'category', 'sentiment', 'confidence'],
    custom: (rec, addError) => {
      const validCategories = ['Funding', 'Deployment', 'Policy', 'Competitive', 'Supply Chain', 'Geopolitics', 'Research'];
      if (!validCategories.includes(rec.category)) {
        addError(`category "${rec.category}" not in canonical set`);
      }
      if (!['Positive', 'Neutral', 'Negative', 'Mixed'].includes(rec.sentiment)) {
        addError(`sentiment "${rec.sentiment}" not in {Positive, Neutral, Negative, Mixed}`);
      }
      if (!['High', 'Medium', 'Low'].includes(rec.confidence)) {
        addError(`confidence "${rec.confidence}" not in {High, Medium, Low}`);
      }
      if (!rec.source_url || !/^https?:\/\//.test(rec.source_url)) {
        addError(`source_url is missing or not a URL: "${rec.source_url}"`);
      }
    },
  },
  themes: {
    required: ['id', 'name', 'narrative', 'direction', 'last_updated'],
    custom: (rec, addError) => {
      if (!['Accelerating', 'Stable', 'Slowing'].includes(rec.direction)) {
        addError(`direction "${rec.direction}" not in {Accelerating, Stable, Slowing}`);
      }
    },
  },
  // intl_policy.json — national robotics policy outside the US and China (policies.html, International tab).
  intl_policy: {
    required: ['id', 'country', 'issuer', 'title', 'type', 'issued_date', 'status', 'summary', 'targets', 'translation', 'sources', 'confidence', 'captured_at'],
    types: { targets: 'array', sources: 'array' },
    custom: (rec, addError) => {
      const types = ['Strategy', 'Law', 'Regulation', 'Funding programme', 'Standard', 'Alliance'];
      if (!types.includes(rec.type)) addError(`type "${rec.type}" not in {${types.join(', ')}}`);
      if (!['official', 'ours'].includes(rec.translation)) addError(`translation "${rec.translation}" not in {official, ours}`);
      if (!['High', 'Medium'].includes(rec.confidence)) addError(`confidence "${rec.confidence}" not in {High, Medium}: a Low record stays in the research folder`);
      if (!/^\d{4}(-\d{2}){0,2}$/.test(String(rec.issued_date))) addError(`issued_date "${rec.issued_date}" is not YYYY, YYYY-MM or YYYY-MM-DD`);
      if (rec.title_original && !rec.lang) addError('title_original needs lang, or the page cannot mark its language');
      if (!Array.isArray(rec.sources) || rec.sources.length === 0) addError('record has no sources[]');
      (rec.sources || []).forEach((s, i) => {
        if (!s || !/^https:\/\//.test(String(s.url)) || typeof s.primary !== 'boolean') addError(`sources[${i}] needs an https url and a boolean primary`);
      });
      if (!Array.isArray(rec.targets) || rec.targets.length === 0) addError('record has no targets[]: a policy with nothing quoted from it is not ready');
      (rec.targets || []).forEach((t, i) => {
        if (!t || !t.text) addError(`targets[${i}] has no text`);
        if (t && t.quote && !t.quote_lang) addError(`targets[${i}] has a quote and no quote_lang`);
      });
      if (rec.budget && (typeof rec.budget.amount !== 'number' || !rec.budget.currency)) addError('budget needs a numeric amount and a currency');
    },
  },
  // reports.json — published reports and testimony (policies.html, Reports tab).
  reports: {
    required: ['id', 'title', 'publisher', 'date', 'type', 'url', 'summary', 'findings', 'recommendations', 'figures', 'confidence', 'captured_at'],
    types: { findings: 'array', recommendations: 'array', figures: 'array' },
    custom: (rec, addError) => {
      const types = ['Government', 'Congressional', 'Think tank', 'Industry association', 'International body', 'Market research'];
      if (!types.includes(rec.type)) addError(`type "${rec.type}" not in {${types.join(', ')}}`);
      if (!['High', 'Medium'].includes(rec.confidence)) addError(`confidence "${rec.confidence}" not in {High, Medium}`);
      if (!/^\d{4}(-\d{2}){0,2}$/.test(String(rec.date))) addError(`date "${rec.date}" is not YYYY, YYYY-MM or YYYY-MM-DD`);
      if (!/^https:\/\//.test(String(rec.url))) addError('url must be https');
      const items = [...(rec.findings || []), ...(rec.recommendations || [])];
      if (items.length === 0) addError('report has no findings or recommendations');
      items.forEach((x, i) => {
        if (!x || !x.text) addError(`item ${i} has no text`);
        if (x && x.pdf_page != null && !Number.isInteger(x.pdf_page)) addError(`item ${i} pdf_page must be an integer: it becomes #page= in a link`);
        if (x && x.pdf_page != null && !rec.pdf_url) addError(`item ${i} has a pdf_page and the report has no pdf_url`);
      });
    },
  },
  state_policy: {
    required: ['id', 'title', 'summary', 'direction', 'sources'],
    types: {
      key_points: 'array',
      example_states: 'array',
      sources: 'array',
    },
    custom: (rec, addError) => {
      if (!['Accelerating', 'Stable', 'Slowing'].includes(rec.direction)) {
        addError(`direction "${rec.direction}" not in {Accelerating, Stable, Slowing}`);
      }
      if (!Array.isArray(rec.sources) || rec.sources.length === 0) {
        addError('record has no sources[] — every state-policy theme must cite at least one source');
      }
      (rec.sources || []).forEach((s, i) => {
        if (s && typeof s === 'object' && typeof s.url === 'string') return;
        addError(`sources[${i}] must be a { url, label? } object`);
      });
    },
  },
  agencies: {
    required: ['id', 'name', 'full_name', 'parent', 'url', 'show_in_rd_table', 'notes'],
    types: {
      id: 'string',
      name: 'string',
      full_name: 'string',
      parent: 'string',
      url: 'string',
      show_in_rd_table: 'boolean',
      notes: 'array'
    },
    custom: (rec, addError) => {
      if (rec.programs !== undefined) {
        addError('programs field is deprecated; convert programs to first-class policies in policies.json and use notes instead');
      }
      if (rec.show_in_rd_table === true) {
        const condFields = ['rd_focus', 'applications', 'manufacturing'];
        condFields.forEach(f => {
          if (rec[f] == null || rec[f] === '') {
            addError(`missing field "${f}" required when show_in_rd_table is true`);
          }
        });
      }
      if (rec.notes) {
        rec.notes.forEach((note, idx) => {
          if (typeof note !== 'string') {
            addError(`notes[${idx}] must be a string`);
          }
        });
      }
    }
  },
};

// Scraper bookkeeping that must never reach the published site. A record still
// carrying one of these has not been through curation, so shipping it puts
// unreviewed noise on a tracker whose whole claim is that every record is
// vetted and cited. validate.js gates the Pages deploy (pages.yml), so failing
// here makes uncurated data unshippable rather than merely discouraged.
// `_meta` is deliberately absent: it is a real, published envelope field.
//
// The same validator runs at two points with opposite needs, which is why
// --allow-uncurated exists:
//   scrape workflows  → --allow-uncurated: records were *just* ingested and are
//                       supposed to carry the marker; check their shape only.
//   pages.yml (deploy) → strict (default): the marker means a curator hasn't
//                       looked yet, so the record must not ship.
// Curating a record means clearing the flag; that is the whole handshake.
const INTERNAL_FLAGS = ['_requires_curator_review', '_scraped'];

export function checkInternalFlags(data) {
  const errs = [];
  const walk = (node, path) => {
    if (Array.isArray(node)) {
      node.forEach((v, i) => walk(v, `${path}[${i}]`));
      return;
    }
    if (!node || typeof node !== 'object') return;
    for (const flag of INTERNAL_FLAGS) {
      if (flag in node) {
        const where = path || 'root';
        const id = node.id ? ` (${node.id})` : '';
        errs.push(`${where}${id}: carries internal flag "${flag}" — curate the record or drop it before publishing`);
      }
    }
    for (const [k, v] of Object.entries(node)) {
      walk(v, path ? `${path}.${k}` : k);
    }
  };
  walk(data, '');
  return errs;
}

function checkRecord(rec, schema, recIdx) {
  const errs = [];
  const add = (msg) => errs.push(msg);
  (schema.required || []).forEach((f) => {
    if (rec[f] == null || rec[f] === '') add(`missing required field "${f}"`);
  });
  Object.entries(schema.types || {}).forEach(([f, t]) => {
    if (rec[f] == null) return;
    if (t === 'array' && !Array.isArray(rec[f])) add(`field "${f}" should be an array`);
    else if (t !== 'array' && typeof rec[f] !== t) add(`field "${f}" should be a ${t}, got ${typeof rec[f]}`);
  });
  if (schema.custom) schema.custom(rec, add);
  return errs;
}

// supply_chain.json — structured document: _meta + overview + chain_stages +
// categories + companies + stakeholders + government_programs + facts.
// Every category/company/entity must cite at least one source URL.
function validateSupplyChain(name, data) {
  const errors = [];
  const add = (m) => errors.push(m);
  const isURL = (u) => typeof u === 'string' && /^https?:\/\//.test(u);
  const checkSources = (rec, label) => {
    if (!Array.isArray(rec.sources) || rec.sources.length === 0) {
      add(`${label}: no sources[] — every record must cite at least one source`);
      return;
    }
    rec.sources.forEach((s, i) => {
      const url = typeof s === 'string' ? s : s && s.url;
      if (!isURL(url)) add(`${label}: sources[${i}] is not a URL`);
    });
  };

  if (!data._meta || !data._meta.last_updated) add('_meta.last_updated missing');
  if (!data.overview || !data.overview.bluf) add('overview.bluf missing');
  checkSources(data.overview || {}, 'overview (BLUF)');
  if (!Array.isArray(data.overview?.kpis) || data.overview.kpis.length === 0) add('overview.kpis missing or empty');
  (data.overview?.kpis || []).forEach((k, i) => {
    if (!k.label || !k.value) add(`overview.kpis[${i}] needs label + value`);
    checkSources(k, `overview.kpis[${i}] (${k.label || '?'})`);
  });

  (data.shipments || []).forEach((s, i) => {
    const label = `shipments[${i}] (${s.id || '?'})`;
    ['id', 'name', 'definition', 'year', 'note'].forEach((f) => { if (!s[f]) add(`${label} missing "${f}"`); });
    if (s.units != null && typeof s.units !== 'number') add(`${label}: units must be a number or null`);
    checkSources(s, label);
  });

  (data.production_trend || []).forEach((p, i) => {
    const label = `production_trend[${i}] (${p.year || '?'})`;
    ['year', 'note'].forEach((f) => { if (!p[f]) add(`${label} missing "${f}"`); });
    ['us_units', 'china_units', 'row_units'].forEach((f) => {
      if (typeof p[f] !== 'number') add(`${label}: "${f}" must be a number`);
    });
    if (typeof p.projected !== 'boolean') add(`${label}: "projected" must be a boolean`);
    checkSources(p, label);
  });

  const VALID_POSITIONS = ['strong', 'contested', 'weak'];
  if (!Array.isArray(data.chain_stages) || data.chain_stages.length === 0) add('chain_stages missing or empty');
  const stageIds = new Set();
  (data.chain_stages || []).forEach((s, i) => {
    ['id', 'name', 'us_position', 'note'].forEach((f) => { if (!s[f]) add(`chain_stages[${i}] missing "${f}"`); });
    if (s.us_position && !VALID_POSITIONS.includes(s.us_position)) {
      add(`chain_stages[${i}].us_position "${s.us_position}" not in {strong, contested, weak}`);
    }
    checkSources(s, `chain_stages[${i}] (${s.id || '?'})`);
    if (s.id) stageIds.add(s.id);
  });

  if (!Array.isArray(data.categories) || data.categories.length === 0) add('categories missing or empty');
  const catIds = new Set();
  (data.categories || []).forEach((c, i) => {
    const label = `categories[${i}] (${c.id || '?'})`;
    ['id', 'name', 'stage', 'summary'].forEach((f) => { if (!c[f]) add(`${label} missing "${f}"`); });
    if (c.id) {
      if (catIds.has(c.id)) add(`${label}: duplicate id`);
      catIds.add(c.id);
    }
    if (c.stage && stageIds.size && !stageIds.has(c.stage)) add(`${label}: unknown stage "${c.stage}"`);
    ['us_share_pct', 'china_share_pct', 'row_share_pct'].forEach((f) => {
      if (c[f] != null && (typeof c[f] !== 'number' || c[f] < 0 || c[f] > 100)) {
        add(`${label}: ${f} must be a number 0–100 or null`);
      }
    });
    if (!Array.isArray(c.chokepoints)) add(`${label}: chokepoints must be an array`);
    (c.chokepoints || []).forEach((ck, j) => {
      if (!ck || typeof ck !== 'object' || !ck.text) add(`${label}: chokepoints[${j}] must be { text, source }`);
      else if (!isURL(ck.source)) add(`${label}: chokepoints[${j}] source must be a URL`);
    });
    checkSources(c, label);
  });

  if (!Array.isArray(data.companies) || data.companies.length === 0) add('companies missing or empty');
  const coIds = new Set();
  (data.companies || []).forEach((c, i) => {
    const label = `companies[${i}] (${c.id || '?'})`;
    ['id', 'name', 'country', 'role'].forEach((f) => { if (!c[f]) add(`${label} missing "${f}"`); });
    if (c.id) {
      if (coIds.has(c.id)) add(`${label}: duplicate id`);
      coIds.add(c.id);
    }
    if (!Array.isArray(c.categories) || c.categories.length === 0) {
      add(`${label}: categories[] missing — every company maps to ≥1 category`);
    } else if (catIds.size) {
      c.categories.forEach((id) => { if (!catIds.has(id)) add(`${label}: unknown category "${id}"`); });
    }
    (c.sites || []).forEach((s, j) => {
      if (!s.location) add(`${label}: sites[${j}] missing location`);
    });
    (c.financing || []).forEach((f, j) => {
      if (!f.date) add(`${label}: financing[${j}] missing date`);
      if (!f.detail) add(`${label}: financing[${j}] missing detail`);
      if (f.amount_usd != null && typeof f.amount_usd !== 'number') add(`${label}: financing[${j}].amount_usd must be a number or null`);
    });
    checkSources(c, label);
  });

  if (!Array.isArray(data.stakeholders) || data.stakeholders.length === 0) add('stakeholders missing or empty');
  (data.stakeholders || []).forEach((g, i) => {
    if (!g.group) add(`stakeholders[${i}] missing group name`);
    if (!Array.isArray(g.entities) || g.entities.length === 0) add(`stakeholders[${i}] (${g.group || '?'}) has no entities`);
    (g.entities || []).forEach((e, j) => {
      const label = `stakeholders[${i}].entities[${j}] (${e.name || '?'})`;
      ['name', 'type', 'role'].forEach((f) => { if (!e[f]) add(`${label} missing "${f}"`); });
      (e.actions || []).forEach((a, k) => {
        if (!a.detail) add(`${label}: actions[${k}] missing detail`);
      });
      checkSources(e, label);
    });
  });

  (data.government_programs || []).forEach((p, i) => {
    if (!p.name || !p.agency) add(`government_programs[${i}] needs name + agency`);
    if (!isURL(p.source)) add(`government_programs[${i}] (${p.name || '?'}): source must be a URL`);
  });
  (data.facts || []).forEach((f, i) => {
    if (!f.label || !f.value) add(`facts[${i}] needs label + value`);
    if (!isURL(f.source)) add(`facts[${i}] (${f.label || '?'}): source must be a URL`);
  });

  const records = (data.categories?.length || 0) + (data.companies?.length || 0) +
    (data.stakeholders || []).reduce((n, g) => n + (g.entities?.length || 0), 0);
  return { name, ok: errors.length === 0, errors, records };
}

// us_china.json — side-by-side comparison: _meta + bluf + sections[].metrics + unitree_case
function validateUSChina(name, data) {
  const errors = [];
  const add = (m) => errors.push(m);
  const isURL = (u) => typeof u === 'string' && /^https?:\/\//.test(u);
  const checkSources = (rec, label) => {
    if (!Array.isArray(rec.sources) || rec.sources.length === 0) {
      add(`${label}: no sources[]`);
      return;
    }
    rec.sources.forEach((s, i) => {
      const url = typeof s === 'string' ? s : s && s.url;
      if (!isURL(url)) add(`${label}: sources[${i}] is not a URL`);
    });
  };
  if (!data._meta || !data._meta.last_updated) add('_meta.last_updated missing');
  if (!data.bluf || !data.bluf.headline || !data.bluf.body) add('bluf needs headline + body');
  checkSources(data.bluf || {}, 'bluf');
  if (!Array.isArray(data.sections) || data.sections.length === 0) add('sections missing or empty');
  const VALID_EDGES = ['us', 'china', 'even'];
  const ids = new Set();
  (data.sections || []).forEach((sec, i) => {
    if (!sec.id || !sec.title) add(`sections[${i}] needs id + title`);
    if (!Array.isArray(sec.metrics) || sec.metrics.length === 0) add(`sections[${i}] (${sec.id || '?'}) has no metrics`);
    (sec.metrics || []).forEach((m, j) => {
      const label = `sections[${i}].metrics[${j}] (${m.id || '?'})`;
      ['id', 'metric', 'us', 'china', 'edge'].forEach((f) => { if (!m[f]) add(`${label} missing "${f}"`); });
      if (m.edge && !VALID_EDGES.includes(m.edge)) add(`${label}: edge "${m.edge}" not in {us, china, even}`);
      if (m.id) {
        if (ids.has(m.id)) add(`${label}: duplicate metric id`);
        ids.add(m.id);
      }
      checkSources(m, label);
    });
  });
  if (!data.unitree_case || !data.unitree_case.title || !Array.isArray(data.unitree_case.rows) || data.unitree_case.rows.length === 0) {
    add('unitree_case needs title + rows[]');
  }
  (data.unitree_case?.rows || []).forEach((r, i) => {
    const label = `unitree_case.rows[${i}] (${r.dimension || '?'})`;
    ['dimension', 'unitree', 'us_oems'].forEach((f) => { if (!r[f]) add(`${label} missing "${f}"`); });
    checkSources(r, label);
  });
  const records = (data.sections || []).reduce((n, s) => n + (s.metrics?.length || 0), 0) + (data.unitree_case?.rows?.length || 0);
  return { name, ok: errors.length === 0, errors, records };
}

// rd.json — R&D page: sections of records, each with sources[] {url, quote?, captured_at} + status.
export const RD_STATUSES = ['verified', 'snippet-only'];
export function validateRd(name, data) {
  const errors = [];
  const add = (m) => errors.push(m);
  const isURL = (u) => typeof u === 'string' && /^https?:\/\//.test(u);
  const isDate = (d) => typeof d === 'string' && /^\d{4}(-\d{2}(-\d{2})?)?$/.test(d);
  const ids = new Set();
  let records = 0;
  const check = (rec, label, required) => {
    records++;
    if (!rec || typeof rec !== 'object') { add(`${label}: not an object`); return; }
    required.forEach((f) => { if (rec[f] == null || rec[f] === '') add(`${label} missing "${f}"`); });
    if (rec.id) {
      if (ids.has(rec.id)) add(`${label}: duplicate id "${rec.id}"`);
      ids.add(rec.id);
    }
    if (!RD_STATUSES.includes(rec.status)) add(`${label}: status "${rec.status}" not in {${RD_STATUSES.join(', ')}}`);
    if (!Array.isArray(rec.sources) || rec.sources.length === 0) { add(`${label}: no sources[]`); return; }
    if (!rec.sources.some((src) => isURL(src && src.url))) add(`${label}: no http(s) source`);
    rec.sources.forEach((src, i) => {
      if (!isURL(src && src.url)) add(`${label}: sources[${i}].url is not http(s)`);
      if (!isDate(src && src.captured_at)) add(`${label}: sources[${i}].captured_at missing or not YYYY[-MM[-DD]]`);
    });
  };
  if (!isDate(data.updated)) add('updated missing');
  const rid = (r) => (r && r.id) || '?';
  if (!data.method || !data.method.vendor_reported || !data.method.snippet_only) add('method needs vendor_reported + snippet_only');
  const s = data.sections || {};
  const list = (v, label) => {
    if (!Array.isArray(v) || v.length === 0) { add(`${label} missing or empty`); return []; }
    return v;
  };
  list(s.models, 'sections.models').forEach((r, i) => check(r, `models[${i}] (${rid(r)})`, ['id', 'name', 'developer', 'country', 'weights']));
  list(s.world_models, 'sections.world_models').forEach((r, i) => {
    check(r, `world_models[${i}] (${rid(r)})`, ['id', 'name', 'developer', 'country', 'role']);
    if (!['simulator', 'policy', 'both'].includes(r && r.role)) add(`world_models[${i}]: role "${r.role}" invalid`);
  });
  list(s.benchmarks, 'sections.benchmarks').forEach((r, i) => {
    check(r, `benchmarks[${i}] (${rid(r)})`, ['id', 'name', 'maintainer', 'measures', 'metric', 'evaluator', 'as_of']);
    if (!Array.isArray(r && r.leaders)) add(`benchmarks[${i}]: leaders must be an array`);
  });
  const a = s.areas || {};
  list(a.areas, 'sections.areas.areas').forEach((area, i) => {
    if (!area || !area.id || !area.name) { add(`areas[${i}] needs id + name`); return; }
    if (area.id) { if (ids.has(area.id)) add(`areas[${i}]: duplicate id "${area.id}"`); ids.add(area.id); }
    list(area.items, `areas[${i}].items`).forEach((r, j) => check(r, `areas[${i}].items[${j}] (${rid(r)})`, ['id', 'actor', 'evidence']));
  });
  list(a.datasets, 'sections.areas.datasets').forEach((r, i) => check(r, `datasets[${i}] (${rid(r)})`, ['id', 'name', 'maintainer']));
  list(a.compute, 'sections.areas.compute').forEach((r, i) => check(r, `compute[${i}] (${rid(r)})`, ['id', 'name', 'vendor']));
  const c = s.components || {};
  list(c.prices, 'components.prices').forEach((r, i) => check(r, `prices[${i}] (${rid(r)})`, ['id', 'source_org', 'value']));
  list(c.bom_shares, 'components.bom_shares').forEach((r, i) => check(r, `bom_shares[${i}] (${rid(r)})`, ['id', 'source_org', 'shares']));
  list(c.facts, 'components.facts').forEach((r, i) => check(r, `facts[${i}] (${rid(r)})`, ['id', 'group', 'claim']));
  return { name, ok: errors.length === 0, errors, records };
}

function validateFile(name, opts = {}) {
  const filename = resolve(DATA_DIR, `${name}.json`);
  if (!existsSync(filename)) {
    return { name, ok: false, errors: [`File not found: ${filename}`], records: 0 };
  }
  let data;
  try {
    data = JSON.parse(readFileSync(filename, 'utf8'));
  } catch (err) {
    return { name, ok: false, errors: [`JSON parse failed: ${err.message}`], records: 0 };
  }
  return validateData(name, data, opts);
}

// Schema check + curation gate over already-parsed data. This is the seam the
// tests drive: it's where the gate is wired into the result, so unhooking the
// gate fails a test here. A unit test of checkInternalFlags alone would not —
// it passes happily while the gate sits disconnected.
export function validateData(name, data, opts = {}) {
  const result = validateContent(name, data);
  // The gate applies to every dataset whatever its shape, so it runs here
  // rather than inside any one schema branch.
  if (opts.allowUncurated) return result;
  const flagErrors = checkInternalFlags(data);
  if (flagErrors.length) {
    result.ok = false;
    result.errors = [...flagErrors, ...result.errors];
  }
  return result;
}

function validateContent(name, data) {
  // sources.json is config, no per-record schema
  if (name === 'sources') {
    const keys = Object.keys(data).filter((k) => k !== '_meta');
    return { name, ok: keys.length > 0, errors: keys.length === 0 ? ['sources.json has no scraper-type keys'] : [], records: keys.length };
  }
  // supply_chain.json is a structured document (object with sections), not a record array
  if (name === 'supply_chain') {
    return validateSupplyChain(name, data);
  }
  // us_china.json is a structured comparison document
  if (name === 'us_china') {
    return validateUSChina(name, data);
  }
  if (name === 'rd') {
    return validateRd(name, data);
  }
  if (!Array.isArray(data)) {
    return { name, ok: false, errors: ['Top-level JSON should be an array of records'], records: 0 };
  }
  const schema = SCHEMAS[name];
  if (!schema) {
    return { name, ok: true, errors: [`(no schema defined for "${name}" — skipping content check)`], records: data.length };
  }
  const errors = [];
  const ids = new Set();
  data.forEach((rec, i) => {
    if (!rec.id) {
      errors.push(`#${i} missing id`);
    } else if (ids.has(rec.id)) {
      errors.push(`#${i} duplicate id "${rec.id}"`);
    } else {
      ids.add(rec.id);
    }
    const recErrors = checkRecord(rec, schema, i);
    recErrors.forEach((e) => errors.push(`#${i} (${rec.id || '?'}): ${e}`));
  });
  if (name === 'news') duplicateScrapedUrls(data).forEach((e) => errors.push(e));
  return { name, ok: errors.length === 0, errors, records: data.length };
}

// A scraped record (rss-/hn-/fedreg-/reddit- id) that shares its source_url with any other record
// is the same story stored twice. Curated records may share a URL (several stories citing one
// newsletter roundup), so only a scraped record in the pair is an error (2026-11-24: 8 pairs).
export function duplicateScrapedUrls(news) {
  const SCRAPED = /^(rss|hn|fedreg|reddit)-/;
  const byUrl = new Map();
  for (const r of news) {
    if (!r || !r.source_url) continue;
    if (!byUrl.has(r.source_url)) byUrl.set(r.source_url, []);
    byUrl.get(r.source_url).push(r.id);
  }
  const out = [];
  for (const [url, ids] of byUrl) {
    if (ids.length > 1 && ids.some((id) => SCRAPED.test(String(id)))) {
      out.push(`duplicate source_url shared by ${ids.join(', ')} (${url}): keep one record`);
    }
  }
  return out;
}

function checkCrossRefs() {
  // Catches drift where a news / theme record points to a deleted company / policy / news id.
  const errs = [];
  let companies, policies, news, themes, agencies;
  try {
    companies = JSON.parse(readFileSync(resolve(DATA_DIR, 'companies.json'), 'utf8'));
    policies  = JSON.parse(readFileSync(resolve(DATA_DIR, 'policies.json'),  'utf8'));
    news      = JSON.parse(readFileSync(resolve(DATA_DIR, 'news.json'),      'utf8'));
    themes    = JSON.parse(readFileSync(resolve(DATA_DIR, 'themes.json'),    'utf8'));
    agencies  = JSON.parse(readFileSync(resolve(DATA_DIR, 'agencies.json'),  'utf8'));
  } catch (e) {
    return [`Could not load all five data files for cross-ref check: ${e.message}`];
  }
  const C = new Set(companies.map((c) => c.id));
  const P = new Set(policies.map((p) => p.id));
  const N = new Set(news.map((n) => n.id));
  const T = new Set(themes.map((t) => t.id));
  const A = new Set(agencies.map((a) => a.id));

  const check = (rec, kind, field, refSet) =>
    (rec[field] || []).forEach((id) => {
      if (!refSet.has(id)) errs.push(`${kind} "${rec.id}" → unknown ${field.replace(/^related_/, '')} id "${id}"`);
    });
  news.forEach((n) => {
    check(n, 'news', 'companies', C);
    check(n, 'news', 'policies', P);
    check(n, 'news', 'themes', T);
  });
  companies.forEach((c) => {
    check(c, 'company', 'themes', T);
  });
  // A State or City record prints on policies.html inside its state_policy.json theme; one
  // with no theme, or a renamed one, would drop into an "Other" block nobody curated.
  let stateThemes = null;
  try { stateThemes = new Set(JSON.parse(readFileSync(resolve(DATA_DIR, 'state_policy.json'), 'utf8')).map((t) => t.id)); } catch { /* reported by the file's own schema check */ }
  policies.forEach((p) => {
    check(p, 'policy', 'themes', T);
    if (stateThemes && (p.level === 'State' || p.level === 'City') && !stateThemes.has(p.state_theme)) {
      errs.push(`policy "${p.id}" → state_theme "${p.state_theme}" is not a theme id in state_policy.json`);
    }
    if (p.quote && !p.quote_where) errs.push(`policy "${p.id}" → has a quote and no quote_where`);
    if (p.agency_responsible) {
      if (!Array.isArray(p.agency_responsible)) {
        errs.push(`policy "${p.id}" → agency_responsible should be an array`);
      } else {
        p.agency_responsible.forEach((id) => {
          if (!A.has(id)) errs.push(`policy "${p.id}" → unknown agency id "${id}"`);
        });
      }
    }
  });
  return errs;
}

function main() {
  const args = process.argv.slice(2);
  // Positional = one dataset name; flags are order-independent so
  // `validate.js news --allow-uncurated` and the reverse both work.
  const allowUncurated = args.includes('--allow-uncurated');
  const requested = args.find((a) => !a.startsWith('--'));
  const files = requested
    ? [requested]
    : ['companies', 'policies', 'news', 'themes', 'sources', 'agencies', 'state_policy', 'intl_policy', 'reports', 'supply_chain', 'us_china', 'rd'];

  if (allowUncurated) {
    console.log('⚠ --allow-uncurated: curation gate OFF (shape checks only). Deploy validation still enforces it.\n');
  }

  let allOk = true;
  for (const name of files) {
    const r = validateFile(name, { allowUncurated });
    const status = r.ok ? '✓' : '✗';
    console.log(`${status} ${name.padEnd(12)} ${String(r.records).padStart(4)} records`);
    if (!r.ok) allOk = false;
    r.errors.slice(0, 15).forEach((e) => console.log(`   ${e}`));
    if (r.errors.length > 15) console.log(`   …and ${r.errors.length - 15} more`);
  }

  // Cross-ref check only when running the full sweep (not per-file)
  if (!requested) {
    const xerrs = checkCrossRefs();
    const status = xerrs.length === 0 ? '✓' : '✗';
    console.log(`${status} cross-refs   ${String(xerrs.length).padStart(4)} broken`);
    xerrs.slice(0, 15).forEach((e) => console.log(`   ${e}`));
    if (xerrs.length > 15) console.log(`   …and ${xerrs.length - 15} more`);
    if (xerrs.length) allOk = false;
  }

  if (!allOk) {
    console.error('\nValidation failed.');
    process.exit(1);
  }
  console.log('\nAll files valid.');
}

// Only validate when invoked directly, so importing checkInternalFlags
// (e.g. from the regression test) doesn't run the whole sweep and exit.
if (process.argv[1] && resolve(process.argv[1]) === __filename) {
  main();
}
