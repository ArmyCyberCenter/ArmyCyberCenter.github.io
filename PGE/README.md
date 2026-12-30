# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.45/) · [Compare all files](https://probing.you/PGE/v15.45/#review45) · [Remove a known row](https://probing.you/PGE/v15.45/#accounts45) · [Read the document dates](https://probing.you/PGE/v15.45/#records45)

## What changed in v15.45 · Evidence through 30 December 2026

**Expanding the search overturned one apparent match.** In the first file of each relevant collection, the reference, signing day and agency selected the right row for all 57 controls. Searching all parts produced a second candidate for one of them. Removing the known row then left exactly one wrong answer. The four historical cases still have one row per project ID and four unresolved questions.

[![57 searches compared in the first file and in the full collections](./coverage.svg)](https://probing.you/PGE/v15.45/#accounts45)

### What the four project records can establish

The totals below count candidate rows within each annual collection, using equivalent reference formats and then the signing date. Adding the agency reduces each search to one row. Money is in Thai baht. The opening differences compare two offer amounts. They are separate from changes in contract amounts.

| Record | Reference only | With day | What remains open |
|---|---:|---:|---|
| Bua Yai | 58,856 | 124 | The service shows 9,881,330.00 and the summary 9,795,403.17. No other row among 131 from the same office repeats either amount or the 85,926.83 difference. A signed amendment or equivalent reconciliation is still needed. |
| Ban Phue | 59 | 1 | The difference is 574,613.72. An [annual report](https://webdev.excise.go.th/annual-reports/2023/files/extfile/DownloadURL.pdf#page=163) identifies a 35,814.07 reduction. Allocating it here would leave 538,799.65. The reports do not establish that allocation. None of 68 other office rows repeats either total or the difference. |
| Sa Kaeo | 50,084 | 171 | A receipt linking an offer to its submitter is missing. The opening difference is 71,400.00. |
| Toner | 7,346 | 36 | The same link is missing. The opening difference is 2,450.00. |

The archive distinguishes project budget (column 10), agreed price (12) and contract budget (30), counted from one. For each of these four records and the comparison, columns 12 and 30 equal the service figure. Column 10 differs. The other-office-row counts in the case table use column 30. Checking columns 10 and 12 separately also found no repeat of either construction figure or the corresponding difference in the same office. These field comparisons cannot substitute for a dated change record.

The [case comparisons](./v15.45/cases45.csv) include Phimai, where the amounts agree. The [31 public responses checked again](./v15.45/case_watch45.csv) matched their earlier digests. A repeated value alone neither explains a change nor establishes which amount was paid. These records do not establish misconduct or loss.

### What kind of match is being counted?

[Official annual collections for 2561](https://data.go.th/dataset/63f8f18a-1393-4f85-8289-9ddf29d3bd62) · [2562](https://data.go.th/dataset/cdb8156b-4348-420f-b372-3467edb11520) · [2564](https://data.go.th/dataset/c9ff64b4-c021-43a9-aeac-e930e72dc4d3) · [2566](https://data.go.th/dataset/3a441174-0645-4a74-af79-695a5b076a09)

Two independent parsers agreed on 18,271,392 rows across the [39 listed files](./v15.45/inventory45.csv). The [annual inventory](./v15.45/years45.csv) counts 8,468 rows with the department name. Three further rows in parts 3, 4 and 10 of 2566 had values beyond the 31 fields. We set those aside. Another 22 rows had blank year fields and 14 had malformed ones. Removing those 36 also leaves every tested match unchanged. Collections use the catalogue labels. The figures count rows, which can repeat a contract.

The [62 searches](./v15.45/candidates45.csv) cover four cases, one comparison and 57 of the earlier 83 controls. The other 26 belong to a different annual collection. The four collections contribute 10, 21, 26 and zero controls respectively. All 62 IDs occurred once across the pooled files. We use these known rows as anchors. We compare references within a collection using the previous Thai digit, leading zero and month-format rules. The office comparisons require both the agency and the office to agree.

| Search on controls | Single row in first file | Single row across all parts | Wrong single row across all parts after removal |
|---|---:|---:|---:|
| Reference and day | 15 | 12 | 1 |
| Add agency from known row | 57 | 56 | 1 |
| Add office from known row | 57 | 57 | 0 |
| Use both labels directly from DGA instead | 54 | 54 | 0 |

The office copied from the answer separates the two candidates for C02. In an actual search the answer may be unavailable. Exact labels from DGA miss three controls altogether. Without a reference, office and day alone single out each of the four cases but just 21 of the 57 controls. These are selected examples, with no control for 2566. The [66 summary rows](./v15.45/comparison45.csv) describe sensitivity to the search conditions. Removing the known row simulates a missing record. It does not show an actual omission. The offline checker recomputes the summaries from the released counts. Recounting the archive requires the original files.

### A file date cannot identify a bidder

The retained Sa Kaeo opening summary lists a close at 16:30 on 2019-09-06. Its creation and modification fields read 16:31:31 that day, 91 seconds from the start of the printed minute. The toner close is 2023-05-10, while both fields read 2023-11-01, 175 calendar days later. The two contract summaries carry file times only 32 seconds apart on 2026-12-27 despite different signing years. File metadata can describe a later copy. It cannot supply a missing receipt.

The [electronic transactions text](https://www.etda.or.th/getattachment/f2c20e25-bcd4-4920-a7b0-b6c350833c43/Electronic-Transactions-Act-B-E-2544-%28Amendment%29.aspx) distinguishes receipt and record reliability. The [revised support schedule](https://qsds.go.th/newaudit/wp-content/uploads/sites/70/2021/04/40.pdf) and [support workflow](https://infocenter.oic.go.th/infocenterportal.php) describe a separate process. No case-specific support ticket was linked to either offer. See [11 source records](./v15.45/filing_sources45.csv), [15 observations](./v15.45/filing_evidence45.csv) and [15 checks](./v15.45/filing_tests45.csv). Portal links identify the service. Digests identify the particular retained copies.

## What changed in v15.44 · Previous comparison

[Version 15.44](./v15.44/) tested the first files and 83 controls. The current comparison holds the 57 shared controls fixed so changes in the file coverage can be separated from changes in the sample.


## Scope and reproduction

In the [wider historical Excise sample](./v15.45/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 329 tables from v15.44 are unchanged. Fields ending in `_satang` use integer satang. Keep all 338 CSVs, the [verification script](./v15.45/check_snapshot.py) and the [hash list](./v15.45/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.45/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.45/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Annual collections and case comparisons

[inventory45](./v15.45/inventory45.csv) · [years45](./v15.45/years45.csv) · [cases45](./v15.45/cases45.csv)

### Expanded control searches

[candidates45](./v15.45/candidates45.csv) · [comparison45](./v15.45/comparison45.csv) · [case watch45](./v15.45/case_watch45.csv)

### Document clocks and receipt checks

[filing sources45](./v15.45/filing_sources45.csv) · [filing evidence45](./v15.45/filing_evidence45.csv) · [filing tests45](./v15.45/filing_tests45.csv)

### Reference checks and controls

[reference files44](./v15.45/reference_files44.csv) · [reference rows44](./v15.45/reference_rows44.csv) · [reference counts44](./v15.45/reference_counts44.csv)

### Historic comparisons and missing reports

[case refs44](./v15.45/case_refs44.csv) · [bounds44](./v15.45/bounds44.csv) · [case watch44](./v15.45/case_watch44.csv)

### Filing and notice evidence

[filing sources44](./v15.45/filing_sources44.csv) · [filing evidence44](./v15.45/filing_evidence44.csv) · [filing tests44](./v15.45/filing_tests44.csv)

### Changed prices and selection

[change sources42](./v15.45/change_sources42.csv) · [linkage42](./v15.45/linkage42.csv) · [change counts42](./v15.45/change_counts42.csv)

### Amounts and response checks

[case prices42](./v15.45/case_prices42.csv) · [case checks42](./v15.45/case_checks42.csv) · [case watch42](./v15.45/case_watch42.csv)

### Opening and award evidence

[filing sources42](./v15.45/filing_sources42.csv) · [filing evidence42](./v15.45/filing_evidence42.csv) · [filing tests42](./v15.45/filing_tests42.csv)

### Archive coverage and recorded changes

[archive files41](./v15.45/archive_files41.csv) · [archive scope41](./v15.45/archive_scope41.csv) · [changes41](./v15.45/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.45/agreement41.csv) · [framework41](./v15.45/framework41.csv) · [case watch41](./v15.45/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.45/filing_sources41.csv) · [filing evidence41](./v15.45/filing_evidence41.csv) · [filing tests41](./v15.45/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.45/archive_files40.csv) · [archive flow40](./v15.45/archive_flow40.csv) · [precision40](./v15.45/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.45/agreement40.csv) · [timing40](./v15.45/timing40.csv) · [case watch40](./v15.45/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.45/filing_sources40.csv) · [filing evidence40](./v15.45/filing_evidence40.csv) · [filing tests40](./v15.45/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.45/survey_sources39.csv) · [survey pages39](./v15.45/survey_pages39.csv) · [survey prices39](./v15.45/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.45/survey_reports39.csv) · [survey checks39](./v15.45/survey_checks39.csv) · [case watch39](./v15.45/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.45/filing_sources39.csv) · [filing evidence39](./v15.45/filing_evidence39.csv) · [filing tests39](./v15.45/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.45/contract_sources38.csv) · [contract prices38](./v15.45/contract_prices38.csv) · [offer check38](./v15.45/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.45/revised_checks38.csv) · [bridge checks38](./v15.45/bridge_checks38.csv) · [case watch38](./v15.45/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.45/filing_sources38.csv) · [filing evidence38](./v15.45/filing_evidence38.csv) · [filing tests38](./v15.45/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.45/book_sources37.csv) · [book lines37](./v15.45/book_lines37.csv) · [book checks37](./v15.45/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.45/budget_paths37.csv) · [price checks37](./v15.45/price_checks37.csv) · [case watch37](./v15.45/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.45/filing_sources37.csv) · [filing evidence37](./v15.45/filing_evidence37.csv) · [filing tests37](./v15.45/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.45/finance_sources36.csv) · [transfer items36](./v15.45/transfer_items36.csv) · [transfer checks36](./v15.45/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.45/deposits36.csv) · [funding tests36](./v15.45/funding_tests36.csv) · [case watch36](./v15.45/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.45/filing_sources36.csv) · [filing evidence36](./v15.45/filing_evidence36.csv) · [filing tests36](./v15.45/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.45/plan_sources35.csv) · [plan lines35](./v15.45/plan_lines35.csv) · [plan totals35](./v15.45/plan_totals35.csv) · [plan bridge35](./v15.45/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.45/filing_guides35.csv) · [filing events35](./v15.45/filing_events35.csv) · [filing tests35](./v15.45/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.45/price_fields35.csv) · [case watch35](./v15.45/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.45/korat_sources34.csv) · [korat assets34](./v15.45/korat_assets34.csv) · [korat months34](./v15.45/korat_months34.csv) · [korat transfer34](./v15.45/korat_transfer34.csv)

[korat splits34](./v15.45/korat_splits34.csv) · [korat timing34](./v15.45/korat_timing34.csv) · [korat delays34](./v15.45/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.45/amount_depreciation34.csv) · [amount sources34](./v15.45/amount_sources34.csv) · [amount timing34](./v15.45/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.45/filing_cases34.csv) · [filing examples34](./v15.45/filing_examples34.csv) · [filing counts34](./v15.45/filing_counts34.csv) · [filing sources34](./v15.45/filing_sources34.csv)

[case watch34](./v15.45/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.45/korat_services33.csv) · [service sets33](./v15.45/service_sets33.csv) · [joint sets33](./v15.45/joint_sets33.csv) · [korat groups33](./v15.45/korat_groups33.csv)

[korat contracts33](./v15.45/korat_contracts33.csv) · [korat sources33](./v15.45/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.45/amount_contracts33.csv) · [amount assets33](./v15.45/amount_assets33.csv) · [amount sources33](./v15.45/amount_sources33.csv) · [amount tests33](./v15.45/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.45/filing_sources33.csv) · [filing forms33](./v15.45/filing_forms33.csv) · [filing lookup33](./v15.45/filing_lookup33.csv) · [filing controls33](./v15.45/filing_controls33.csv)

[case sources33](./v15.45/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.45/amount_sources32.csv) · [amount contracts32](./v15.45/amount_contracts32.csv) · [amount ledger32](./v15.45/amount_ledger32.csv) · [amount tests32](./v15.45/amount_tests32.csv)

[equipment sets32](./v15.45/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.45/filing_panels32.csv) · [filing repeats32](./v15.45/filing_repeats32.csv) · [filing groups32](./v15.45/filing_groups32.csv) · [filing sources32](./v15.45/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.45/order_links32.csv) · [method counts32](./v15.45/method_counts32.csv) · [buyer sources32](./v15.45/buyer_sources32.csv) · [offer rows32](./v15.45/offer_rows32.csv)

[portal lines32](./v15.45/portal_lines32.csv) · [portal files32](./v15.45/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.45/calendar31.csv) · [sheets31](./v15.45/sheets31.csv) · [repeats31](./v15.45/repeats31.csv) · [april31](./v15.45/april31.csv)

[monthly sources31](./v15.45/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.45/filing_types31.csv) · [filing links31](./v15.45/filing_links31.csv) · [filing sources31](./v15.45/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.45/amount_sources31.csv) · [amount tests31](./v15.45/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.45/offer_checks30.csv) · [offer rows30](./v15.45/offer_rows30.csv) · [award notes30](./v15.45/award_notes30.csv) · [buyer files30](./v15.45/buyer_files30.csv)

[matched orders30](./v15.45/matched_orders30.csv) · [comparison tests30](./v15.45/comparison_tests30.csv) · [contract lines30](./v15.45/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.45/filing_tests30.csv) · [filing evidence30](./v15.45/filing_evidence30.csv) · [filing sources30](./v15.45/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.45/source_lines30.csv) · [posting tests30](./v15.45/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.45/security_sources29.csv) · [security bridge29](./v15.45/security_bridge29.csv) · [guarantee cohorts29](./v15.45/guarantee_cohorts29.csv) · [fine controls29](./v15.45/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.45/filing_tests29.csv) · [filing examples29](./v15.45/filing_examples29.csv) · [filing cells29](./v15.45/filing_cells29.csv) · [document views29](./v15.45/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.45/order_chain29.csv) · [reference totals29](./v15.45/reference_totals29.csv) · [prior orders29](./v15.45/prior_orders29.csv) · [ebid terms29](./v15.45/ebid_terms29.csv)

[tender objects29](./v15.45/tender_objects29.csv) · [buyer files29](./v15.45/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.45/buyer_files28.csv) · [buyer scope28](./v15.45/buyer_scope28.csv) · [service terms28](./v15.45/service_terms28.csv) · [price steps28](./v15.45/price_steps28.csv)

[reference tests28](./v15.45/reference_tests28.csv) · [order review28](./v15.45/order_review28.csv) · [offer rows28](./v15.45/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.45/filing_fields28.csv) · [filing shapes28](./v15.45/filing_shapes28.csv) · [filing tests28](./v15.45/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.45/carryover28.csv) · [fine limits28](./v15.45/fine_limits28.csv) · [later entries28](./v15.45/later_entries28.csv) · [release limits28](./v15.45/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.45/filing_files27.csv) · [filing groups27](./v15.45/filing_groups27.csv) · [filing pairs27](./v15.45/filing_pairs27.csv) · [filing matches27](./v15.45/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.45/price_intervals.csv) · [deduction tests](./v15.45/deduction_tests.csv) · [deduction windows](./v15.45/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.45/basis_sources.csv) · [service basis](./v15.45/service_basis.csv) · [selection months](./v15.45/selection_months.csv) · [selection rows](./v15.45/selection_rows.csv)

[selection checks](./v15.45/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.45/filing_controls26.csv) · [filing views](./v15.45/filing_views.csv) · [filing alignment](./v15.45/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.45/posting_limits.csv) · [posting offsets](./v15.45/posting_offsets.csv) · [posting windows](./v15.45/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.45/monthly_crosswalk.csv) · [monthly pool](./v15.45/monthly_pool.csv) · [order sources](./v15.45/order_sources.csv) · [project checks](./v15.45/project_checks.csv)

[candidate checks](./v15.45/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.45/filing_replay.csv) · [filing bounds](./v15.45/filing_bounds.csv) · [filing sources](./v15.45/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.45/clearing_inputs.csv) · [clearing flows](./v15.45/clearing_flows.csv) · [paired balances](./v15.45/paired_balances.csv) · [paired paths](./v15.45/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.45/award_rows.csv) · [document times](./v15.45/document_times.csv) · [link review](./v15.45/link_review.csv) · [archive checks](./v15.45/archive_checks.csv)

[date audit](./v15.45/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.45/opening_floor.csv) · [mask tests](./v15.45/mask_tests.csv) · [mask cases](./v15.45/mask_cases.csv) · [filing guides](./v15.45/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.45/line_tests.csv) · [line matches](./v15.45/line_matches.csv) · [opening tests](./v15.45/opening_tests.csv) · [opening matches](./v15.45/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.45/date_checks.csv) · [outage index](./v15.45/outage_index.csv) · [source clocks](./v15.45/source_clocks.csv) · [package clocks](./v15.45/package_clocks.csv)

[transition sources](./v15.45/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.45/instruments.csv) · [excise notices](./v15.45/excise_notices.csv) · [calendar windows](./v15.45/calendar_windows.csv) · [event routes](./v15.45/event_routes.csv)

[comparison sets](./v15.45/comparison_sets.csv) · [goods manual](./v15.45/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.45/benchmark.csv) · [verified](./v15.45/verified.csv) · [recovery](./v15.45/recovery.csv) · [bids](./v15.45/bids.csv)

[gaps](./v15.45/gaps.csv) · [conflicts](./v15.45/conflicts.csv) · [context](./v15.45/context.csv) · [registers](./v15.45/registers.csv)

[annual](./v15.45/annual.csv) · [agreements](./v15.45/agreements.csv) · [followup](./v15.45/followup.csv) · [field audit](./v15.45/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.45/overlap_inputs.csv) · [overlap checks](./v15.45/overlap_checks.csv) · [overlap stress](./v15.45/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.45/report_check.csv) · [row checks](./v15.45/row_checks.csv) · [row order](./v15.45/row_order.csv) · [collector checks](./v15.45/collector_checks.csv)

[position checks](./v15.45/position_checks.csv) · [hidden prices](./v15.45/hidden_prices.csv) · [filing controls](./v15.45/filing_controls.csv) · [archived roles](./v15.45/archived_roles.csv)

[archived slots](./v15.45/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.45/source_files.csv) · [source parts](./v15.45/source_parts.csv) · [archive coverage](./v15.45/archive_coverage.csv) · [source checks](./v15.45/source_checks.csv)

[document checks](./v15.45/document_checks.csv) · [attachment checks](./v15.45/attachment_checks.csv) · [search refresh](./v15.45/search_refresh.csv) · [case refresh](./v15.45/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.45/service_contracts.csv) · [service returns](./v15.45/service_returns.csv) · [service sample](./v15.45/service_sample.csv) · [annual lines](./v15.45/annual_lines.csv)

[annual parts](./v15.45/annual_parts.csv) · [agency scan](./v15.45/agency_scan.csv) · [agency parts](./v15.45/agency_parts.csv) · [fiscal review](./v15.45/fiscal_review.csv)

[construction files](./v15.45/construction_files.csv) · [cost bids](./v15.45/cost_bids.csv) · [contract fields](./v15.45/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.45/buyer_review.csv) · [buyer pairs](./v15.45/buyer_pairs.csv) · [buyer sources](./v15.45/buyer_sources.csv) · [selection log](./v15.45/selection_log.csv)

[selection controls](./v15.45/selection_controls.csv) · [pair candidates](./v15.45/pair_candidates.csv) · [key checks](./v15.45/key_checks.csv) · [year window](./v15.45/year_window.csv)

[window controls](./v15.45/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.45/date_fields.csv) · [date pairs](./v15.45/date_pairs.csv) · [date rules](./v15.45/date_rules.csv) · [form timing](./v15.45/form_timing.csv)

[legal forms](./v15.45/legal_forms.csv) · [display groups](./v15.45/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.45/monthly_reading.csv) · [schedule index](./v15.45/schedule_index.csv) · [progress](./v15.45/progress.csv) · [drafts](./v15.45/drafts.csv)

[stage check](./v15.45/stage_check.csv) · [stage inputs](./v15.45/stage_inputs.csv) · [stage blocks](./v15.45/stage_blocks.csv) · [stage order](./v15.45/stage_order.csv)

[direction checks](./v15.45/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.45/survey_lines.csv) · [price models](./v15.45/price_models.csv) · [estimate lines](./v15.45/estimate_lines.csv) · [quantity tests](./v15.45/quantity_tests.csv)

[whole fits](./v15.45/whole_fits.csv) · [nearby](./v15.45/nearby.csv) · [k rules](./v15.45/k_rules.csv) · [k months](./v15.45/k_months.csv)

[k ranges](./v15.45/k_ranges.csv) · [candidate prices](./v15.45/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.45/office_periods.csv) · [office refresh](./v15.45/office_refresh.csv) · [office trace](./v15.45/office_trace.csv) · [office choices](./v15.45/office_choices.csv)

[office stocks](./v15.45/office_stocks.csv) · [account checks](./v15.45/account_checks.csv) · [offset limits](./v15.45/offset_limits.csv) · [opening pairs](./v15.45/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.45/stock_paths.csv) · [credit share](./v15.45/credit_share.csv) · [boundary tests](./v15.45/boundary_tests.csv) · [boundary paths](./v15.45/boundary_paths.csv)

[timing checks](./v15.45/timing_checks.csv) · [amount stocks](./v15.45/amount_stocks.csv) · [amount timing](./v15.45/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.45/amount_replay.csv) · [amount bounds](./v15.45/amount_bounds.csv) · [amount relaxation](./v15.45/amount_relaxation.csv) · [amount omissions](./v15.45/amount_omissions.csv)

[amount subsets](./v15.45/amount_subsets.csv) · [amount choices](./v15.45/amount_choices.csv) · [amount witnesses](./v15.45/amount_witnesses.csv)
