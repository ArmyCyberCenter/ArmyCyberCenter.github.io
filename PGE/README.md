# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.46/) · [Compare amounts](https://probing.you/PGE/v15.46/#review46) · [Test a missing row](https://probing.you/PGE/v15.46/#accounts46) · [Trace filing procedures](https://probing.you/PGE/v15.46/#records46)

## What changed in v15.46 · Evidence through 30 December 2026

**A row-by-row comparison made 84 Excise records look inconsistent.** Grouping those rows by project within their annual collection reconciles all 31 groups to the satang. This result explains a common source of apparent differences. Neither of the two open construction projects has a second row in the files examined.

[![How the 31 repeated Excise project groups reconcile](./coverage.svg)](https://probing.you/PGE/v15.46/#accounts46)

### Four historical cases

| Project | Public evidence and limit | Open question |
|---|---|---|
| Bua Yai | The single archive row shows 9,881,330.00 in both amount fields. The printed contract summary gives 9,795,403.17. | Which signed record accounts for 85,926.83? |
| Ban Phue | The archive shows 14,165,499.65 and the printed summary 13,590,885.93. A separate reported reduction would leave 538,799.65 if allocated here. | Which dated adjustment accounts for 574,613.72? |
| Sa Kaeo | The opening minimum is 1,476,600.00. The lowest visible offer is 1,548,000.00. A timetable cannot identify a submitter. | Which final confirmation links the missing receipt and price? The difference is 71,400.00. |
| Toner | The opening minimum is 15,728,800.00 and the lowest visible offer is 15,731,250.00. The invitation and recipient count support checking the earlier procedure. | Which final confirmation links the missing receipt and price? The difference is 2,450.00. |

Amounts are in Thai baht. Opening differences and contract comparisons measure different events. All [31 repeat checks](./v15.46/case_watch46.csv) matched their previous digests. These findings do not establish a financial loss, the cause of a price change or any misconduct.

### What the sum tests

The public annual collections cover [2561](https://data.go.th/dataset/63f8f18a-1393-4f85-8289-9ddf29d3bd62), [2562](https://data.go.th/dataset/cdb8156b-4348-420f-b372-3467edb11520), [2564](https://data.go.th/dataset/c9ff64b4-c021-43a9-aeac-e930e72dc4d3) and [2566](https://data.go.th/dataset/3a441174-0645-4a74-af79-695a5b076a09). Two implementations checked 18,271,392 rows in the same [39 files](./v15.46/inventory45.csv). Three additional rows with populated fields beyond the schema were set aside. The analysis uses the archive labels and exact project ID fields. An ID is a grouping key here, not a guarantee of one valid or complete contract.

For each ID in a collection, count a constant agreed price in column 12 once. Sum column 30, the contract budget, in integer hundredths. Require both amounts on every row. Of 144,674 repeated-ID groups, two lack complete pairs. Of the 144,672 testable groups, 144,589 reconcile. Among the 83 exceptions, the sum is lower in 70 and higher in 13. Allowing a one-satang tolerance removes six exceptions. The separate single-row comparison leaves 26 differences.

| Collection | Repeated groups tested | Exact | Unequal | Exact Excise groups / tested |
|---|---:|---:|---:|---:|
| 2561 | 94,951 | 94,919 | 32 | 14 / 14 |
| 2562 | 15,871 | 15,847 | 24 | 9 / 9 |
| 2564 | 17,456 | 17,445 | 11 | 4 / 4 |
| 2566 | 16,394 | 16,378 | 16 | 4 / 4 |

Removing each row once gives 356,607 trials. In 44 trials an exact match survives because the removed amount is zero. No deletion creates a new match. Requiring positive amounts, a nonempty reference and an eleven-digit ID leaves 144,634 testable repeated groups, including 144,551 exact matches. None stays exact after deletion in that subset. This last result follows directly from subtracting a positive amount. The exercise cannot detect records absent from the entire archive.

[File totals](./v15.46/amount_parts46.csv) · [Groups and exclusions](./v15.46/bins46.csv) · [Removal tests](./v15.46/omission46.csv) · [Tolerance checks](./v15.46/residual46.csv)

### Rounding can change the answer

The [case calculations](./v15.46/checks46.csv) test exactly two variable [estimate lines](./v15.46/estimate_lines.csv) at a time. Both reductions are positive, bounded by their printed quantities, in steps of one for integer lines and 0.01 otherwise. Keep printed rates and factors fixed. Count a combination once for its line pair and quantity choices. Round halves upward to a satang. The checker counts the admissible intervals without materializing every candidate.

Bua Yai gives 413 combinations when rounding the total and 385 when rounding each line. Ban Phue gives zero and 26 respectively. For example, multiplying the two reductions 63.62 × 4,810 and 259.13 × 558 by 1.2752 gives 574,613.71 when rounded once and 574,613.72 when rounded separately. Neither convention is established for these contracts. The [construction FAQ, page 75](https://qsds.go.th/newaudit/wp-content/uploads/sites/70/2021/06/procurement.pdf#page=75) explains the importance of actual agreed rates and quantities. No simulation replaces signed supporting records.

### Filing sequence and missing receipts

For Sa Kaeo, the [training diagram](https://finance.cdd.go.th/file/get/file/101.20250626248fe5a2b2976f794e80c7372fe83dd9174044.pdf) illustrates preliminary disclosure at 16:30:01 and a separate committee download. The retained opening PDF time of 16:31:31 is 90 seconds later than that illustration. This cannot measure actual delay or submission time.

For toner, the [archive](https://www.excise.go.th/excise2017/NEWS/BID_NEWS/AUCTION_NEWS/2566/index.htm) lists the drafts on 2023-03-30 before the change on 2023-04-03. The [invitation](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492336.pdf) dated 2023-04-19 gives an eight-hour window. [CGD circular 128](https://acfs-backend.acfs.go.th/storage/regulations-to-operations/1b-128-%E0%B8%81%E0%B8%84%20%E0%B8%A7128%20%E0%B8%A5%E0%B8%A701.03.66.pdf) describes shorter windows and an exception for earlier publication in e-GP. Nine document recipients are counted. This is a lead for locating the appropriate workflow. The archive date does not establish the e-GP publication date, deployment version or receipt identity.

[12 documentary sources](./v15.46/filing_sources46.csv) · [17 observations](./v15.46/filing_evidence46.csv) · [17 tests](./v15.46/filing_tests46.csv)

## What changed in v15.45 · Previous release

[Version 15.45](./v15.45/) expanded reference searches to all parts of the same four collections. The present release keeps those files fixed and tests the relationship between amounts at different levels of aggregation.


## Scope and reproduction

In the [wider historical Excise sample](./v15.46/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 338 tables from v15.45 are unchanged. Fields ending in `_satang` use integer satang. Keep all 347 CSVs, the [verification script](./v15.46/check_snapshot.py) and the [hash list](./v15.46/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.46/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.46/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Price comparisons

[amount parts46](./v15.46/amount_parts46.csv) · [checks46](./v15.46/checks46.csv) · [case watch46](./v15.46/case_watch46.csv)

### Checks by project and collection

[bins46](./v15.46/bins46.csv) · [omission46](./v15.46/omission46.csv) · [residual46](./v15.46/residual46.csv)

### Opening procedure

[filing sources46](./v15.46/filing_sources46.csv) · [filing evidence46](./v15.46/filing_evidence46.csv) · [filing tests46](./v15.46/filing_tests46.csv)

### Annual collections and case comparisons

[inventory45](./v15.46/inventory45.csv) · [years45](./v15.46/years45.csv) · [cases45](./v15.46/cases45.csv)

### Expanded control searches

[candidates45](./v15.46/candidates45.csv) · [comparison45](./v15.46/comparison45.csv) · [case watch45](./v15.46/case_watch45.csv)

### Document clocks and receipt checks

[filing sources45](./v15.46/filing_sources45.csv) · [filing evidence45](./v15.46/filing_evidence45.csv) · [filing tests45](./v15.46/filing_tests45.csv)

### Reference checks and controls

[reference files44](./v15.46/reference_files44.csv) · [reference rows44](./v15.46/reference_rows44.csv) · [reference counts44](./v15.46/reference_counts44.csv)

### Historic comparisons and missing reports

[case refs44](./v15.46/case_refs44.csv) · [bounds44](./v15.46/bounds44.csv) · [case watch44](./v15.46/case_watch44.csv)

### Filing and notice evidence

[filing sources44](./v15.46/filing_sources44.csv) · [filing evidence44](./v15.46/filing_evidence44.csv) · [filing tests44](./v15.46/filing_tests44.csv)

### Changed prices and selection

[change sources42](./v15.46/change_sources42.csv) · [linkage42](./v15.46/linkage42.csv) · [change counts42](./v15.46/change_counts42.csv)

### Amounts and response checks

[case prices42](./v15.46/case_prices42.csv) · [case checks42](./v15.46/case_checks42.csv) · [case watch42](./v15.46/case_watch42.csv)

### Opening and award evidence

[filing sources42](./v15.46/filing_sources42.csv) · [filing evidence42](./v15.46/filing_evidence42.csv) · [filing tests42](./v15.46/filing_tests42.csv)

### Archive coverage and recorded changes

[archive files41](./v15.46/archive_files41.csv) · [archive scope41](./v15.46/archive_scope41.csv) · [changes41](./v15.46/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.46/agreement41.csv) · [framework41](./v15.46/framework41.csv) · [case watch41](./v15.46/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.46/filing_sources41.csv) · [filing evidence41](./v15.46/filing_evidence41.csv) · [filing tests41](./v15.46/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.46/archive_files40.csv) · [archive flow40](./v15.46/archive_flow40.csv) · [precision40](./v15.46/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.46/agreement40.csv) · [timing40](./v15.46/timing40.csv) · [case watch40](./v15.46/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.46/filing_sources40.csv) · [filing evidence40](./v15.46/filing_evidence40.csv) · [filing tests40](./v15.46/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.46/survey_sources39.csv) · [survey pages39](./v15.46/survey_pages39.csv) · [survey prices39](./v15.46/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.46/survey_reports39.csv) · [survey checks39](./v15.46/survey_checks39.csv) · [case watch39](./v15.46/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.46/filing_sources39.csv) · [filing evidence39](./v15.46/filing_evidence39.csv) · [filing tests39](./v15.46/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.46/contract_sources38.csv) · [contract prices38](./v15.46/contract_prices38.csv) · [offer check38](./v15.46/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.46/revised_checks38.csv) · [bridge checks38](./v15.46/bridge_checks38.csv) · [case watch38](./v15.46/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.46/filing_sources38.csv) · [filing evidence38](./v15.46/filing_evidence38.csv) · [filing tests38](./v15.46/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.46/book_sources37.csv) · [book lines37](./v15.46/book_lines37.csv) · [book checks37](./v15.46/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.46/budget_paths37.csv) · [price checks37](./v15.46/price_checks37.csv) · [case watch37](./v15.46/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.46/filing_sources37.csv) · [filing evidence37](./v15.46/filing_evidence37.csv) · [filing tests37](./v15.46/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.46/finance_sources36.csv) · [transfer items36](./v15.46/transfer_items36.csv) · [transfer checks36](./v15.46/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.46/deposits36.csv) · [funding tests36](./v15.46/funding_tests36.csv) · [case watch36](./v15.46/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.46/filing_sources36.csv) · [filing evidence36](./v15.46/filing_evidence36.csv) · [filing tests36](./v15.46/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.46/plan_sources35.csv) · [plan lines35](./v15.46/plan_lines35.csv) · [plan totals35](./v15.46/plan_totals35.csv) · [plan bridge35](./v15.46/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.46/filing_guides35.csv) · [filing events35](./v15.46/filing_events35.csv) · [filing tests35](./v15.46/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.46/price_fields35.csv) · [case watch35](./v15.46/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.46/korat_sources34.csv) · [korat assets34](./v15.46/korat_assets34.csv) · [korat months34](./v15.46/korat_months34.csv) · [korat transfer34](./v15.46/korat_transfer34.csv)

[korat splits34](./v15.46/korat_splits34.csv) · [korat timing34](./v15.46/korat_timing34.csv) · [korat delays34](./v15.46/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.46/amount_depreciation34.csv) · [amount sources34](./v15.46/amount_sources34.csv) · [amount timing34](./v15.46/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.46/filing_cases34.csv) · [filing examples34](./v15.46/filing_examples34.csv) · [filing counts34](./v15.46/filing_counts34.csv) · [filing sources34](./v15.46/filing_sources34.csv)

[case watch34](./v15.46/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.46/korat_services33.csv) · [service sets33](./v15.46/service_sets33.csv) · [joint sets33](./v15.46/joint_sets33.csv) · [korat groups33](./v15.46/korat_groups33.csv)

[korat contracts33](./v15.46/korat_contracts33.csv) · [korat sources33](./v15.46/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.46/amount_contracts33.csv) · [amount assets33](./v15.46/amount_assets33.csv) · [amount sources33](./v15.46/amount_sources33.csv) · [amount tests33](./v15.46/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.46/filing_sources33.csv) · [filing forms33](./v15.46/filing_forms33.csv) · [filing lookup33](./v15.46/filing_lookup33.csv) · [filing controls33](./v15.46/filing_controls33.csv)

[case sources33](./v15.46/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.46/amount_sources32.csv) · [amount contracts32](./v15.46/amount_contracts32.csv) · [amount ledger32](./v15.46/amount_ledger32.csv) · [amount tests32](./v15.46/amount_tests32.csv)

[equipment sets32](./v15.46/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.46/filing_panels32.csv) · [filing repeats32](./v15.46/filing_repeats32.csv) · [filing groups32](./v15.46/filing_groups32.csv) · [filing sources32](./v15.46/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.46/order_links32.csv) · [method counts32](./v15.46/method_counts32.csv) · [buyer sources32](./v15.46/buyer_sources32.csv) · [offer rows32](./v15.46/offer_rows32.csv)

[portal lines32](./v15.46/portal_lines32.csv) · [portal files32](./v15.46/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.46/calendar31.csv) · [sheets31](./v15.46/sheets31.csv) · [repeats31](./v15.46/repeats31.csv) · [april31](./v15.46/april31.csv)

[monthly sources31](./v15.46/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.46/filing_types31.csv) · [filing links31](./v15.46/filing_links31.csv) · [filing sources31](./v15.46/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.46/amount_sources31.csv) · [amount tests31](./v15.46/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.46/offer_checks30.csv) · [offer rows30](./v15.46/offer_rows30.csv) · [award notes30](./v15.46/award_notes30.csv) · [buyer files30](./v15.46/buyer_files30.csv)

[matched orders30](./v15.46/matched_orders30.csv) · [comparison tests30](./v15.46/comparison_tests30.csv) · [contract lines30](./v15.46/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.46/filing_tests30.csv) · [filing evidence30](./v15.46/filing_evidence30.csv) · [filing sources30](./v15.46/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.46/source_lines30.csv) · [posting tests30](./v15.46/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.46/security_sources29.csv) · [security bridge29](./v15.46/security_bridge29.csv) · [guarantee cohorts29](./v15.46/guarantee_cohorts29.csv) · [fine controls29](./v15.46/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.46/filing_tests29.csv) · [filing examples29](./v15.46/filing_examples29.csv) · [filing cells29](./v15.46/filing_cells29.csv) · [document views29](./v15.46/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.46/order_chain29.csv) · [reference totals29](./v15.46/reference_totals29.csv) · [prior orders29](./v15.46/prior_orders29.csv) · [ebid terms29](./v15.46/ebid_terms29.csv)

[tender objects29](./v15.46/tender_objects29.csv) · [buyer files29](./v15.46/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.46/buyer_files28.csv) · [buyer scope28](./v15.46/buyer_scope28.csv) · [service terms28](./v15.46/service_terms28.csv) · [price steps28](./v15.46/price_steps28.csv)

[reference tests28](./v15.46/reference_tests28.csv) · [order review28](./v15.46/order_review28.csv) · [offer rows28](./v15.46/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.46/filing_fields28.csv) · [filing shapes28](./v15.46/filing_shapes28.csv) · [filing tests28](./v15.46/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.46/carryover28.csv) · [fine limits28](./v15.46/fine_limits28.csv) · [later entries28](./v15.46/later_entries28.csv) · [release limits28](./v15.46/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.46/filing_files27.csv) · [filing groups27](./v15.46/filing_groups27.csv) · [filing pairs27](./v15.46/filing_pairs27.csv) · [filing matches27](./v15.46/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.46/price_intervals.csv) · [deduction tests](./v15.46/deduction_tests.csv) · [deduction windows](./v15.46/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.46/basis_sources.csv) · [service basis](./v15.46/service_basis.csv) · [selection months](./v15.46/selection_months.csv) · [selection rows](./v15.46/selection_rows.csv)

[selection checks](./v15.46/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.46/filing_controls26.csv) · [filing views](./v15.46/filing_views.csv) · [filing alignment](./v15.46/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.46/posting_limits.csv) · [posting offsets](./v15.46/posting_offsets.csv) · [posting windows](./v15.46/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.46/monthly_crosswalk.csv) · [monthly pool](./v15.46/monthly_pool.csv) · [order sources](./v15.46/order_sources.csv) · [project checks](./v15.46/project_checks.csv)

[candidate checks](./v15.46/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.46/filing_replay.csv) · [filing bounds](./v15.46/filing_bounds.csv) · [filing sources](./v15.46/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.46/clearing_inputs.csv) · [clearing flows](./v15.46/clearing_flows.csv) · [paired balances](./v15.46/paired_balances.csv) · [paired paths](./v15.46/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.46/award_rows.csv) · [document times](./v15.46/document_times.csv) · [link review](./v15.46/link_review.csv) · [archive checks](./v15.46/archive_checks.csv)

[date audit](./v15.46/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.46/opening_floor.csv) · [mask tests](./v15.46/mask_tests.csv) · [mask cases](./v15.46/mask_cases.csv) · [filing guides](./v15.46/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.46/line_tests.csv) · [line matches](./v15.46/line_matches.csv) · [opening tests](./v15.46/opening_tests.csv) · [opening matches](./v15.46/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.46/date_checks.csv) · [outage index](./v15.46/outage_index.csv) · [source clocks](./v15.46/source_clocks.csv) · [package clocks](./v15.46/package_clocks.csv)

[transition sources](./v15.46/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.46/instruments.csv) · [excise notices](./v15.46/excise_notices.csv) · [calendar windows](./v15.46/calendar_windows.csv) · [event routes](./v15.46/event_routes.csv)

[comparison sets](./v15.46/comparison_sets.csv) · [goods manual](./v15.46/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.46/benchmark.csv) · [verified](./v15.46/verified.csv) · [recovery](./v15.46/recovery.csv) · [bids](./v15.46/bids.csv)

[gaps](./v15.46/gaps.csv) · [conflicts](./v15.46/conflicts.csv) · [context](./v15.46/context.csv) · [registers](./v15.46/registers.csv)

[annual](./v15.46/annual.csv) · [agreements](./v15.46/agreements.csv) · [followup](./v15.46/followup.csv) · [field audit](./v15.46/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.46/overlap_inputs.csv) · [overlap checks](./v15.46/overlap_checks.csv) · [overlap stress](./v15.46/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.46/report_check.csv) · [row checks](./v15.46/row_checks.csv) · [row order](./v15.46/row_order.csv) · [collector checks](./v15.46/collector_checks.csv)

[position checks](./v15.46/position_checks.csv) · [hidden prices](./v15.46/hidden_prices.csv) · [filing controls](./v15.46/filing_controls.csv) · [archived roles](./v15.46/archived_roles.csv)

[archived slots](./v15.46/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.46/source_files.csv) · [source parts](./v15.46/source_parts.csv) · [archive coverage](./v15.46/archive_coverage.csv) · [source checks](./v15.46/source_checks.csv)

[document checks](./v15.46/document_checks.csv) · [attachment checks](./v15.46/attachment_checks.csv) · [search refresh](./v15.46/search_refresh.csv) · [case refresh](./v15.46/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.46/service_contracts.csv) · [service returns](./v15.46/service_returns.csv) · [service sample](./v15.46/service_sample.csv) · [annual lines](./v15.46/annual_lines.csv)

[annual parts](./v15.46/annual_parts.csv) · [agency scan](./v15.46/agency_scan.csv) · [agency parts](./v15.46/agency_parts.csv) · [fiscal review](./v15.46/fiscal_review.csv)

[construction files](./v15.46/construction_files.csv) · [cost bids](./v15.46/cost_bids.csv) · [contract fields](./v15.46/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.46/buyer_review.csv) · [buyer pairs](./v15.46/buyer_pairs.csv) · [buyer sources](./v15.46/buyer_sources.csv) · [selection log](./v15.46/selection_log.csv)

[selection controls](./v15.46/selection_controls.csv) · [pair candidates](./v15.46/pair_candidates.csv) · [key checks](./v15.46/key_checks.csv) · [year window](./v15.46/year_window.csv)

[window controls](./v15.46/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.46/date_fields.csv) · [date pairs](./v15.46/date_pairs.csv) · [date rules](./v15.46/date_rules.csv) · [form timing](./v15.46/form_timing.csv)

[legal forms](./v15.46/legal_forms.csv) · [display groups](./v15.46/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.46/monthly_reading.csv) · [schedule index](./v15.46/schedule_index.csv) · [progress](./v15.46/progress.csv) · [drafts](./v15.46/drafts.csv)

[stage check](./v15.46/stage_check.csv) · [stage inputs](./v15.46/stage_inputs.csv) · [stage blocks](./v15.46/stage_blocks.csv) · [stage order](./v15.46/stage_order.csv)

[direction checks](./v15.46/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.46/survey_lines.csv) · [price models](./v15.46/price_models.csv) · [estimate lines](./v15.46/estimate_lines.csv) · [quantity tests](./v15.46/quantity_tests.csv)

[whole fits](./v15.46/whole_fits.csv) · [nearby](./v15.46/nearby.csv) · [k rules](./v15.46/k_rules.csv) · [k months](./v15.46/k_months.csv)

[k ranges](./v15.46/k_ranges.csv) · [candidate prices](./v15.46/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.46/office_periods.csv) · [office refresh](./v15.46/office_refresh.csv) · [office trace](./v15.46/office_trace.csv) · [office choices](./v15.46/office_choices.csv)

[office stocks](./v15.46/office_stocks.csv) · [account checks](./v15.46/account_checks.csv) · [offset limits](./v15.46/offset_limits.csv) · [opening pairs](./v15.46/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.46/stock_paths.csv) · [credit share](./v15.46/credit_share.csv) · [boundary tests](./v15.46/boundary_tests.csv) · [boundary paths](./v15.46/boundary_paths.csv)

[timing checks](./v15.46/timing_checks.csv) · [amount stocks](./v15.46/amount_stocks.csv) · [amount timing](./v15.46/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.46/amount_replay.csv) · [amount bounds](./v15.46/amount_bounds.csv) · [amount relaxation](./v15.46/amount_relaxation.csv) · [amount omissions](./v15.46/amount_omissions.csv)

[amount subsets](./v15.46/amount_subsets.csv) · [amount choices](./v15.46/amount_choices.csv) · [amount witnesses](./v15.46/amount_witnesses.csv)
