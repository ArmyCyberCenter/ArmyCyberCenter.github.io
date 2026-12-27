# PGE · Public procurement records

[Open the Thai and English report](https://probing.you/PGE/v15.14/) · [Trace a filing](https://probing.you/PGE/v15.14/#archive14) · [Compare contracts](https://probing.you/PGE/v15.14/#compare14) · [Inspect installment schedules](https://probing.you/PGE/v15.14/#tests13)

[![Each column follows a Sa Kaeo filer. The first archived name matches the seller, with no linked printed offer.](./coverage.svg)](https://probing.you/PGE/v15.14/#archive14)

## What changed on 27 December 2026

The [ACT project archive](https://opendata.actai.co/dataset/ds_001_002) supplies a name for each of the eight Sa Kaeo filings. Row 1 matches the selected seller in the archived contract and the first name on the qualification list. The other seven names match seven printed offers, five with a matching identifier and two by displayed name alone. Repeated exports of the same filings count once.

This recovers the historical list. The first row in the reviewed public filing view shows only a date. A shared receipt reference is still needed to authenticate that particular row. No offer price is assigned to it. Collection, filing, qualification, a printed offer and a signed contract are separate events.

For the toner purchase, one of two names remains unknown. An exact project search across all 5,130 files in the listed ACT filing archive found no match. The folder labelled 2023 contains just nine filing rows, with dates from earlier years. The absence of this project from the files tells us nothing about whether a firm filed. Both cases still need the original filing log and confirmed quotation linked by receipt reference.

[Row map](./v15.14/archived_slots.csv) · [Roles and duplicates](./v15.14/archived_roles.csv) · [Search coverage](./v15.14/archive_coverage.csv) · [Filings](https://opendata.actai.co/dataset/ds_001_007) · [Qualification](https://opendata.actai.co/dataset/ds_001_005) · [Collection](https://opendata.actai.co/dataset/ds_001_004)

## Additional archive checks · 27 December 2026

An expanded search for the toner project returned no matching project key in three ACT Open Data collections. The last column is a check on another project that appears in all three collections.

| Archive | CSV files checked | Toner rows | Ban Phue rows |
|---|---:|---:|---:|
| [Filings](https://opendata.actai.co/dataset/ds_001_007) | 5,130 | 0 | 2 |
| [Qualification](https://opendata.actai.co/dataset/ds_001_005) | 5,024 | 0 | 2 |
| [Offers](https://opendata.actai.co/dataset/ds_001_003) | 4,913 | 0 | 3 |

All 15,067 CSVs in the three inventories were checked, reusing verified results for unchanged object generations. The filing row includes the earlier 5,130 files. To repeat the search, compare the full document_id as text against the public project number across all folders. Count raw rows separately for each collection. The counts cannot be summed to obtain a number of bidders. Ban Phue has three names in its embedded filing list, while its separate filing export contains two rows with neither names nor company keys. Missing rows cannot rule out a submission.

### What would resolve the remaining questions?

The [Comptroller General’s Department service catalogue](https://process5.gprocurement.go.th/egp-ogpc01-web/service-catalog/webservice-list) documents how the fields are organized. The examples describe the format. They supply no new project records.

* **Filings.** The EGPAPI204 example on pages 18–19 has two tenderers and one bidding entry. Row position cannot identify who submitted a particular offer. A confirmed quotation and a successful filing need a shared receipt reference or an explicit cross-reference from the records custodian.
* **Contracts.** EGPAPI303 pages 15–16 and 28–29 show old and new amounts under an amendment identifier. Match both the contract control and improveId before comparing valueType O and N. Verify the reason and effective date against the signed instrument. Keep delivery, acceptance and payment separate.

This follow-up leaves the published version tables and previous counts unchanged. The offline snapshot verifier checks the release tables. A fresh archive search requires the source files.

## Where the contract amounts diverge

Contract control number, local reference, signing date and seller identifier agree between the archived contract detail and section 7 of the printed e-GP report in four comparisons. The Phimai and Sa Kaeo amounts agree across the compared fields.

* **Bua Yai.** One archived project record contains both totals. Its summary matches DGA. The contract detail inside the same record matches the lower printed figure. The detail has no retrieval date.
* **Ban Phue.** The archived detail matches DGA to the satang. The retrieval date was 4 April 2022 in Thailand. The printed report shows completed delivery and a lower figure. The summary is 35 satang above the archived detail. That difference is separate from the gap between DGA and print.

The comparison locates two field differences. It cannot establish the cause, authorization, payment or effective date of a change. Some feeds share upstream records. Signed instruments, the change history and acceptance documents would resolve questions the exports leave open. The comparison supports no inference of loss, coordination or wrongdoing.

[Field amounts in satang](./v15.14/contract_fields.csv) · [Source file manifest](./v15.14/source_files.csv) · [Combined archive](https://opendata.actai.co/dataset/ds_001_001) · [Awards](https://opendata.actai.co/dataset/ds_001_006)

## How much can a numerical match tell us?

We recalculated totals using selected office entries, draft percentages and the award. The computation excludes both contract totals as inputs. The entries were chosen with the targets already known, so this is a retrospective check.

All six Bua Yai patterns reproduce the printed amount because the selected debits already sum to it. For Ban Phue, two gross totals one satang apart can produce the same rounded net. Checking the October opening balance leaves one total, but the calculation already uses part of that information. The opening balance supplies no independent confirmation. Under the fewest-reductions assumption and the opening check, applying only the first modeled reduction reproduces each DGA amount. Neither the model nor the office accounts identify a particular payment.

[Candidate values](./v15.14/candidate_prices.csv) · [Opening balances](./v15.14/opening_pairs.csv) · [Drafts](./v15.14/drafts.csv) · [Estimate lines](./v15.14/estimate_lines.csv) · [Quantity checks](./v15.14/quantity_tests.csv)

[Schedule inputs](./v15.14/stage_inputs.csv) · [Groups](./v15.14/stage_blocks.csv) · [Order](./v15.14/stage_order.csv) · [Direction](./v15.14/direction_checks.csv) · [Whole units](./v15.14/whole_fits.csv) · [Nearby amounts](./v15.14/nearby.csv) · [Collection controls](./v15.14/collector_checks.csv)


## Reproduce the checks

Keep all 42 CSVs and [check_snapshot.py](./v15.14/check_snapshot.py) together. Python 3.10 or later runs the checks offline. The first command includes the schedule search and whole-unit checks. The second includes finer quantity grids, the sensitivity panels and the earlier exhaustive offset search.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

[File hashes](./v15.14/SHA256SUMS.txt) · [Price stages](./v15.14/stage_check.csv) · [Row order](./v15.14/row_order.csv) · [Monthly indices](./v15.14/k_months.csv) · [Formulas](./v15.14/k_rules.csv) · [Ranges](./v15.14/k_ranges.csv)

[Printed reports](./v15.14/report_check.csv) · [Filing controls](./v15.14/row_checks.csv) · [Progress charts](./v15.14/progress.csv) · [Office traces](./v15.14/office_trace.csv) · [Attachments](./v15.14/attachment_checks.csv) · [Offset limits](./v15.14/offset_limits.csv) · [Account changes](./v15.14/account_checks.csv) · [Monthly observations](./v15.14/office_periods.csv)

[Benchmark](./v15.14/benchmark.csv) · [Details](./v15.14/verified.csv) · [Decisions](./v15.14/recovery.csv) · [Coded filings](./v15.14/bids.csv) · [Disputes](./v15.14/conflicts.csv) · [Context](./v15.14/context.csv) · [List gaps](./v15.14/gaps.csv) · [Register](./v15.14/registers.csv) · [Annual comparison](./v15.14/annual.csv) · [Agreements](./v15.14/agreements.csv) · [Four open cases](./v15.14/followup.csv) · [Archive comparison](./v15.14/field_audit.csv)

The 35 earlier tables are unchanged. Recomputing these checks establishes internal consistency. Source authentication requires the underlying records.


For a separate source check, place the 20 ACT files named in the manifest in one directory named ACT. Run `python3 check_snapshot.py --act-dir ACT` from the version folder. The verifier checks file hashes before reading the archived records. Record numbers start at one after the header. Keep source downloads private. This optional check covers the selected archive files only. It cannot verify a native receipt or reproduce the full search for an absent project.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/) · [15.12](./v15.12/) · [15.13](./v15.13/) · [15.14](./v15.14/)
