#!/usr/bin/env node
import { readFileSync, writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { droppedKeys } from './dropped.js';

const __filename = fileURLToPath(import.meta.url);
const ROOT = resolve(dirname(__filename), '..');
const DATA_DIR = resolve(ROOT, 'docs/data');

const newsFile = resolve(DATA_DIR, 'news.json');
const sourcesFile = resolve(DATA_DIR, 'sources.json');

// Parse --days=N from argv (default: 3)
function parseDays() {
  const arg = process.argv.find(a => a.startsWith('--days='));
  if (arg) {
    const n = parseInt(arg.split('=')[1], 10);
    if (!isNaN(n) && n > 0) return n;
  }
  return 3;
}

// Decode HTML entities that survive RSS feeds (numeric &#NNN;/&#xNN; and the
// common named ones). Storage holds literal characters; the render layer
// (escapeHTML in app.js) re-escapes on output, so this stays XSS-safe.
const NAMED_ENTITIES = {
  amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", nbsp: ' ',
  rsquo: '’', lsquo: '‘', ldquo: '“', rdquo: '”',
  mdash: '—', ndash: '–', hellip: '…'
};
export function decodeEntities(str) {
  if (!str) return str;
  return str
    .replace(/&#x([0-9a-fA-F]+);/g, (_, hex) => String.fromCodePoint(parseInt(hex, 16)))
    .replace(/&#(\d+);/g, (_, dec) => String.fromCodePoint(parseInt(dec, 10)))
    .replace(/&(amp|lt|gt|quot|apos|nbsp|rsquo|lsquo|ldquo|rdquo|mdash|ndash|hellip);/g,
      (m, name) => NAMED_ENTITIES[name] ?? m);
}

// Extremely simple XML/RSS regex parser
function parseRSS(xmlStr) {
  const items = [];
  const itemRegex = /<item>([\s\S]*?)<\/item>/gi;
  let match;
  while ((match = itemRegex.exec(xmlStr)) !== null) {
    const itemBlock = match[1];
    const titleMatch = /<title><!\[CDATA\[([\s\S]*?)\]\]><\/title>|<title>([\s\S]*?)<\/title>/i.exec(itemBlock);
    const linkMatch = /<link>([\s\S]*?)<\/link>/i.exec(itemBlock);
    const pubDateMatch = /<pubDate>([\s\S]*?)<\/pubDate>/i.exec(itemBlock);
    const descMatch = /<description><!\[CDATA\[([\s\S]*?)\]\]><\/description>|<description>([\s\S]*?)<\/description>/i.exec(itemBlock);

    if (titleMatch && linkMatch) {
      items.push({
        title: decodeEntities((titleMatch[1] || titleMatch[2] || '').trim()),
        link: linkMatch[1].trim(),
        pubDate: pubDateMatch ? pubDateMatch[1].trim() : new Date().toISOString(),
        description: decodeEntities((descMatch ? (descMatch[1] || descMatch[2] || '') : '').replace(/<[^>]*>?/gm, '').trim())
      });
    }
  }
  return items;
}

function categorize(text) {
  const t = text.toLowerCase();
  if (t.includes('funding') || t.includes('raised') || t.includes('series')) return 'Funding';
  if (t.includes('policy') || t.includes('bill') || t.includes('regulation')) return 'Policy';
  if (t.includes('research') || t.includes('paper') || t.includes('study')) return 'Research';
  if (t.includes('deploy') || t.includes('pilot') || t.includes('customer')) return 'Deployment';
  return 'Competitive';
}

// The suffix is a hash of the link, not a random number: two branches that scrape the same
// article must produce the same id, or a merge keeps both (2026-11-24: 5 RSS stories were
// stored twice, e.g. rss-hirebotics-adds-line-tracking-715 and -455).
export function makeId(title, link = '') {
  let slug = title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, '');
  if (slug.length > 30) slug = slug.substring(0, 30).replace(/-$/, '');
  let h = 2166136261;
  for (const ch of String(link || title)) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619) >>> 0; }
  return `rss-${slug}-${h % 1000}`;
}

