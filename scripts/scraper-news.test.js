#!/usr/bin/env node
// Regression tests for scraper-news.js helpers.
// Run: node scripts/scraper-news.test.js
import { decodeEntities, isRecent, matchesKeywords, makeId, hnTitleMatches, alreadySeen } from './scraper-news.js';
import { droppedKeys } from './dropped.js';
import { mkdtempSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

let failures = 0;
function eq(actual, expected, label) {
  if (actual !== expected) {
    failures++;
    console.error(`✗ ${label}\n    expected: ${JSON.stringify(expected)}\n    actual:   ${JSON.stringify(actual)}`);
  } else {
    console.log(`✓ ${label}`);
  }
}

// RSS sources with keywords must filter (2026-11-12: handleRss ignored them).
const PANDAILY = ['robot', 'humanoid', 'embodied', 'unitree'];
eq(matchesKeywords('Unrelated smartphone launch', PANDAILY), false, 'keyword filter drops an off-topic feed item');
eq(matchesKeywords('Loongson ports ROS 2 to its chip on a self-built ROBOT car', PANDAILY), true, 'keyword filter is case-insensitive');
eq(matchesKeywords('anything at all', []), true, 'empty keyword list keeps everything');
eq(matchesKeywords('anything at all', undefined), true, 'missing keyword list keeps everything');

// Hacker News titles: word-start match plus plural/-ic/-ics only (2026-12-10).
// Cases are titles from the 2026-12-10 scrape (data/research/refresh-2026-12-10-dropped.json).
const HN = ['robot', 'robotics', 'humanoid', 'automation', 'physical ai'];
eq(hnTitleMatches('Black Forest Labs Acquires Swiss Robotics Startup Mimic', HN), true, 'HN keeps a robotics headline');
eq(hnTitleMatches('Humanoid robot soldier wows China air show', HN), true, 'HN keeps a humanoid headline');
eq(hnTitleMatches('AI delivery robots with guns shoot a protester in simulations', HN), true, 'HN keeps a plural');
eq(hnTitleMatches("Claude can't open Amazon, and Amazon's robots.txt disallows Claude agents", HN), false, 'HN drops robots.txt');
eq(hnTitleMatches('Sir Demis Hassabis – Is Humanity Ready for the AI Revolution?', HN), false, 'HN drops humanity');
eq(hnTitleMatches('Rivian D2 Robotaxi', HN), false, 'HN drops robotaxi (word continues past the keyword)');
eq(hnTitleMatches('Tank Museum now closed as water pours in from 264 separate leaks', HN), false, 'HN drops a title with no keyword');
eq(hnTitleMatches('AMD expands its Physical AI stack', HN), true, 'HN matches a two-word keyword');
eq(hnTitleMatches('Warehouse automations at scale', HN), true, 'HN keeps a plural of automation');
eq(hnTitleMatches('Anything', []), false, 'HN with no keywords keeps nothing');

// The exact record that triggered the bug.
eq(
  decodeEntities('2026 Robotics Summit &#038; Expo'),
  '2026 Robotics Summit & Expo',
  'numeric decimal &#038; → &'
);

// Named entities.
eq(decodeEntities('a &amp; b'), 'a & b', 'named &amp;');
eq(decodeEntities('5 &lt; 10 &gt; 2'), '5 < 10 > 2', 'named &lt; / &gt;');
eq(decodeEntities('she said &quot;hi&quot;'), 'she said "hi"', 'named &quot;');
eq(decodeEntities('it&apos;s'), "it's", 'named &apos;');
eq(decodeEntities('year&#8217;s end'), 'year’s end', 'numeric &#8217; → ’');
eq(decodeEntities('thriving &#8212; here'), 'thriving — here', 'numeric &#8212; → —');

// Hex numeric form.
eq(decodeEntities('A&#x26;B'), 'A&B', 'numeric hex &#x26; → &');

// Mixed + idempotence on already-clean strings.
eq(decodeEntities('Plain title, no entities'), 'Plain title, no entities', 'no-op on clean string');
eq(decodeEntities(''), '', 'empty string');
eq(decodeEntities(undefined), undefined, 'undefined passthrough');

// XSS safety: decoding must NOT introduce live markup that bypasses the render
// escape. We decode to literal chars; the renderer re-escapes. Verify the
// decoded literal "<" is present (renderer's job to escape it on output).
eq(decodeEntities('&lt;img src=x&gt;'), '<img src=x>', 'decodes to literal (render layer re-escapes)');

// isRecent: date-range cutoff logic.
eq(isRecent('2026-06-01', '2026-05-31'), true,  'isRecent: within window');
eq(isRecent('2026-05-30', '2026-05-31'), false, 'isRecent: before cutoff');
eq(isRecent('2026-05-31', '2026-05-31'), true,  'isRecent: equal to cutoff');

// droppedKeys: rejected candidates from both log shapes the refresh has written.
const dir = mkdtempSync(join(tmpdir(), 'dropped-'));
writeFileSync(join(dir, 'refresh-2026-10-20-dropped.json'), JSON.stringify([{ run: 'x', dropped: [{ id: 'hn-1', source_url: 'https://a.example/1' }] }]));
writeFileSync(join(dir, 'refresh-2026-11-08-dropped.json'), JSON.stringify({ news: [{ id: 'fedreg-news-2026-22739', source_url: 'https://www.federalregister.gov/d/2026-22739' }], policies: [{ id: 'fedreg-2026-22743', title: 'Medicare' }] }));
writeFileSync(join(dir, 'refresh-2026-11-09-dropped.json'), '{not json');
writeFileSync(join(dir, 'other.json'), JSON.stringify({ id: 'not-a-drop-log' }));
const keys = droppedKeys(dir);
eq(keys.has('https://a.example/1'), true, 'droppedKeys: url from the {run, dropped} shape');
eq(keys.has('https://www.federalregister.gov/d/2026-22739'), true, 'droppedKeys: url from the {news, policies} shape');
eq(keys.has('fedreg-2026-22743'), true, 'droppedKeys: policy id with no url');
eq(keys.has('not-a-drop-log'), false, 'droppedKeys: ignores files that are not drop logs');
eq(droppedKeys(join(dir, 'missing')).size, 0, 'droppedKeys: missing dir is empty, not a crash');
rmSync(dir, { recursive: true });

// A drop log that names only the id must still block the candidate (2026-12-14:
// four HN ids dropped on 12-13 with no URL came straight back).
const seen = new Set(['hn-50866831', 'https://a.example/2']);
eq(alreadySeen(seen, { id: 'hn-50866831', source_url: 'https://blog.example/x' }), true, 'alreadySeen: id-only drop entry blocks');
eq(alreadySeen(seen, { id: 'hn-9', source_url: 'https://a.example/2' }), true, 'alreadySeen: url match blocks');
eq(alreadySeen(seen, { id: 'hn-10', source_url: 'https://a.example/3' }), false, 'alreadySeen: new id and url pass');

// RSS ids must not depend on chance: two branches scraping one article must agree (2026-11-24).
const L = 'https://www.therobotreport.com/hirebotics-adds-line-tracking/';
eq(makeId('Hirebotics adds line tracking', L), makeId('Hirebotics adds line tracking', L), 'makeId is deterministic for one link');
eq(makeId('Same title', L) === makeId('Same title', L + 'x'), false, 'makeId differs for different links');
eq(/^rss-hirebotics-adds-line-tracking-\d{1,3}$/.test(makeId('Hirebotics adds line tracking', L)), true, 'makeId keeps the rss-<slug>-<n> shape');

if (failures > 0) {
  console.error(`\n${failures} test(s) failed.`);
  process.exit(1);
}
console.log('\nAll tests passed.');
