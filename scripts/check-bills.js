// Compare every tracked federal bill with govinfo's public bill-status files, and
// report the ones whose status on the site is behind. Report only: it edits nothing.
//
//   node scripts/check-bills.js
//
// Added 2027-01-02: H.R. 6207 passed both chambers in December while policies.json
// still said "Committee". govinfo needs no key and answers plain requests; it can lag
// congress.gov by a few days after a signing, so a match is not proof that nothing moved.
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

const DELAY_MS = 1500;
const RANK = { Draft: 0, Introduced: 1, Committee: 1, 'Passed House': 2, 'Passed Senate': 2, 'Passed Congress': 3, Signed: 4, 'In effect': 4 };

// "H.R. 8189 / S. 4235" -> [{type:'hr',num:'8189'},{type:'s',num:'4235'}]. "S. Rept." is a report, not a bill.
export function billRefs(billNumber) {
  return [...String(billNumber || '').matchAll(/(H\.\s?R\.|S\.)\s?(\d+)/g)]
    .map((m) => ({ type: m[1].startsWith('H') ? 'hr' : 's', num: m[2] }));
}

export function congressOf(policy) {
  const m = String(policy.full_text_url || '').match(/\/(\d{3})th-congress\/|BILLS-(\d{3})/);
  return m ? m[1] || m[2] : null;
}

// Every action counts, not only the latest: "Message on Senate action sent to the House" follows a passage.
export function parseStatus(xml) {
  const actions = [...String(xml).matchAll(/<item>\s*<actionDate>([^<]+)<\/actionDate>[\s\S]*?<\/item>/g)]
    .map((m) => ({ date: m[1], text: (m[0].match(/<text>([^<]*)<\/text>/) || [])[1] || '' }));
  // Related bills carry their own latestAction earlier in the file; the bill's own is the last one.
  const latest = [...String(xml).matchAll(/<latestAction>\s*<actionDate>([^<]+)<\/actionDate>\s*(?:<actionTime>[^<]*<\/actionTime>\s*)?<text>([^<]*)<\/text>/g)]
    .map((m) => ({ date: m[1], text: m[2] })).pop() || null;
  const has = (re) => actions.concat(latest || []).some((a) => re.test(a.text));
  const house = has(/^(On passage Passed|On motion to suspend the rules and pass the bill.*Agreed to|Passed\/agreed to in House)/i);
  const senate = has(/^(Passed Senate|Passed\/agreed to in Senate)/i);
  // The House marks every amended passage "as amended", so it counts only when the Senate went first.
  const dateOf = (re) => actions.filter((a) => re.test(a.text)).map((a) => a.date).sort()[0];
  const housePassed = dateOf(/^(On passage Passed|On motion to suspend the rules and pass the bill).*/i);
  const amended = has(/^Passed Senate with (an )?amendments?\b/i)
    || (has(/pass the bill, as amended.*Agreed to|^Passed House \(Amended\)/i) && dateOf(/^Passed Senate/i) < housePassed);
  const agreed = has(/(House|Senate) agreed to (the )?(House|Senate) amendment|agree to the (House|Senate) amendment.*Agreed to|Conference report agreed to/i);
  let stage = 'Introduced';
  if (has(/Became Public Law|Signed by President/i)) stage = 'Signed';
  // A second chamber that amends sends the bill back, so two passages alone do not finish it.
  else if (has(/Presented to President/i) || (house && senate && (agreed || !amended))) stage = 'Passed Congress';
  else if (house) stage = 'Passed House';
  else if (senate) stage = 'Passed Senate';
  return { stage, latest };
}

export function isBehind(siteStatus, stage) {
  return siteStatus in RANK && RANK[stage] > RANK[siteStatus];
}

async function main() {
  const policies = JSON.parse(readFileSync(new URL('../docs/data/policies.json', import.meta.url)));
  let behind = 0, unread = 0;
  for (const p of policies.filter((x) => x.level === 'Federal' && x.type === 'Bill' && congressOf(x))) {
    for (const { type, num } of billRefs(p.bill_number)) {
      const c = congressOf(p);
      const url = `https://www.govinfo.gov/bulkdata/BILLSTATUS/${c}/${type}/BILLSTATUS-${c}${type}${num}.xml`;
      try {
        const res = await fetch(url, { headers: { 'User-Agent': 'robotics-tracker/0.1 (static site; bill status check)' }, signal: AbortSignal.timeout(20000) });
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const { stage, latest } = parseStatus(await res.text());
        if (!latest) throw new Error('no latest action in the file');
        const flag = isBehind(p.status, stage);
        if (flag) behind++;
        console.log(`${flag ? 'BEHIND' : 'ok    '} ${type.toUpperCase()} ${num} | site: ${p.status} | govinfo: ${stage} | ${latest.date} ${latest.text.slice(0, 90)} | ${p.id}`);
      } catch (e) {
        unread++;
        console.log(`UNREAD ${type.toUpperCase()} ${num} | ${e.message} | ${p.id}`);
      }
      await new Promise((r) => setTimeout(r, DELAY_MS));
    }
  }
  console.log(`${behind} behind, ${unread} unread`);
  if (behind || unread) process.exitCode = 1;
}

if (process.argv[1] === fileURLToPath(import.meta.url)) await main();