function toDateStr(raw) {
  try {
    const d = new Date(raw);
    if (!isNaN(d.valueOf())) return d.toISOString().split('T')[0];
  } catch (_) {}
  return new Date().toISOString().split('T')[0];
}

// Returns true if dateStr is within the last `days` calendar days.
// A candidate is already seen when its URL or its id is in the set. Drop logs
// often record only the id (2026-12-13 listed hn-50866831 without a URL), so a
// URL-only check let rejected Hacker News and RSS items back in on 12-14.
export function alreadySeen(seen, record) {
  return seen.has(record.source_url) || seen.has(record.id);
}

export function isRecent(dateStr, cutoff) {
  return dateStr >= cutoff;
}

// An empty or missing keyword list means "keep everything" (the trade feeds).
// A general-tech feed (Pandaily) relies on this to stay robotics-only; until
// 2026-11-12 only the Reddit handler applied it, so an RSS source's keywords
// were silently ignored (Codex review, PR #297).
export function matchesKeywords(text, keywords) {
  if (!keywords || keywords.length === 0) return true;
  const t = String(text || '').toLowerCase();
  return keywords.some((k) => t.includes(String(k).toLowerCase()));
}

// Hacker News titles need a stricter test than the trade feeds: Algolia's
// typo tolerance and substring hits let "root", "humanities" and "robots.txt"
// through, and 267 of 581 HN records were off-topic (issues.md 2026-11-15).
// A keyword must start a word and may only take a plural or -ic/-ics ending,
// so "robot" keeps "robots" and "robotics" but not "robotaxi".
export function hnTitleMatches(title, keywords) {
  const t = String(title || '').toLowerCase().replace(/robots\.txt/g, ' ');
  return (keywords || []).some((k) => {
    const esc = String(k).toLowerCase().replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    return new RegExp(`\\b${esc}(s|ic|ics)?\\b`).test(t);
  });
}

async function handleRss(source, news, existingUrls, cutoff, today) {
  console.log(`Fetching RSS from ${source.url}...`);
  const res = await fetch(source.url, {
    headers: {
      'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36'
    }
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} from ${source.id}`);
  }
  const xml = await res.text();
  const items = parseRSS(xml);

  let added = 0;
  for (const item of items) {
    if (existingUrls.has(item.link)) continue;
    const dateStr = toDateStr(item.pubDate);
    if (!isRecent(dateStr, cutoff)) continue; // skip items older than cutoff
    if (!matchesKeywords(item.title + ' ' + item.description, source.keywords)) continue;

    const summary = item.description.substring(0, 200) + (item.description.length >= 200 ? '...' : '') || item.title;
    const record = {
      id: makeId(item.title, item.link),
      title: item.title,
      date: dateStr,
      source: source.publication || source.id,
      source_type: 'News',
      source_url: item.link,
      summary,
      category: categorize(item.title + ' ' + item.description),
      companies: [],
      policies: [],
      themes: [],
      sentiment: 'Neutral',
      confidence: 'Medium',
      tags: ['rss-import'],
      // Nothing here has been read by a human yet. validate.js rejects this
      // flag at deploy time, so the record cannot reach the site until a
      // curator clears it. See scripts/validate.js § INTERNAL_FLAGS.
      _requires_curator_review: true,
    };
    if (alreadySeen(existingUrls, record)) continue;
    news.unshift(record);
    existingUrls.add(item.link);
    added++;
  }
  console.log(`  Added ${added} from ${source.id} (cutoff ${cutoff})`);
  return added;
}

async function handleFederalRegister(source, news, existingUrls, cutoff, today) {
  const url = `${source.url}&conditions%5Bpublication_date%5D%5Bgte%5D=${cutoff}&per_page=20`;
  console.log(`Fetching Federal Register news from ${url}...`);
  const res = await fetch(url, {
    headers: { 'User-Agent': 'robotics-tracker/1.0 (https://github.com/pranava0x0/roboticsleadership)' }
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} from ${source.id}`);
  }
  const data = await res.json();
  let added = 0;
  for (const doc of data.results || []) {
    if (existingUrls.has(doc.html_url)) continue;
    const dateStr = doc.publication_date || today;
    if (!isRecent(dateStr, cutoff)) continue;

    const rawSummary = doc.abstract || doc.title;
    const summary = rawSummary.substring(0, 200) + (rawSummary.length >= 200 ? '...' : '');
    const record = {
      id: `fedreg-news-${doc.document_number}`.toLowerCase(),
      title: doc.title,
      date: dateStr,
      source: source.publication || source.id,
      source_type: 'Government',
      source_url: doc.html_url,
      summary,
      category: categorize(doc.title + ' ' + (doc.abstract || '')),
      companies: [],
      policies: [],
      themes: [],
      sentiment: 'Neutral',
      confidence: 'Medium',
      tags: ['federal-register', 'rss-import'],
      _requires_curator_review: true,
    };
    if (alreadySeen(existingUrls, record)) continue;
    news.unshift(record);
    existingUrls.add(doc.html_url);
    added++;
  }
  console.log(`  Added ${added} from ${source.id} (cutoff ${cutoff})`);
  return added;
}

