# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.47/) · [Compare price stages](https://probing.you/PGE/v15.47/#review47) · [Change the denominator](https://probing.you/PGE/v15.47/#accounts47) · [Read the filing terms](https://probing.you/PGE/v15.47/#records47)

## What changed in v15.47 · Evidence through 30 December 2026

**Seven of 87 construction projects cross 15% under one calculation but fall below it under another.** Bua Yai is among them. The comparison helps identify which price-calculation records to look for. It cannot establish whether notice was required or given.

[![The effect of changing the denominator on two construction comparisons](./coverage.svg)](https://probing.you/PGE/v15.47/#accounts47)

### Two differences between three amounts

Amounts are in baht. The announced award, the public spending service and the printed contract summary are separate observations. Subtraction does not establish when either amount changed, what was paid or why.

| Project | Award | Spending service | Printed summary | Award less service | Service less summary |
|---|---:|---:|---:|---:|---:|
| Bua Yai | 10,136,000.00 | 9,881,330.00 | 9,795,403.17 | 254,670.00 | 85,926.83 |
| Ban Phue | 14,195,000.00 | 14,165,499.65 | 13,590,885.93 | 29,500.35 | 574,613.72 |
| Phimai comparison | 6,488,000.00 | 6,332,481.00 | 6,332,481.00 | 155,519.00 | 0.00 |

**Bua Yai.** Two drainage lines can reproduce 85,926.83 under one set of assumptions. Using their full listed quantities, rates and factor gives just 319,064.76, leaving 21,532.07 of the larger award-to-summary difference uncovered. These two particular lines cannot explain both differences under that model.

**Ban Phue.** The [budget meeting summary, page 10](https://web.parliament.go.th/assets/portals/88/filenewspar/88_634_file.pdf#page=10) identifies the office project for further consideration. In the [committee reduction schedule, page 52](https://web.parliament.go.th/assets/portals/88/files/งบเล่ม3-64.pdf#page=52), Nan accounts for the full 4,209,300 cut in the office construction category. Subtracting Nan from the category leaves 13,626,700 before and after, equal to the Ban Phue line in the [budget books](./v15.47/book_lines37.csv). That schedule supplies no remaining cut to allocate here. It cannot resolve a later contract change.

The [joint test](./v15.47/cases47.csv) reduces the same two variable [estimate lines](./v15.47/estimate_lines.csv) at each step. Each reduction is positive. Steps are 0.01 unit except for whole counted items. Apply each listed rate and factor and round each line half up to one satang. Cap total reductions at each original quantity. This leaves 3,834 labelled combinations across 12 Bua Yai line pairs and 40 across three Ban Phue pairs. Counting two equally priced Bua Yai lines as interchangeable would halve its result. The [estimate guidance, page 75](https://qsds.go.th/newaudit/wp-content/uploads/sites/70/2021/06/procurement.pdf#page=75) helps explain why a signed bill of quantities, agreed rates, dated measurements and amendments are still needed.

### Why the denominator matters

The [historical calculation example, printed page 42](https://network.doh.go.th/km-web/storage/km/articles/EK1101030007-02-01.pdf#page=44) uses the recommended offer as the denominator. We substitute the announced award as a search aid. Compare the absolute difference between that amount and the reference estimate to 15% of the award. Repeat with 15% of the reference estimate. The calculations use exact integer amounts before display rounding. A published award cannot certify the recommendation price.

| Denominator | Bua Yai | Ban Phue | Phimai | At least 15% |
|---|---:|---:|---:|---:|
| Announced award | 16.4789% | 19.7605% | 19.1261% | 49 of 87 |
| Reference estimate | 14.1475% | 16.5000% | 16.0553% | 42 of 87 |

We refreshed [274 official project responses](./v15.47/lookup47.csv) for the retained opening registers. Of 88 works projects, 87 had a single contract line. The remaining projects are outside this comparison. One separate goods project includes a joint total of 36,170,000 alongside components of 21,702,000 and 14,468,000. A blind sum counts the same amount twice. The checker verifies both the gross rows and the project amount against the earlier [line classifications](./v15.47/service_contracts.csv).

Of the 87, 42 meet both screens, seven meet only the award-based screen and 38 meet neither. All seven are in the electronic bidding subset. Excluding the examples leaves six switches in 83 observations. The sample is selected and the tests are descriptive. Other thresholds are sensitivity checks. No compliance assessment is made.

[Stage inputs](./v15.47/pathways47.csv) · [Paired comparisons](./v15.47/switch47.csv) · [Seven thresholds](./v15.47/levels47.csv) · [31 unchanged rechecks](./v15.47/case_watch47.csv)

### The two missing receipts

**Sa Kaeo.** Filing on 2019-09-06 was 25 days before the invitation cutoff in [circular 452, page 3](https://dps.wu.ac.th/wp-content/uploads/2019/11/452.pdf#page=3). The reference to a cost schedule appears under a different item number in the retained terms. Read the actual text and keep the quotation distinct from the schedule. The opening minimum and lowest visible offer differ by 71,400.00.

**Toner.** Both retained versions show two paragraphs in clause 6.8. Circular 56 describes an added paragraph and an earlier-publication exception. Its effective date of 2023-02-01 differs from the later system transition. The 2,450.00 price difference alone establishes neither eligibility nor application of a preference. The complete version history and original confirmation are still needed.

[13 source records](./v15.47/filing_sources47.csv) · [18 observations](./v15.47/filing_evidence47.csv) · [18 documentary tests](./v15.47/filing_tests47.csv)

All four questions remain open. Neither a missing receipt nor a difference in the reported prices establishes collusion, misconduct or financial loss.

## What changed in v15.46 · Previous release

[Version 15.46](./v15.46/) reconciled 31 repeated Excise project groups. Its archive-level calculation and the separate service-line checks above concern different records and fields.


## Scope and reproduction

In the [wider historical Excise sample](./v15.47/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 347 tables from v15.46 are unchanged. Fields ending in `_satang` use integer satang. Keep all 356 CSVs, the [verification script](./v15.47/check_snapshot.py) and the [hash list](./v15.47/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.47/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.47/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Source checks and examples

[lookup47](./v15.47/lookup47.csv) · [cases47](./v15.47/cases47.csv) · [case watch47](./v15.47/case_watch47.csv)

### Price stages and thresholds

[pathways47](./v15.47/pathways47.csv) · [switch47](./v15.47/switch47.csv) · [levels47](./v15.47/levels47.csv)

### Filing terms and observations

[filing sources47](./v15.47/filing_sources47.csv) · [filing evidence47](./v15.47/filing_evidence47.csv) · [filing tests47](./v15.47/filing_tests47.csv)

### Price comparisons

[amount parts46](./v15.47/amount_parts46.csv) · [checks46](./v15.47/checks46.csv) · [case watch46](./v15.47/case_watch46.csv)

### Checks by project and collection

[bins46](./v15.47/bins46.csv) · [omission46](./v15.47/omission46.csv) · [residual46](./v15.47/residual46.csv)

### Opening procedure

[filing sources46](./v15.47/filing_sources46.csv) · [filing evidence46](./v15.47/filing_evidence46.csv) · [filing tests46](./v15.47/filing_tests46.csv)

### Annual collections and case comparisons

[inventory45](./v15.47/inventory45.csv) · [years45](./v15.47/years45.csv) · [cases45](./v15.47/cases45.csv)

### Expanded control searches

[candidates45](./v15.47/candidates45.csv) · [comparison45](./v15.47/comparison45.csv) · [case watch45](./v15.47/case_watch45.csv)

### Document clocks and receipt checks

[filing sources45](./v15.47/filing_sources45.csv) · [filing evidence45](./v15.47/filing_evidence45.csv) · [filing tests45](./v15.47/filing_tests45.csv)

### Reference checks and controls

[reference files44](./v15.47/reference_files44.csv) · [reference rows44](./v15.47/reference_rows44.csv) · [reference counts44](./v15.47/reference_counts44.csv)

### Historic comparisons and missing reports

[case refs44](./v15.47/case_refs44.csv) · [bounds44](./v15.47/bounds44.csv) · [case watch44](./v15.47/case_watch44.csv)

### Filing and notice evidence

[filing sources44](./v15.47/filing_sources44.csv) · [filing evidence44](./v15.47/filing_evidence44.csv) · [filing tests44](./v15.47/filing_tests44.csv)

### Changed prices and selection

[change sources42](./v15.47/change_sources42.csv) · [linkage42](./v15.47/linkage42.csv) · [change counts42](./v15.47/change_counts42.csv)

### Amounts and response checks

[case prices42](./v15.47/case_prices42.csv) · [case checks42](./v15.47/case_checks42.csv) · [case watch42](./v15.47/case_watch42.csv)

### Opening and award evidence

[filing sources42](./v15.47/filing_sources42.csv) · [filing evidence42](./v15.47/filing_evidence42.csv) · [filing tests42](./v15.47/filing_tests42.csv)

### Archive coverage and recorded changes

[archive files41](./v15.47/archive_files41.csv) · [archive scope41](./v15.47/archive_scope41.csv) · [changes41](./v15.47/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.47/agreement41.csv) · [framework41](./v15.47/framework41.csv) · [case watch41](./v15.47/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.47/filing_sources41.csv) · [filing evidence41](./v15.47/filing_evidence41.csv) · [filing tests41](./v15.47/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.47/archive_files40.csv) · [archive flow40](./v15.47/archive_flow40.csv) · [precision40](./v15.47/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.47/agreement40.csv) · [timing40](./v15.47/timing40.csv) · [case watch40](./v15.47/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.47/filing_sources40.csv) · [filing evidence40](./v15.47/filing_evidence40.csv) · [filing tests40](./v15.47/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.47/survey_sources39.csv) · [survey pages39](./v15.47/survey_pages39.csv) · [survey prices39](./v15.47/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.47/survey_reports39.csv) · [survey checks39](./v15.47/survey_checks39.csv) · [case watch39](./v15.47/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.47/filing_sources39.csv) · [filing evidence39](./v15.47/filing_evidence39.csv) · [filing tests39](./v15.47/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.47/contract_sources38.csv) · [contract prices38](./v15.47/contract_prices38.csv) · [offer check38](./v15.47/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.47/revised_checks38.csv) · [bridge checks38](./v15.47/bridge_checks38.csv) · [case watch38](./v15.47/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.47/filing_sources38.csv) · [filing evidence38](./v15.47/filing_evidence38.csv) · [filing tests38](./v15.47/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.47/book_sources37.csv) · [book lines37](./v15.47/book_lines37.csv) · [book checks37](./v15.47/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.47/budget_paths37.csv) · [price checks37](./v15.47/price_checks37.csv) · [case watch37](./v15.47/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.47/filing_sources37.csv) · [filing evidence37](./v15.47/filing_evidence37.csv) · [filing tests37](./v15.47/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.47/finance_sources36.csv) · [transfer items36](./v15.47/transfer_items36.csv) · [transfer checks36](./v15.47/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.47/deposits36.csv) · [funding tests36](./v15.47/funding_tests36.csv) · [case watch36](./v15.47/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.47/filing_sources36.csv) · [filing evidence36](./v15.47/filing_evidence36.csv) · [filing tests36](./v15.47/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.47/plan_sources35.csv) · [plan lines35](./v15.47/plan_lines35.csv) · [plan totals35](./v15.47/plan_totals35.csv) · [plan bridge35](./v15.47/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.47/filing_guides35.csv) · [filing events35](./v15.47/filing_events35.csv) · [filing tests35](./v15.47/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.47/price_fields35.csv) · [case watch35](./v15.47/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.47/korat_sources34.csv) · [korat assets34](./v15.47/korat_assets34.csv) · [korat months34](./v15.47/korat_months34.csv) · [korat transfer34](./v15.47/korat_transfer34.csv)

[korat splits34](./v15.47/korat_splits34.csv) · [korat timing34](./v15.47/korat_timing34.csv) · [korat delays34](./v15.47/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.47/amount_depreciation34.csv) · [amount sources34](./v15.47/amount_sources34.csv) · [amount timing34](./v15.47/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.47/filing_cases34.csv) · [filing examples34](./v15.47/filing_examples34.csv) · [filing counts34](./v15.47/filing_counts34.csv) · [filing sources34](./v15.47/filing_sources34.csv)

[case watch34](./v15.47/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.47/korat_services33.csv) · [service sets33](./v15.47/service_sets33.csv) · [joint sets33](./v15.47/joint_sets33.csv) · [korat groups33](./v15.47/korat_groups33.csv)

[korat contracts33](./v15.47/korat_contracts33.csv) · [korat sources33](./v15.47/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.47/amount_contracts33.csv) · [amount assets33](./v15.47/amount_assets33.csv) · [amount sources33](./v15.47/amount_sources33.csv) · [amount tests33](./v15.47/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.47/filing_sources33.csv) · [filing forms33](./v15.47/filing_forms33.csv) · [filing lookup33](./v15.47/filing_lookup33.csv) · [filing controls33](./v15.47/filing_controls33.csv)

[case sources33](./v15.47/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.47/amount_sources32.csv) · [amount contracts32](./v15.47/amount_contracts32.csv) · [amount ledger32](./v15.47/amount_ledger32.csv) · [amount tests32](./v15.47/amount_tests32.csv)

[equipment sets32](./v15.47/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.47/filing_panels32.csv) · [filing repeats32](./v15.47/filing_repeats32.csv) · [filing groups32](./v15.47/filing_groups32.csv) · [filing sources32](./v15.47/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.47/order_links32.csv) · [method counts32](./v15.47/method_counts32.csv) · [buyer sources32](./v15.47/buyer_sources32.csv) · [offer rows32](./v15.47/offer_rows32.csv)

[portal lines32](./v15.47/portal_lines32.csv) · [portal files32](./v15.47/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.47/calendar31.csv) · [sheets31](./v15.47/sheets31.csv) · [repeats31](./v15.47/repeats31.csv) · [april31](./v15.47/april31.csv)

[monthly sources31](./v15.47/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.47/filing_types31.csv) · [filing links31](./v15.47/filing_links31.csv) · [filing sources31](./v15.47/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.47/amount_sources31.csv) · [amount tests31](./v15.47/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.47/offer_checks30.csv) · [offer rows30](./v15.47/offer_rows30.csv) · [award notes30](./v15.47/award_notes30.csv) · [buyer files30](./v15.47/buyer_files30.csv)

[matched orders30](./v15.47/matched_orders30.csv) · [comparison tests30](./v15.47/comparison_tests30.csv) · [contract lines30](./v15.47/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.47/filing_tests30.csv) · [filing evidence30](./v15.47/filing_evidence30.csv) · [filing sources30](./v15.47/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.47/source_lines30.csv) · [posting tests30](./v15.47/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.47/security_sources29.csv) · [security bridge29](./v15.47/security_bridge29.csv) · [guarantee cohorts29](./v15.47/guarantee_cohorts29.csv) · [fine controls29](./v15.47/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.47/filing_tests29.csv) · [filing examples29](./v15.47/filing_examples29.csv) · [filing cells29](./v15.47/filing_cells29.csv) · [document views29](./v15.47/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.47/order_chain29.csv) · [reference totals29](./v15.47/reference_totals29.csv) · [prior orders29](./v15.47/prior_orders29.csv) · [ebid terms29](./v15.47/ebid_terms29.csv)

[tender objects29](./v15.47/tender_objects29.csv) · [buyer files29](./v15.47/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.47/buyer_files28.csv) · [buyer scope28](./v15.47/buyer_scope28.csv) · [service terms28](./v15.47/service_terms28.csv) · [price steps28](./v15.47/price_steps28.csv)

[reference tests28](./v15.47/reference_tests28.csv) · [order review28](./v15.47/order_review28.csv) · [offer rows28](./v15.47/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.47/filing_fields28.csv) · [filing shapes28](./v15.47/filing_shapes28.csv) · [filing tests28](./v15.47/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.47/carryover28.csv) · [fine limits28](./v15.47/fine_limits28.csv) · [later entries28](./v15.47/later_entries28.csv) · [release limits28](./v15.47/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.47/filing_files27.csv) · [filing groups27](./v15.47/filing_groups27.csv) · [filing pairs27](./v15.47/filing_pairs27.csv) · [filing matches27](./v15.47/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.47/price_intervals.csv) · [deduction tests](./v15.47/deduction_tests.csv) · [deduction windows](./v15.47/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.47/basis_sources.csv) · [service basis](./v15.47/service_basis.csv) · [selection months](./v15.47/selection_months.csv) · [selection rows](./v15.47/selection_rows.csv)

[selection checks](./v15.47/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.47/filing_controls26.csv) · [filing views](./v15.47/filing_views.csv) · [filing alignment](./v15.47/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.47/posting_limits.csv) · [posting offsets](./v15.47/posting_offsets.csv) · [posting windows](./v15.47/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.47/monthly_crosswalk.csv) · [monthly pool](./v15.47/monthly_pool.csv) · [order sources](./v15.47/order_sources.csv) · [project checks](./v15.47/project_checks.csv)

[candidate checks](./v15.47/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.47/filing_replay.csv) · [filing bounds](./v15.47/filing_bounds.csv) · [filing sources](./v15.47/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.47/clearing_inputs.csv) · [clearing flows](./v15.47/clearing_flows.csv) · [paired balances](./v15.47/paired_balances.csv) · [paired paths](./v15.47/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.47/award_rows.csv) · [document times](./v15.47/document_times.csv) · [link review](./v15.47/link_review.csv) · [archive checks](./v15.47/archive_checks.csv)

[date audit](./v15.47/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.47/opening_floor.csv) · [mask tests](./v15.47/mask_tests.csv) · [mask cases](./v15.47/mask_cases.csv) · [filing guides](./v15.47/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.47/line_tests.csv) · [line matches](./v15.47/line_matches.csv) · [opening tests](./v15.47/opening_tests.csv) · [opening matches](./v15.47/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.47/date_checks.csv) · [outage index](./v15.47/outage_index.csv) · [source clocks](./v15.47/source_clocks.csv) · [package clocks](./v15.47/package_clocks.csv)

[transition sources](./v15.47/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.47/instruments.csv) · [excise notices](./v15.47/excise_notices.csv) · [calendar windows](./v15.47/calendar_windows.csv) · [event routes](./v15.47/event_routes.csv)

[comparison sets](./v15.47/comparison_sets.csv) · [goods manual](./v15.47/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.47/benchmark.csv) · [verified](./v15.47/verified.csv) · [recovery](./v15.47/recovery.csv) · [bids](./v15.47/bids.csv)

[gaps](./v15.47/gaps.csv) · [conflicts](./v15.47/conflicts.csv) · [context](./v15.47/context.csv) · [registers](./v15.47/registers.csv)

[annual](./v15.47/annual.csv) · [agreements](./v15.47/agreements.csv) · [followup](./v15.47/followup.csv) · [field audit](./v15.47/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.47/overlap_inputs.csv) · [overlap checks](./v15.47/overlap_checks.csv) · [overlap stress](./v15.47/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.47/report_check.csv) · [row checks](./v15.47/row_checks.csv) · [row order](./v15.47/row_order.csv) · [collector checks](./v15.47/collector_checks.csv)

[position checks](./v15.47/position_checks.csv) · [hidden prices](./v15.47/hidden_prices.csv) · [filing controls](./v15.47/filing_controls.csv) · [archived roles](./v15.47/archived_roles.csv)

[archived slots](./v15.47/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.47/source_files.csv) · [source parts](./v15.47/source_parts.csv) · [archive coverage](./v15.47/archive_coverage.csv) · [source checks](./v15.47/source_checks.csv)

[document checks](./v15.47/document_checks.csv) · [attachment checks](./v15.47/attachment_checks.csv) · [search refresh](./v15.47/search_refresh.csv) · [case refresh](./v15.47/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.47/service_contracts.csv) · [service returns](./v15.47/service_returns.csv) · [service sample](./v15.47/service_sample.csv) · [annual lines](./v15.47/annual_lines.csv)

[annual parts](./v15.47/annual_parts.csv) · [agency scan](./v15.47/agency_scan.csv) · [agency parts](./v15.47/agency_parts.csv) · [fiscal review](./v15.47/fiscal_review.csv)

[construction files](./v15.47/construction_files.csv) · [cost bids](./v15.47/cost_bids.csv) · [contract fields](./v15.47/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.47/buyer_review.csv) · [buyer pairs](./v15.47/buyer_pairs.csv) · [buyer sources](./v15.47/buyer_sources.csv) · [selection log](./v15.47/selection_log.csv)

[selection controls](./v15.47/selection_controls.csv) · [pair candidates](./v15.47/pair_candidates.csv) · [key checks](./v15.47/key_checks.csv) · [year window](./v15.47/year_window.csv)

[window controls](./v15.47/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.47/date_fields.csv) · [date pairs](./v15.47/date_pairs.csv) · [date rules](./v15.47/date_rules.csv) · [form timing](./v15.47/form_timing.csv)

[legal forms](./v15.47/legal_forms.csv) · [display groups](./v15.47/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.47/monthly_reading.csv) · [schedule index](./v15.47/schedule_index.csv) · [progress](./v15.47/progress.csv) · [drafts](./v15.47/drafts.csv)

[stage check](./v15.47/stage_check.csv) · [stage inputs](./v15.47/stage_inputs.csv) · [stage blocks](./v15.47/stage_blocks.csv) · [stage order](./v15.47/stage_order.csv)

[direction checks](./v15.47/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.47/survey_lines.csv) · [price models](./v15.47/price_models.csv) · [estimate lines](./v15.47/estimate_lines.csv) · [quantity tests](./v15.47/quantity_tests.csv)

[whole fits](./v15.47/whole_fits.csv) · [nearby](./v15.47/nearby.csv) · [k rules](./v15.47/k_rules.csv) · [k months](./v15.47/k_months.csv)

[k ranges](./v15.47/k_ranges.csv) · [candidate prices](./v15.47/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.47/office_periods.csv) · [office refresh](./v15.47/office_refresh.csv) · [office trace](./v15.47/office_trace.csv) · [office choices](./v15.47/office_choices.csv)

[office stocks](./v15.47/office_stocks.csv) · [account checks](./v15.47/account_checks.csv) · [offset limits](./v15.47/offset_limits.csv) · [opening pairs](./v15.47/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.47/stock_paths.csv) · [credit share](./v15.47/credit_share.csv) · [boundary tests](./v15.47/boundary_tests.csv) · [boundary paths](./v15.47/boundary_paths.csv)

[timing checks](./v15.47/timing_checks.csv) · [amount stocks](./v15.47/amount_stocks.csv) · [amount timing](./v15.47/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.47/amount_replay.csv) · [amount bounds](./v15.47/amount_bounds.csv) · [amount relaxation](./v15.47/amount_relaxation.csv) · [amount omissions](./v15.47/amount_omissions.csv)

[amount subsets](./v15.47/amount_subsets.csv) · [amount choices](./v15.47/amount_choices.csv) · [amount witnesses](./v15.47/amount_witnesses.csv)
