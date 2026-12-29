# PGE · Public procurement records

[Thai and English update](https://probing.you/PGE/v15.43/) · [Full interactive evidence and original tables](https://probing.you/PGE/v15.42/)

## What changed in v15.43 · 30 December 2026

**Only three of 49 missing summaries can change the difference in match counts.** In 29 matched summaries, ACT has 29 exact matches and DGA has five. Of the remaining 49 projects, both services give identical prices on 46. Any one common summary adds the same number of matches to both there. Each of the other three can move the difference by one in either direction or leave it unchanged. The possible final ACT minus DGA count ranges from 21 to 27 among these 78 selected projects.

This is an arithmetic bound under a common project, stage and price definition. It is not a test of source accuracy. The summaries were located via ACT. The study selects projects already known to have changed prices and cannot establish amendments in other cases.

[Feasible count pairs](./v15.43/bounds.csv) · [31 unchanged public records](./v15.43/refresh.csv) · [Input flags](./v15.42/linkage42.csv)

All four historical questions remain open. The signed schedules and change histories are missing for Bua Yai and Ban Phue. Sa Kaeo and toner still require confirmed receipt and price links. No financial loss or misconduct is established.

[Thai and English report](https://probing.you/PGE/v15.42/) · [Two open amounts](https://probing.you/PGE/v15.42/#review42) · [Compare coverage](https://probing.you/PGE/v15.42/#accounts42) · [Opening prices](https://probing.you/PGE/v15.42/#records42)

## What changed in v15.42 · Evidence through 30 December 2026

**The two services disagree much more often in the group with an available, matched summary.** A review confined to those documents would miss most of the agreements between the services. The four historical questions remain open.

[![DGA and ACT prices differ in 24 of 29 projects with matched summaries and 3 of 49 without them.](./coverage.svg)](https://probing.you/PGE/v15.42/#accounts42)

### How the comparison was constructed

The [ACT catalogue](https://opendata.actai.co/dataset/ds_001_001) distinguishes construction transparency records (CoST) from the procurement records. From the previous review’s 93 projects with different earlier and revised prices, 86 had one contract and one change entry. We checked all 86 against the public [DGA service](https://govspending.data.go.th/) and ACT.

Additional fiscal-year searches recovered eight DGA results beyond the initial 75. Three projects still lacked usable service records. Two failed the contract reference check and three more failed the supplier key check. The remaining 78 matched on the applicable project and contract references, signing day in Thailand and supplier key across services. Amounts were compared to the satang without rounding. The [linkage table](./v15.42/linkage42.csv) distinguishes exclusions from missing reports.

| Among the 78 projects | Projects | Services differ | DGA earlier and ACT revised |
| --- | ---: | ---: | ---: |
| Matched e-GP summary | 29 | 24 (82.76%) | 20 |
| No comparable summary | 49 | 3 (6.12%) | 0 |
| Combined | 78 | 27 (34.62%) | 20 |

Matching a summary required the supplier, contract reference, control number and date. In the second group the index had no summary entry for 48 projects. One listed attachment was unavailable. Absence here does not establish absence from the original procurement system.

DGA matched the earlier price in 61 projects and the revised price in 11. ACT matched the earlier price in 39 and the revised price in 33. Each service had six values matching neither price. Two ACT results missed the closest price by one satang. Of the 51 service agreements, 39 were at the earlier price, ten at the revised price and two at neither.

All 29 matched reports agreed with ACT. Only five agreed with DGA. These reports were found through ACT and may share its source data. This does not establish which source is correct for an unmatched record. Setting aside both previous examples leaves 26 disagreements in 76 cases. Restricting to the first fiscal-year lookup gives 23 in 70. These are selected records across agencies with known price changes. They cannot estimate an agency-wide rate or prove that a particular contract changed.

[All 21 comparisons](./v15.42/change_counts42.csv) · [Source locators and hashes](./v15.42/change_sources42.csv) · [Earlier file selection](./v15.42/archive_scope41.csv)

### What the original reports establish

Amounts below are in baht. The [case table](./v15.42/case_prices42.csv) keeps the bid, award and agreement stages separate.

* **Ban Phue**. The DGA figure exceeds print by 574,613.72. The [2022 report](https://webdev.excise.go.th/annual-reports/2022/files/extfile/DownloadURL.pdf#page=159) and [2023 report](https://webdev.excise.go.th/annual-reports/2023/files/extfile/DownloadURL.pdf#page=163) repeat a named reduction of 35,814.07. Counting it once against this difference would leave 538,799.65. A signed link to these amounts is still missing.
* **Bua Yai**. The [2019 report](https://webdev.excise.go.th/annual-reports/2019/Resource/eBook/files/extfile/DownloadURL.pdf#page=90) names the office. It does not explain the difference of 85,926.83. Both construction questions require original schedules, dated amendments and final settlement records.
* **Sa Kaeo**. Eight filings and seven visible price rows leave a gap of 71,400 between the lowest visible offer and the award.
* **Toner**. Two filings and one visible price row leave a difference of 2,450 on the same basis.

Both awards equal the recorded opening minimum. Neither link to an unnamed bidder is verified. The [highways reply](https://qsds.go.th/newaudit/wp-content/uploads/sites/70/2021/06/16101.pdf#page=2) and [municipal works reply](https://www.phraelocal.go.th/uploader/vt1397.4%5B62%5D.pdf#page=5) concern other proceedings. They support separating a confirmed quotation from a later cost schedule. Neither establishes a new bidding round in these projects. Test for a separate invitation, timestamp and disposition before interpreting revised prices. A published budget need not equal the approved limit.

[Case checks](./v15.42/case_checks42.csv) · [31 unchanged sources](./v15.42/case_watch42.csv) · [Tender sources](./v15.42/filing_sources42.csv) · [Evidence](./v15.42/filing_evidence42.csv) · [Tests](./v15.42/filing_tests42.csv)

Following the [DGA handling review](./v15.42/framework41.csv), the new comparison releases stage categories, locators and hashes while keeping supplier keys and raw joins out of the exhibits. Public locators can still enable independent retrieval. The records do not establish financial loss, coordination or misconduct.

## What changed in v15.41 · Evidence through 29 December 2026

The [preceding release](https://probing.you/PGE/v15.41/) showed how an empty change field can coexist with an amendment entry in the construction archive. Its two price examples are included here and checked separately in the sensitivity analysis.


## Scope and reproduction

In the [wider historical Excise sample](./v15.42/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 311 tables from v15.41 are unchanged. Fields ending in `_satang` use integer satang. Keep all 320 CSVs, the [verification script](./v15.42/check_snapshot.py) and the [hash list](./v15.42/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.42/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.42/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Changed prices and selection

[change sources42](./v15.42/change_sources42.csv) · [linkage42](./v15.42/linkage42.csv) · [change counts42](./v15.42/change_counts42.csv)

### Amounts and response checks

[case prices42](./v15.42/case_prices42.csv) · [case checks42](./v15.42/case_checks42.csv) · [case watch42](./v15.42/case_watch42.csv)

### Opening and award evidence

[filing sources42](./v15.42/filing_sources42.csv) · [filing evidence42](./v15.42/filing_evidence42.csv) · [filing tests42](./v15.42/filing_tests42.csv)

### Archive coverage and recorded changes

[archive files41](./v15.42/archive_files41.csv) · [archive scope41](./v15.42/archive_scope41.csv) · [changes41](./v15.42/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.42/agreement41.csv) · [framework41](./v15.42/framework41.csv) · [case watch41](./v15.42/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.42/filing_sources41.csv) · [filing evidence41](./v15.42/filing_evidence41.csv) · [filing tests41](./v15.42/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.42/archive_files40.csv) · [archive flow40](./v15.42/archive_flow40.csv) · [precision40](./v15.42/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.42/agreement40.csv) · [timing40](./v15.42/timing40.csv) · [case watch40](./v15.42/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.42/filing_sources40.csv) · [filing evidence40](./v15.42/filing_evidence40.csv) · [filing tests40](./v15.42/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.42/survey_sources39.csv) · [survey pages39](./v15.42/survey_pages39.csv) · [survey prices39](./v15.42/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.42/survey_reports39.csv) · [survey checks39](./v15.42/survey_checks39.csv) · [case watch39](./v15.42/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.42/filing_sources39.csv) · [filing evidence39](./v15.42/filing_evidence39.csv) · [filing tests39](./v15.42/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.42/contract_sources38.csv) · [contract prices38](./v15.42/contract_prices38.csv) · [offer check38](./v15.42/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.42/revised_checks38.csv) · [bridge checks38](./v15.42/bridge_checks38.csv) · [case watch38](./v15.42/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.42/filing_sources38.csv) · [filing evidence38](./v15.42/filing_evidence38.csv) · [filing tests38](./v15.42/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.42/book_sources37.csv) · [book lines37](./v15.42/book_lines37.csv) · [book checks37](./v15.42/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.42/budget_paths37.csv) · [price checks37](./v15.42/price_checks37.csv) · [case watch37](./v15.42/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.42/filing_sources37.csv) · [filing evidence37](./v15.42/filing_evidence37.csv) · [filing tests37](./v15.42/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.42/finance_sources36.csv) · [transfer items36](./v15.42/transfer_items36.csv) · [transfer checks36](./v15.42/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.42/deposits36.csv) · [funding tests36](./v15.42/funding_tests36.csv) · [case watch36](./v15.42/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.42/filing_sources36.csv) · [filing evidence36](./v15.42/filing_evidence36.csv) · [filing tests36](./v15.42/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.42/plan_sources35.csv) · [plan lines35](./v15.42/plan_lines35.csv) · [plan totals35](./v15.42/plan_totals35.csv) · [plan bridge35](./v15.42/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.42/filing_guides35.csv) · [filing events35](./v15.42/filing_events35.csv) · [filing tests35](./v15.42/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.42/price_fields35.csv) · [case watch35](./v15.42/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.42/korat_sources34.csv) · [korat assets34](./v15.42/korat_assets34.csv) · [korat months34](./v15.42/korat_months34.csv) · [korat transfer34](./v15.42/korat_transfer34.csv)

[korat splits34](./v15.42/korat_splits34.csv) · [korat timing34](./v15.42/korat_timing34.csv) · [korat delays34](./v15.42/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.42/amount_depreciation34.csv) · [amount sources34](./v15.42/amount_sources34.csv) · [amount timing34](./v15.42/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.42/filing_cases34.csv) · [filing examples34](./v15.42/filing_examples34.csv) · [filing counts34](./v15.42/filing_counts34.csv) · [filing sources34](./v15.42/filing_sources34.csv)

[case watch34](./v15.42/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.42/korat_services33.csv) · [service sets33](./v15.42/service_sets33.csv) · [joint sets33](./v15.42/joint_sets33.csv) · [korat groups33](./v15.42/korat_groups33.csv)

[korat contracts33](./v15.42/korat_contracts33.csv) · [korat sources33](./v15.42/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.42/amount_contracts33.csv) · [amount assets33](./v15.42/amount_assets33.csv) · [amount sources33](./v15.42/amount_sources33.csv) · [amount tests33](./v15.42/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.42/filing_sources33.csv) · [filing forms33](./v15.42/filing_forms33.csv) · [filing lookup33](./v15.42/filing_lookup33.csv) · [filing controls33](./v15.42/filing_controls33.csv)

[case sources33](./v15.42/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.42/amount_sources32.csv) · [amount contracts32](./v15.42/amount_contracts32.csv) · [amount ledger32](./v15.42/amount_ledger32.csv) · [amount tests32](./v15.42/amount_tests32.csv)

[equipment sets32](./v15.42/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.42/filing_panels32.csv) · [filing repeats32](./v15.42/filing_repeats32.csv) · [filing groups32](./v15.42/filing_groups32.csv) · [filing sources32](./v15.42/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.42/order_links32.csv) · [method counts32](./v15.42/method_counts32.csv) · [buyer sources32](./v15.42/buyer_sources32.csv) · [offer rows32](./v15.42/offer_rows32.csv)

[portal lines32](./v15.42/portal_lines32.csv) · [portal files32](./v15.42/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.42/calendar31.csv) · [sheets31](./v15.42/sheets31.csv) · [repeats31](./v15.42/repeats31.csv) · [april31](./v15.42/april31.csv)

[monthly sources31](./v15.42/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.42/filing_types31.csv) · [filing links31](./v15.42/filing_links31.csv) · [filing sources31](./v15.42/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.42/amount_sources31.csv) · [amount tests31](./v15.42/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.42/offer_checks30.csv) · [offer rows30](./v15.42/offer_rows30.csv) · [award notes30](./v15.42/award_notes30.csv) · [buyer files30](./v15.42/buyer_files30.csv)

[matched orders30](./v15.42/matched_orders30.csv) · [comparison tests30](./v15.42/comparison_tests30.csv) · [contract lines30](./v15.42/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.42/filing_tests30.csv) · [filing evidence30](./v15.42/filing_evidence30.csv) · [filing sources30](./v15.42/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.42/source_lines30.csv) · [posting tests30](./v15.42/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.42/security_sources29.csv) · [security bridge29](./v15.42/security_bridge29.csv) · [guarantee cohorts29](./v15.42/guarantee_cohorts29.csv) · [fine controls29](./v15.42/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.42/filing_tests29.csv) · [filing examples29](./v15.42/filing_examples29.csv) · [filing cells29](./v15.42/filing_cells29.csv) · [document views29](./v15.42/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.42/order_chain29.csv) · [reference totals29](./v15.42/reference_totals29.csv) · [prior orders29](./v15.42/prior_orders29.csv) · [ebid terms29](./v15.42/ebid_terms29.csv)

[tender objects29](./v15.42/tender_objects29.csv) · [buyer files29](./v15.42/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.42/buyer_files28.csv) · [buyer scope28](./v15.42/buyer_scope28.csv) · [service terms28](./v15.42/service_terms28.csv) · [price steps28](./v15.42/price_steps28.csv)

[reference tests28](./v15.42/reference_tests28.csv) · [order review28](./v15.42/order_review28.csv) · [offer rows28](./v15.42/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.42/filing_fields28.csv) · [filing shapes28](./v15.42/filing_shapes28.csv) · [filing tests28](./v15.42/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.42/carryover28.csv) · [fine limits28](./v15.42/fine_limits28.csv) · [later entries28](./v15.42/later_entries28.csv) · [release limits28](./v15.42/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.42/filing_files27.csv) · [filing groups27](./v15.42/filing_groups27.csv) · [filing pairs27](./v15.42/filing_pairs27.csv) · [filing matches27](./v15.42/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.42/price_intervals.csv) · [deduction tests](./v15.42/deduction_tests.csv) · [deduction windows](./v15.42/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.42/basis_sources.csv) · [service basis](./v15.42/service_basis.csv) · [selection months](./v15.42/selection_months.csv) · [selection rows](./v15.42/selection_rows.csv)

[selection checks](./v15.42/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.42/filing_controls26.csv) · [filing views](./v15.42/filing_views.csv) · [filing alignment](./v15.42/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.42/posting_limits.csv) · [posting offsets](./v15.42/posting_offsets.csv) · [posting windows](./v15.42/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.42/monthly_crosswalk.csv) · [monthly pool](./v15.42/monthly_pool.csv) · [order sources](./v15.42/order_sources.csv) · [project checks](./v15.42/project_checks.csv)

[candidate checks](./v15.42/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.42/filing_replay.csv) · [filing bounds](./v15.42/filing_bounds.csv) · [filing sources](./v15.42/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.42/clearing_inputs.csv) · [clearing flows](./v15.42/clearing_flows.csv) · [paired balances](./v15.42/paired_balances.csv) · [paired paths](./v15.42/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.42/award_rows.csv) · [document times](./v15.42/document_times.csv) · [link review](./v15.42/link_review.csv) · [archive checks](./v15.42/archive_checks.csv)

[date audit](./v15.42/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.42/opening_floor.csv) · [mask tests](./v15.42/mask_tests.csv) · [mask cases](./v15.42/mask_cases.csv) · [filing guides](./v15.42/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.42/line_tests.csv) · [line matches](./v15.42/line_matches.csv) · [opening tests](./v15.42/opening_tests.csv) · [opening matches](./v15.42/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.42/date_checks.csv) · [outage index](./v15.42/outage_index.csv) · [source clocks](./v15.42/source_clocks.csv) · [package clocks](./v15.42/package_clocks.csv)

[transition sources](./v15.42/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.42/instruments.csv) · [excise notices](./v15.42/excise_notices.csv) · [calendar windows](./v15.42/calendar_windows.csv) · [event routes](./v15.42/event_routes.csv)

[comparison sets](./v15.42/comparison_sets.csv) · [goods manual](./v15.42/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.42/benchmark.csv) · [verified](./v15.42/verified.csv) · [recovery](./v15.42/recovery.csv) · [bids](./v15.42/bids.csv)

[gaps](./v15.42/gaps.csv) · [conflicts](./v15.42/conflicts.csv) · [context](./v15.42/context.csv) · [registers](./v15.42/registers.csv)

[annual](./v15.42/annual.csv) · [agreements](./v15.42/agreements.csv) · [followup](./v15.42/followup.csv) · [field audit](./v15.42/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.42/overlap_inputs.csv) · [overlap checks](./v15.42/overlap_checks.csv) · [overlap stress](./v15.42/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.42/report_check.csv) · [row checks](./v15.42/row_checks.csv) · [row order](./v15.42/row_order.csv) · [collector checks](./v15.42/collector_checks.csv)

[position checks](./v15.42/position_checks.csv) · [hidden prices](./v15.42/hidden_prices.csv) · [filing controls](./v15.42/filing_controls.csv) · [archived roles](./v15.42/archived_roles.csv)

[archived slots](./v15.42/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.42/source_files.csv) · [source parts](./v15.42/source_parts.csv) · [archive coverage](./v15.42/archive_coverage.csv) · [source checks](./v15.42/source_checks.csv)

[document checks](./v15.42/document_checks.csv) · [attachment checks](./v15.42/attachment_checks.csv) · [search refresh](./v15.42/search_refresh.csv) · [case refresh](./v15.42/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.42/service_contracts.csv) · [service returns](./v15.42/service_returns.csv) · [service sample](./v15.42/service_sample.csv) · [annual lines](./v15.42/annual_lines.csv)

[annual parts](./v15.42/annual_parts.csv) · [agency scan](./v15.42/agency_scan.csv) · [agency parts](./v15.42/agency_parts.csv) · [fiscal review](./v15.42/fiscal_review.csv)

[construction files](./v15.42/construction_files.csv) · [cost bids](./v15.42/cost_bids.csv) · [contract fields](./v15.42/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.42/buyer_review.csv) · [buyer pairs](./v15.42/buyer_pairs.csv) · [buyer sources](./v15.42/buyer_sources.csv) · [selection log](./v15.42/selection_log.csv)

[selection controls](./v15.42/selection_controls.csv) · [pair candidates](./v15.42/pair_candidates.csv) · [key checks](./v15.42/key_checks.csv) · [year window](./v15.42/year_window.csv)

[window controls](./v15.42/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.42/date_fields.csv) · [date pairs](./v15.42/date_pairs.csv) · [date rules](./v15.42/date_rules.csv) · [form timing](./v15.42/form_timing.csv)

[legal forms](./v15.42/legal_forms.csv) · [display groups](./v15.42/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.42/monthly_reading.csv) · [schedule index](./v15.42/schedule_index.csv) · [progress](./v15.42/progress.csv) · [drafts](./v15.42/drafts.csv)

[stage check](./v15.42/stage_check.csv) · [stage inputs](./v15.42/stage_inputs.csv) · [stage blocks](./v15.42/stage_blocks.csv) · [stage order](./v15.42/stage_order.csv)

[direction checks](./v15.42/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.42/survey_lines.csv) · [price models](./v15.42/price_models.csv) · [estimate lines](./v15.42/estimate_lines.csv) · [quantity tests](./v15.42/quantity_tests.csv)

[whole fits](./v15.42/whole_fits.csv) · [nearby](./v15.42/nearby.csv) · [k rules](./v15.42/k_rules.csv) · [k months](./v15.42/k_months.csv)

[k ranges](./v15.42/k_ranges.csv) · [candidate prices](./v15.42/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.42/office_periods.csv) · [office refresh](./v15.42/office_refresh.csv) · [office trace](./v15.42/office_trace.csv) · [office choices](./v15.42/office_choices.csv)

[office stocks](./v15.42/office_stocks.csv) · [account checks](./v15.42/account_checks.csv) · [offset limits](./v15.42/offset_limits.csv) · [opening pairs](./v15.42/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.42/stock_paths.csv) · [credit share](./v15.42/credit_share.csv) · [boundary tests](./v15.42/boundary_tests.csv) · [boundary paths](./v15.42/boundary_paths.csv)

[timing checks](./v15.42/timing_checks.csv) · [amount stocks](./v15.42/amount_stocks.csv) · [amount timing](./v15.42/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.42/amount_replay.csv) · [amount bounds](./v15.42/amount_bounds.csv) · [amount relaxation](./v15.42/amount_relaxation.csv) · [amount omissions](./v15.42/amount_omissions.csv)

[amount subsets](./v15.42/amount_subsets.csv) · [amount choices](./v15.42/amount_choices.csv) · [amount witnesses](./v15.42/amount_witnesses.csv)