async function handleReddit(source, news, existingUrls, cutoff, today) {
  const cutoffTs = new Date(cutoff).getTime() / 1000;
  const url = `${source.url}?limit=100&sort=new`;
  console.log(`Fetching Reddit from ${url}...`);
  const res = await fetch(url, {
    headers: { 'User-Agent': 'robotics-tracker/1.0 (Node.js; +https://github.com/pranava0x0/roboticsleadership)' }
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} from ${source.id}`);
  }
  const data = await res.json();
  const posts = (data?.data?.children || []).map(c => c.data);
  const keywords = source.keywords || [];

  let added = 0;
  for (const post of posts) {
    if (existingUrls.has(post.url)) continue;
    if (post.created_utc < cutoffTs) continue; // older than cutoff

    // Keyword filter — only ingest if any keyword appears in title or selftext
    if (!matchesKeywords(post.title + ' ' + (post.selftext || ''), keywords)) continue;

    const postUrl = post.url.startsWith('http') ? post.url : `https://www.reddit.com${post.permalink}`;
    const dateStr = toDateStr(new Date(post.created_utc * 1000).toISOString());
    const summary = (post.selftext || post.title).substring(0, 200) + ((post.selftext || '').length >= 200 ? '...' : '');

    const record = {
      id: `reddit-${post.id}`,
      title: post.title,
      date: dateStr,
      source: source.publication || source.id,
      source_type: 'Community',
      source_url: postUrl,
      summary: summary || post.title,
      category: categorize(post.title + ' ' + (post.selftext || '')),
      companies: [],
      policies: [],
      themes: [],
      sentiment: 'Neutral',
      confidence: 'Low',
      tags: ['reddit', 'community'],
      _requires_curator_review: true,
    };
    if (alreadySeen(existingUrls, record)) continue;
    news.unshift(record);
    existingUrls.add(post.url);
    added++;
  }
  console.log(`  Added ${added} from ${source.id} (cutoff ${cutoff})`);
  return added;
}

async function handleHackerNews(source, news, existingUrls, cutoff, today) {
  const cutoffTs = Math.floor(new Date(cutoff).getTime() / 1000);
  const keywords = source.keywords || [];
  const queries = keywords.filter(k => k.length > 4).slice(0, 3); // up to 3 meaningful terms
  let added = 0;
  const seenIds = new Set();

  for (const q of queries) {
    const url = `https://hn.algolia.com/api/v1/search_by_date?query=${encodeURIComponent(q)}&tags=story&numericFilters=created_at_i%3E${cutoffTs}&hitsPerPage=30&typoTolerance=false`;
    console.log(`Fetching HN from query="${q}"...`);
    let res;
    try {
      res = await fetch(url, { headers: { 'User-Agent': 'robotics-tracker/1.0 (https://github.com/pranava0x0/roboticsleadership)' } });
    } catch (e) {
      console.error(`  HN fetch failed: ${e.message}`);
      continue;
    }
    if (!res.ok) {
      throw new Error(`HTTP ${res.status} from hacker-news-robotics on query="${q}"`);
    }
    const data = await res.json();
    for (const hit of data.hits || []) {
      if (!hit.url || existingUrls.has(hit.url) || seenIds.has(hit.objectID)) continue;
      if (hit.created_at_i < cutoffTs) continue;
      seenIds.add(hit.objectID);

      const title = decodeEntities((hit.title || '').trim());
      if (!hnTitleMatches(title, keywords)) continue;
      const summary = decodeEntities((hit.story_text || title).replace(/<[^>]*>/g, '').substring(0, 200));
      const dateStr = toDateStr(new Date(hit.created_at_i * 1000).toISOString());
      const postUrl = hit.url || `https://news.ycombinator.com/item?id=${hit.objectID}`;

      const record = {
        id: `hn-${hit.objectID}`,
        title,
        date: dateStr,
        source: source.publication || source.id,
        source_type: 'Community',
        source_url: postUrl,
        summary: summary || title,
        category: categorize(title + ' ' + (hit.story_text || '')),
        companies: [],
        policies: [],
        themes: [],
        sentiment: 'Neutral',
        confidence: 'Low',
        tags: ['hacker-news', 'community'],
        _requires_curator_review: true,
      };
      if (alreadySeen(existingUrls, record)) continue;
      news.unshift(record);
      existingUrls.add(postUrl);
      added++;
    }
    await new Promise(r => setTimeout(r, 1500)); // rate limit: 1.5s between queries
  }
  console.log(`  Added ${added} from ${source.id} (cutoff ${cutoff})`);
  return added;
}

