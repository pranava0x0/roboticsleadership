// Offline checks for scripts/check-bills.js. No network.
import assert from 'node:assert/strict';
import { billRefs, congressOf, parseStatus, isBehind } from './check-bills.js';

const item = (d, t) => `<item><actionDate>${d}</actionDate><text>${t}</text></item>`;
const file = (items, [d, t]) => `<bill><actions>${items.join('')}</actions><latestAction><actionDate>${d}</actionDate><text>${t}</text></latestAction></bill>`;
const tests = {
  'reads both numbers of a companion pair and skips report numbers': () => {
    assert.deepEqual(billRefs('H.R. 8189 / S. 4235'), [{ type: 'hr', num: '8189' }, { type: 's', num: '4235' }]);
    assert.deepEqual(billRefs('S. 4784 §917; S. Rept. 119-127'), [{ type: 's', num: '4784' }]);
    assert.deepEqual(billRefs('Discussion Draft'), []);
    assert.deepEqual(billRefs(null), []);
  },
  'takes the Congress from either link form': () => {
    assert.equal(congressOf({ full_text_url: 'https://www.congress.gov/bill/119th-congress/house-bill/6207/text' }), '119');
    assert.equal(congressOf({ full_text_url: 'https://www.govinfo.gov/content/pkg/BILLS-120hr1ih/html/BILLS-120hr1ih.htm' }), '120');
    assert.equal(congressOf({}), null);
  },
  'H.R. 6207: presented to the President is ahead of Committee (the 2027-01-02 miss)': () => {
    const s = parseStatus(file([item('2026-12-16', 'Passed Senate without amendment by Unanimous Consent.'), item('2026-12-14', 'On motion to suspend the rules and pass the bill, as amended Agreed to by voice vote.')], ['2026-12-22', 'Presented to President.']));
    assert.equal(s.stage, 'Passed Congress');
    assert.equal(s.latest.date, '2026-12-22');
    assert.ok(isBehind('Committee', s.stage));
    assert.ok(!isBehind('Passed Congress', s.stage));
  },
  'a Senate amendment keeps a bill short of Congress until the House agrees': () => {
    const two = [item('2026-09-10', 'On passage Passed by the Yeas and Nays: 220 - 200.'), item('2026-10-01', 'Passed Senate with an amendment by Unanimous Consent.')];
    assert.equal(parseStatus(file(two, ['2026-10-02', 'Message on Senate action sent to the House.'])).stage, 'Passed House');
    assert.equal(parseStatus(file([...two, item('2026-10-09', 'On motion that the House agree to the Senate amendment Agreed to by voice vote.')], ['2026-10-09', 'Motion to reconsider laid on the table.'])).stage, 'Passed Congress');
  },
  'a House amendment to a Senate bill needs the Senate to agree (Codex review, PR 395)': () => {
    const two = [item('2026-09-10', 'Passed Senate without amendment by Unanimous Consent.'), item('2026-10-01', 'On motion to suspend the rules and pass the bill, as amended Agreed to by voice vote.')];
    assert.notEqual(parseStatus(file(two, ['2026-10-02', 'Message on House action received in Senate.'])).stage, 'Passed Congress');
    assert.equal(parseStatus(file([...two, item('2026-10-09', 'Senate agreed to the House amendment to S. 1 by Unanimous Consent.')], ['2026-10-09', 'Message on Senate action sent to the House.'])).stage, 'Passed Congress');
  },
  'a House bill amended before the Senate passes it unchanged has cleared Congress': () => {
    const two = [item('2026-12-14', 'On motion to suspend the rules and pass the bill, as amended Agreed to by voice vote.'), item('2026-12-16', 'Passed Senate without amendment by Unanimous Consent.')];
    assert.equal(parseStatus(file(two, ['2026-12-16', 'Message on Senate action sent to the House.'])).stage, 'Passed Congress');
  },
  'one chamber, a referral and a signing': () => {
    assert.equal(parseStatus(file([item('2026-09-10', 'On passage Passed by the Yeas and Nays: 220 - 200.')], ['2026-09-11', 'Received in the Senate.'])).stage, 'Passed House');
    assert.equal(parseStatus(file([], ['2026-04-02', 'Referred to the House Committee on Oversight and Government Reform.'])).stage, 'Introduced');
    assert.equal(parseStatus(file([], ['2026-12-30', 'Became Public Law No: 119-999.'])).stage, 'Signed');
  },
  'a related bill\'s later action is not read as this bill\'s': () => {
    const related = '<relatedBills><item><title>x</title><latestAction><actionDate>2026-12-22</actionDate><text>Presented to President.</text></latestAction></item></relatedBills>';
    const s = parseStatus(related + file([], ['2026-04-02', 'Referred to committee.']));
    assert.equal(s.stage, 'Introduced');
    assert.equal(s.latest.date, '2026-04-02');
  },
  'an expired or unknown status is never called behind, and an empty file has no latest action': () => {
    assert.ok(!isBehind('Expired', 'Signed'));
    assert.equal(parseStatus('').latest, null);
  },
};
console.log('check-bills');
for (const [name, fn] of Object.entries(tests)) { fn(); console.log(`  ✓ ${name}`); }
