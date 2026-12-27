# PGE · Public procurement records

[Open the Thai and English report](https://probing.you/PGE/v15.13/) · [Compare installment schedules](https://probing.you/PGE/v15.13/#tests13) · [Inspect the collection lists](https://probing.you/PGE/v15.13/#collector13)

[![Bua Yai’s draft and adjusted accounting groups share the same cumulative boundaries after July and August are combined. This cannot establish actual payment order.](./coverage.svg)](https://probing.you/PGE/v15.13/#tests13)

## What changed on 27 December 2026

**Both contract-price differences and both date-only filing identities remain unresolved.** Version 15.13 checks whether the earlier findings survive changes in accounting periods, quantity directions and the records used to identify bidders. The six DGA detail responses still match the retained copies. An arithmetic fit cannot establish an amendment, actual payment, financial loss or coordination.

| Question | What the new check establishes | Evidence still needed |
|---|---|---|
| Bua Yai | The selected July and August 2019 amounts combine to 36% of the award under the reconstruction. The draft has four consecutive installments totaling that share. | Signed schedules, journal lines, inspections, changes to quantities and original unit rates. |
| Ban Phue | Combining the April, July and August 2022 comparisons produces 46%, consistent with draft stages 6–9. The 26% comparison alone cannot identify a particular 8% stage. | Signed terms for retention, rounding, delivery order and actual payment dates. |
| Sa Kaeo | The selected name occurs in the collection register. Three unmatched recipients collected documents on the same day, including that name. | The results notification roster, confirmed quotation and matching filing or committee reference. |
| Toner | The same comparison leaves five unmatched names on the selected seller’s collection day. The date-only filing has no collection date. | Both individual result notices with annex 2/1, submission log and confirmed quotation. |

## Reconstruct the installment comparison

The amounts are office aggregates, some combined or derived. Office rows have no project key. The project numbers in [stage inputs](./v15.13/stage_inputs.csv) identify the comparison that uses each row. They were assigned for analysis. Source URLs and file hashes identify the reports. Opening and closing fields use magnitudes and a separate side. Debits and credits are magnitudes.

1. Compare [the draft schedules](./v15.13/drafts.csv) with [23 selected amounts](./v15.13/stage_blocks.csv) from 55 office rows. The Bua Yai series uses structures clearing and the [October construction debit, p. 3](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=3). Phimai uses investment credits from the same office.
2. For Ban Phue, start with the [August 2021 office debit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndmy/~edisp/uatucm432335.htm). The second amount is derived from the [October opening balances](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndm1/~edisp/uatucm435830.htm). The later comparisons use capital transfer credits, with the [September 2022 guarantee debit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=5) subtracted in that month. The model rounds the hypothetical 90% net to satang. Four alternative rounding or gross conventions fail this exact test.
3. Place each known difference intact in one group. Allow both in the same group. Require positive whole percentages of the award totaling 100. Each case has one placement under those restrictions. The known differences are inputs, so this is a consistency test. It cannot independently explain either price.
4. Compare cumulative shares. Separate groups miss four boundaries across three cases. Keeping only boundaries shared with the draft makes the grouped amounts consistent with draft order. Some comparisons skip months. Two Ban Phue entries use the same October report. See [stage order](./v15.13/stage_order.csv).

The note after draft clause 8 in Bua Yai and Phimai allows some out-of-order delivery except the last installment. We did not locate that note in Ban Phue’s draft HTML. An executed agreement and numbered acceptance records would establish the applicable terms and sequence. The [disbursement chart remainder](https://probing.you/PGE/v15.13/#administration) and [DGA minus e-GP difference](https://probing.you/PGE/v15.13/#stages) are different quantities.

## How specific is an exact fit?

The earlier model uses two reductions. A second model allows a decrease and an increase on two different lines, each capped at its estimated quantity. With whole units and estimate factors, Bua Yai has one match under the first rule and four additional matches under the second. Five labeled matches correspond to three distinct calculations because two items share a rate. Ban Phue has no whole-unit match under either rule. All combinations are hypothetical.

For each observed gap, vary only the target and keep the two-reduction rule fixed. Among 20,000 other amounts within one hundred baht of Bua Yai’s gap, 554 have a fit and 326 have exactly one. Holding the satang ending fixed and varying the baht part by up to 1,000 gives 62 fits among 2,000 amounts, eight with exactly one. The windows were chosen for sensitivity analysis. These counts are neither a probability estimate nor evidence about a particular line item.

[Whole-unit examples](./v15.13/whole_fits.csv) · [Direction checks](./v15.13/direction_checks.csv) · [Nearby amounts](./v15.13/nearby.csv) · [Estimate lines](./v15.13/estimate_lines.csv) · [Original quantity tests](./v15.13/quantity_tests.csv)

## Collection and submission are different events

The [five-project comparison](./v15.13/collector_checks.csv) covers 137 recipient rows, 17 filing rows and 15 filings with names. Fourteen named filings matched a recipient by exact displayed name and collection date. In one comparison with a group contract, the selected group label appeared in the filing table and its key appeared in the offers, yet that label had no exact collector match. No name matching rule can turn the remaining collectors into a verified set of bidders.

Use the [public e-GP search](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) to compare the collection, filing and contract entries. The [award-stage FAQ, p. 46](https://qsds.go.th/newaudit/wp-content/uploads/sites/70/2021/06/procurement.pdf#page=46) describes a results roster. Circular ว 189 of 29 March 2023 identifies individual results forms for later invitations. Those records could help establish participation. They still require a reference joining a particular receipt to an actual submission. The extract omits names, collection dates and supplier keys.

## Reproduce the checks

Keep all 35 CSVs and [check_snapshot.py](./v15.13/check_snapshot.py) together. Python 3.10 or later runs the checks offline. The first command includes the schedule search and whole-unit checks. The second includes finer quantity grids, all new sensitivity panels and the earlier exhaustive offset search.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

[File hashes](./v15.13/SHA256SUMS.txt) · [Price stages](./v15.13/stage_check.csv) · [Row order](./v15.13/row_order.csv) · [Monthly indices](./v15.13/k_months.csv) · [Formulas](./v15.13/k_rules.csv) · [Ranges](./v15.13/k_ranges.csv)

[Printed reports](./v15.13/report_check.csv) · [Filing controls](./v15.13/row_checks.csv) · [Progress charts](./v15.13/progress.csv) · [Office traces](./v15.13/office_trace.csv) · [Attachments](./v15.13/attachment_checks.csv) · [Offset limits](./v15.13/offset_limits.csv) · [Account changes](./v15.13/account_checks.csv) · [Monthly observations](./v15.13/office_periods.csv)

[Benchmark](./v15.13/benchmark.csv) · [Details](./v15.13/verified.csv) · [Decisions](./v15.13/recovery.csv) · [Coded filings](./v15.13/bids.csv) · [Disputes](./v15.13/conflicts.csv) · [Context](./v15.13/context.csv) · [List gaps](./v15.13/gaps.csv) · [Register](./v15.13/registers.csv) · [Annual comparison](./v15.13/annual.csv) · [Agreements](./v15.13/agreements.csv) · [Four open cases](./v15.13/followup.csv) · [Archive comparison](./v15.13/field_audit.csv)

The 28 earlier tables are unchanged. Recomputing these checks establishes internal consistency. Source authentication requires the underlying records.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/) · [15.12](./v15.12/) · [15.13](./v15.13/)