async function main() {
  const days = parseDays();
  const today = new Date().toISOString().split('T')[0];
  const cutoff = new Date(Date.now() - days * 24 * 60 * 60 * 1000).toISOString().split('T')[0];
  console.log(`Fetching news from the last ${days} days (cutoff: ${cutoff})`);

  const sourcesData = JSON.parse(readFileSync(sourcesFile, 'utf8'));
  const news = JSON.parse(readFileSync(newsFile, 'utf8'));
  // Rejected candidates count as seen, so a dropped notice is not re-added.
  const dropped = droppedKeys(resolve(ROOT, 'data/research'));
  const existingUrls = new Set([...news.map(n => n.source_url), ...news.map(n => n.id), ...dropped]);
  console.log(`Skipping ${dropped.size} ids/urls from earlier dropped-candidate logs`);
  let addedTotal = 0;

  const enabledSources = sourcesData.news.filter(s => s.enabled);

  for (const source of enabledSources) {
    // The `source.publication || source.id` fallback in every record template
    // exists so a misconfigured source still produces a valid record — but on
    // its own it silently re-arms the exact defect that put a scraper slug
    // ("hacker-news-robotics") in 729 of 785 bylines. validate.js has no
    // per-entry schema for sources.json, so nothing else catches it. Warn once
    // per source rather than once per record.
    if (!source.publication) {
      console.warn(`  WARNING: source "${source.id}" has no "publication" — its bylines will print the scraper id`);
    }
    try {
      if (source.type === 'rss') {
        addedTotal += await handleRss(source, news, existingUrls, cutoff, today);
      } else if (source.type === 'federal-register-search') {
        addedTotal += await handleFederalRegister(source, news, existingUrls, cutoff, today);
      } else if (source.type === 'reddit-json') {
        addedTotal += await handleReddit(source, news, existingUrls, cutoff, today);
      } else if (source.type === 'hacker-news-search') {
        addedTotal += await handleHackerNews(source, news, existingUrls, cutoff, today);
      } else {
        console.log(`  Skipping ${source.id} (unhandled type: ${source.type})`);
        continue;
      }
      source.last_run = today;
    } catch (e) {
      console.error(`Failed to process ${source.id}: ${e.message}`);
    }
  }

  if (addedTotal > 0) {
    writeFileSync(newsFile, JSON.stringify(news, null, 2));
    console.log(`\nAdded ${addedTotal} new news records total.`);
  } else {
    console.log('\nNo new news found.');
  }

  sourcesData._meta.last_updated = today;
  writeFileSync(sourcesFile, JSON.stringify(sourcesData, null, 2) + '\n');
}

// Only run the scraper when invoked directly, so importing decodeEntities
// (e.g. from the regression test) doesn't trigger network fetches.
if (process.argv[1] && resolve(process.argv[1]) === __filename) {
  main().catch(err => {
    console.error(err);
    process.exit(1);
  });
}
