# PGE · Public procurement records

[Open the bilingual report](https://probing.you/PGE/v15.12/) · [Test the two price differences](https://probing.you/PGE/v15.12/#stages) · [Compare the filing rows](https://probing.you/PGE/v15.12/#paths12)

[![Two projects, three prices each. The award, DGA contract and e-GP contract are distinct figures.](./coverage.svg)](https://probing.you/PGE/v15.12/#stages)

## What changed on 27 December 2026

**The e-GP project summaries agree with the awards. The two contract-price differences and two unnamed filings remain open.** Version 15.12 compares six projects across the project, evaluation and contract screens. It tests two possible explanations for the lower construction amounts. Neither test establishes an amendment, payment, loss or coordination.

| Case | New evidence | Decisive record still needed |
|---|---|---|
| Bua Yai | The award and winning cell agree. One hypothetical combination of whole units matches the difference using estimate factors. At hundredth-unit precision there are 413 matches. | Signed prices, revised quantities, work measurements and any variation orders, including the drainage schedule. |
| Ban Phue | The result screen uses the replacement award date. None of 595 formula and month combinations crosses the downward adjustment threshold using the bid month. | The signed adjustment schedule, negotiation record, accepted quantities, dated revisions and the project journal. |
| Sa Kaeo | Seven names can be followed across the eight filing positions. One row contains only a date. | The quotation generated on successful submission and the committee record with the corresponding reference. |
| Toner | The unnamed filing appears first. The unnamed qualification row appears second. The only visible evaluation price is higher than the award. | The confirmed electronic quotation and the submission log. The sample and security records are separate checks. |

## Compare like with like

Use the [e-GP project search](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) with the project number and procurement year in [the report index](./v15.12/report_check.csv). Compare ข้อมูลโครงการ, ผลการจัดซื้อจัดจ้าง and ข้อมูลสัญญา. The [six-project table](./v15.12/stage_check.csv) preserves the summary and budget fields, the displayed winning amount when available, and the two contract records. The amount budgeted and the reference price occupy different fields. Dates of award and signing do not establish when a value changed.

- All six displayed percentages reproduce the budget less the summary amount, divided by that budget, rounded to two decimal places. Other percentages in the report are recalculations. All six DGA detail responses matched the earlier captures.
- Phimai has a lower contract amount than its award, with agreement between both contract records. Phuket is a comparison outside the two focal cases. Its DGA figure agrees with the award and differs from the printed e-GP value.
- The [earlier progress analysis](https://probing.you/PGE/v15.12/#administration) concerns the smaller segment within the e-GP contract price. Neither that segment nor a matching office entry explains the price difference between sources.

## Test price adjustments

The draft packages refer to construction price escalation. We screened [monthly Commerce Ministry indices](https://data.go.th/dataset/tpso_data_106) against 35 formulas from the Bureau of the Budget. Some formulas are specific to other agencies. The broad screen tests sensitivity, without assigning any formula to a contract.

- The four illustrative classes are buildings, earthwork, reinforced concrete roads, and concrete pipes and manholes. Across both projects, none of 124 bid-month comparisons in these classes falls below 0.960. The signing-month sensitivity test gives the same result.
- Across all 35 formulas, 45 of 490 Bua Yai comparisons fall below 0.960 with the bid month as base. Ban Phue has zero of 595. The [calculation guide, p. 5](https://uploads.tpso.go.th/tpso_journal_issue_56_mar_59.pdf#page=5) describes truncation. The test uses monthly values from the displayed start through delivery. It does not reconstruct actual instalments or a final negotiation date.
- [Monthly series](./v15.12/k_months.csv) · [Formula weights and manual pages](./v15.12/k_rules.csv) · [Ranges](./v15.12/k_ranges.csv). Weights are percentages. Truncate ratios and weighted terms to three decimals at each step. The range file stores K in thousandths.

## Test quantities

The [estimate lines](./v15.12/estimate_lines.csv) partition each estimate into 22 items. Each scenario selects two distinct lines with estimated quantities above one. Each quantity starts at one positive increment and cannot exceed its estimate. Counted items remain integral. The figures describe hypothetical reductions at estimate rates. No changed quantity was observed.

| Rate basis with 0.01 increments | Bua Yai fits | Ban Phue fits |
|---|---:|---:|
| Before estimate factors | 386 | 482 |
| With estimate factors | 413 | 0 |
| Factored prices scaled to the award | 511 | 33 |

Using the estimate factors, the only whole-unit Bua Yai fit uses 24 m of V-drain and 123 m of pipe. This is one solution to a specified calculation. The result is sensitive to the rate model and measurement precision. The [full grid](./v15.12/quantity_tests.csv) counts distinct quantity combinations and line pairs separately. The scaled model uses the award divided by the total of the factored estimate lines. Round the combined value once to satang, half up.

## Follow the visible rows

The [row-order table](./v15.12/row_order.csv) uses one-based filing positions. Zero marks a qualification row without a visible name. The disclosed evaluation and printed sequences contain only priced rows. We matched names within each project after separating the displayed company identifier. Distinct prices within each project link the evaluation rows to the printed offers. Restricting those offers to qualified names reproduces the order of all 18 named qualifications across 19 named filings. The number and order of rows cannot supply a missing identity.

Both tenders require a single offer. See [Sa Kaeo, pp. 4–5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=4) and [toner, pp. 4–6](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492335.pdf#page=4). The [confirmation example linked in the report](https://probing.you/PGE/v15.12/#paths12) points to the numbered quotation. The example is general guidance. Neither case has a verified receipt-to-quotation link in this review. The [previous order test](./v15.12/row_checks.csv) uses five separate comparison projects.

## Reproduce the review

Keep all 28 CSVs and [check_snapshot.py](./v15.12/check_snapshot.py) in one folder. Use Python 3.10 or later. The first command checks the tables, six projects, construction formulas and whole-unit grid. The second adds every quantity precision and the full earlier monthly offset search. Neither command uses the network.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --all-subsets
```

[Hashes](./v15.12/SHA256SUMS.txt) · [Disbursement charts](./v15.12/progress.csv) · [Office entries](./v15.12/office_trace.csv) · [Document checks](./v15.12/attachment_checks.csv) · [Offset limits](./v15.12/offset_limits.csv) · [Account changes](./v15.12/account_checks.csv) · [Draft terms](./v15.12/drafts.csv) · [Monthly observations](./v15.12/office_periods.csv)

[Benchmark](./v15.12/benchmark.csv) · [Details](./v15.12/verified.csv) · [Decisions](./v15.12/recovery.csv) · [Coded filings](./v15.12/bids.csv) · [Disputes](./v15.12/conflicts.csv) · [Context](./v15.12/context.csv) · [List gaps](./v15.12/gaps.csv) · [Register](./v15.12/registers.csv) · [Annual comparison](./v15.12/annual.csv) · [Agreements](./v15.12/agreements.csv) · [Four open cases](./v15.12/followup.csv) · [Archive comparison](./v15.12/field_audit.csv)

All 21 earlier CSVs remain unchanged. The verifier checks internal consistency. Independent source authentication still requires the original records.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/) · [15.12](./v15.12/)
