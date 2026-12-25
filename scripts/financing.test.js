import assert from 'node:assert/strict';
import {loadRT} from './render-static.js';
const RT = loadRT();
const rows = [{funding_rounds:[
 {date:'2026-12',amount_usd:168e6,financing_type:'mixed',equity_usd:70e6,debt_usd:98e6},
 {date:'2026-12',amount_usd:40e6,financing_type:'debt'},
 {date:'2026-12',amount_usd:50e6,financing_type:'mixed'},
 {date:'2026-12',amount_usd:26e6,financing_type:'grant'},
 {date:'2026-12',amount_usd:10e6},
 {date:'2026-12',amount_usd:200e6,financing_type:'noncomparable'}]}];
const payload = RT.companiesListPayload(rows);
assert.deepEqual(JSON.parse(JSON.stringify(payload.financing_by_year['2026'])), {equity:70e6,debt:138e6,mixed:50e6,grant:26e6,unspecified:10e6,noncomparable:200e6,total:294e6});
assert.equal(payload.funding_by_year['2026'],70e6);
assert.equal(RT.companyKPIs([],payload.funding_by_year,2026)[0].value,'$70M');
assert(RT.renderFinancingSummary(payload.financing_by_year).includes('$294M'));
console.log('✓ financing: mixed/debt/unspecified/excluded inputs reconcile through payload, KPI and table');

import {readFileSync} from 'node:fs';
const actual = JSON.parse(readFileSync(new URL('../docs/data/companies.json',import.meta.url)));
for (const v of Object.values(RT.financingByYear(actual))) assert.equal(v.equity+v.debt+v.grant+v.mixed+v.unspecified,v.total);
const muj = RT.financingByYear(actual.filter(c=>c.id==='mujin'));
assert.equal(muj['2025'].equity,133e6); assert.equal(muj['2025'].debt,100e6);
assert.equal(muj['2026'].equity,70e6); assert.equal(muj['2026'].debt,98e6);
const foundry = RT.financingByYear(actual.filter(c=>c.id==='foundry-robotics'));
assert.equal(foundry['2026'].debt,40e6); assert.equal(foundry['2026'].equity,0);

assert.equal(RT.companyKPIs([],payload.funding_by_year,2026)[0].href,'companies.html#financing-breakdown');
assert(RT.renderFinancingSummary(payload.financing_by_year).includes('id="financing-breakdown"'));

// Exercise the actual mount glue: global initialization runs before the async
// company list resolves, so a fresh fragment must be applied after insertion.
import {runInNewContext} from 'node:vm';
const pageSource = readFileSync(new URL('../docs/companies.html',import.meta.url),'utf8');
const mountCode = pageSource.slice(pageSource.indexOf("    document.getElementById('financing-coverage').innerHTML"),pageSource.indexOf('    // A ranked row opens'));
for (const hash of ['#financing-breakdown','']) {
  const mount = {innerHTML:''}, target = {open:false,scrolled:false,scrollIntoView(){this.scrolled=true}};
  const location = {hash};
  const doc = {getElementById(id){return id==='financing-coverage'?mount:target}};
  runInNewContext(mountCode,{document:doc,location,financingByYear:payload.financing_by_year,RT:{renderFinancingSummary:RT.renderFinancingSummary,applyCollapsibleState(){assert(mount.innerHTML.includes('id="financing-breakdown"'));target.open=hash==='#financing-breakdown'},revealHashTarget(within){assert.equal(within,mount);if(hash==='#financing-breakdown'){target.open=true;target.scrollIntoView()}}}});
  assert.equal(target.open,hash==='#financing-breakdown');
  assert.equal(target.scrolled,hash==='#financing-breakdown');
}
