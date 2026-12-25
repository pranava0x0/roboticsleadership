# Financing audit — 2026-12-25

Scope: main ccfdca5, preserving local preview-server fix e5519ec. No published IDs removed. Source inputs remain docs/data/companies.json (canonical here); schema additions are optional financing_type, equity_usd and debt_usd. Older consumers still see reported amount_usd. Updated consumers derive one annual breakdown and its equity projection; a missing breakdown in a cached list payload suppresses the equity KPI. Lifetime company figures remain separate reported snapshots, not equity sums. No conversion rates or valuation amounts were reconstructed or added.

Original Mujin releases independently confirm 2025 first-close financing of $233M ($133M equity/$100M debt) and December 22, 2026 financing of $168M ($70M equity/$98M debt), cumulative financing $579M. The first URL moved; the resolved company URL is retained alongside the original. Source receipts include hashes and short excerpts. Foundry’s $40M debt was preserved in an existing note while its numeric amount was null; it is restored as debt. Yahoo returned HTTP 429, so this pass does not independently verify that release. Existing confidence is retained; access failure is not evidence against a prior claim.

All 200 round entries have factual accounting buckets. Labels alone do not establish equity: otherwise unclassified rounds stay unspecified. Explicit debt/grant labels are separated; Formic’s $50M mixed round has no verified split and remains unsplit. Acquisitions, IPO/SPACs, secondary sales and rumored/in-progress raises are noncomparable. This conservative coverage boundary deliberately avoids recasting unknown tranches as equity. The $70M equity subtotal is NOT a complete estimate of industry equity investment.

2026 tracked USD: classified equity $70M; debt $138M; unsplit mixed $50M; unspecified $23.9789B; grants $0; reported financing subtotal $24.2369B. Noncomparable $1.1626B is shown separately and excluded. Totals reconcile without counting both a mixed round and its tranches. Historical USD conversions remain as recorded; exchange-rate dates are not consistently available. The detailed per-year numbers are in totals.json.

The ID audit finds 1420→1541 news, 123→125 companies and 100→104 policies from commit 1d4ec2f to current main, with no removed IDs. It includes subsequent local financing field corrections. In-scope dropped logs contain 122 candidates/113 distinct source_url values, not 129/125; five entries lack source_url and all have reasons. These reasons were inventoried, not independently substantiated against all sources; absent URLs and the earlier count discrepancy remain limitations.

Verification: mixed/debt/grant/unspecified/noncomparable fixtures, actual Mujin/Foundry fixtures, annual conservation, payload/KPI/table consistency, full npm suite, schema validation and bake check. Mobile headless Chrome entry-point check: equity KPI $70M, 16 coverage years, no horizontal page overflow. No push, PR, merge or deploy.


## Shipping follow-up

The five missing outbound URLs were recovered via the matching HN Algolia item IDs and added to their original exclusion logs, with lookup URLs and hashes retained in exclusion-link-recovery.json. This repairs link provenance, not the editorial reasons. The original 122-candidate/113-URL inventory remains recorded separately from the repaired counts. The earlier 129/125 claim remains unreconciled.

classification-ledger.json inventories every one of the 200 rounds: 169 unspecified, 26 noncomparable, three mixed (two with verified Mujin splits), one debt and one grant. Four further source checks are recorded: Figure September 2025 and Wayve May 2024 were accessible but did not establish instrument splits; Figure February 2024 and Skild January 2026 were access-unverified. Wayve’s “equity” navigation text is about diversity, not financing. These checks justify no additional equity classification. Remaining historical/source coverage is explicitly incomplete. Debt/grant/noncomparable labels retain the existing record’s facts, without claiming fresh independent verification.

The equity KPI now links to the financing breakdown and opens that disclosure; it no longer links to a lifetime financing sort. Authorized shipping proceeds through a focused PR with CI and deployment verification. No unrelated news-scrape PR or ingestion-plan.md is included.

The inclusive December 11–25 window contains 129 dropped candidates (121 distinct source URLs after recovery), whereas the snapshot diff excludes the unchanged December 11 baseline log and contains 122 candidates (114 URLs after recovery). This explains the seven-candidate difference; the prior 125-URL figure is not confirmed. Rewritten/retained candidates are not counted as exclusions.
