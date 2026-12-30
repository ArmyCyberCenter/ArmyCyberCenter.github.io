# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.49/) · [Trace branch balances](https://probing.you/PGE/v15.49/#review49) · [Compare status labels](https://probing.you/PGE/v15.49/#accounts49) · [Inspect filing evidence](https://probing.you/PGE/v15.49/#records49)

## What changed in v15.49 · Evidence through 30 December 2026

**July asset movements have a plausible explanation separate from the May construction entries.** Five net increases in the Nakhon Ratchasima area accounts match two branches’ earlier visible balances, category by category, to the satang. The five amounts total 9,064,298.58. A project-specific transfer voucher is still missing.

[![Earlier branch balances compared with July net movements](./coverage.svg)](https://probing.you/PGE/v15.49/#review49)

Amounts are in Thai baht.

### Bua Yai · Distinguishing branch assets from construction entries

Compare column O in the September 2019 reports for [Bua Yai](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzy2/~edisp/uatucm366321.xls) and [Si Khio](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzy2/~edisp/uatucm366329.xls) with debits minus credits on [pages 2–3 of the July 2020 report](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408426.pdf#page=2). A blank is an absent display line. Only reported values enter the sum.

| Asset class | Visible branch balances | July net increase |
|---|---:|---:|
| Office buildings | 6,314,830.32 | 6,314,830.32 |
| Other buildings | 487,387.26 | 487,387.26 |
| Structures | 1,233,757.18 | 1,233,757.18 |
| Office equipment | 1,018,157.15 | 1,018,157.15 |
| Electrical equipment | 10,166.67 | 10,166.67 |

These five classes match the scope of the earlier [May comparison](./v15.49/korat_transfer34.csv). Of [all ten classes](./v15.49/branches49.csv), seven match in July. The office buildings balance is visible in Si Khio’s report, while the electrical amount is visible in Bua Yai’s. A net balance match does not establish that the assets were transferred or that either contract price was changed. The difference between the DGA amount and printed summary remains 85,926.83.

### Ban Phue · More than one date fits

The [June 2023 area report](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntay/~edisp/uatucm502179.pdf#page=2) and [September report](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nte0/~edisp/uatucm514795.pdf#page=2) show structures at 647,146.94 and 4,284,074.05. Subtracting the respective year-to-date expenses from accumulated depreciation gives 24,673.32 and 29,057.52. Treating the difference as a comparable additional group of assets implies 4,384.20 of carried depreciation. This assumption could fail if reporting scope or other adjustments differ.

Under a 25-year life, 365 days per year, zero salvage and inclusive days through 30 September 2022, a single start on 20 September gives 4,384.24. Splitting the gross difference between 1,731,852.28 starting on 9 September and 1,905,074.83 starting on 30 September gives exactly 4,384.20. Among 231 date pairs within that September window, 120 permit at least one exact allocation. The [scenario table](./v15.49/timing49.csv) and checker show why depreciation cannot identify a unique start or acceptance date. No signed reconciliation for 574,613.72 was found.

### Status labels across 695 projects

The [source register](./v15.49/status_sources49.csv) contains 696 DGA project-year checks and 695 ACT lookups. One project appears in two fiscal years. The DGA responses match their earlier digests. The ACT records include existing same-day snapshots and new lookups. Of 695 ACT summaries, 656 were available and 39 returned HTTP 404. An unavailable summary has no inferred status.

Nine projects have multiple contract rows. One other project has its recorded end before its signing date. Of the remaining 685 projects, 659 had a scheduled end before 30 December 2026. Of those, 620 still carried the DGA contract label “In Progress” and 39 “Contract Ended.” The ACT project labels for those same 659 are 292 in progress, 314 contract or purchase order prepared, 20 ended and 33 unavailable.

A scheduled end is a date field. A returned status does not certify acceptance, lateness, payment or closure. In particular, Ban Phue and toner have [recorded delivery dates](./v15.49/progress.csv) and still carry the progress label. The comparison covers this selected benchmark only. See [individual project fields](./v15.49/status_pairs49.csv), [group counts](./v15.49/status_groups49.csv) and [31 repeat checks](./v15.49/case_watch49.csv).

### What could supply the missing quotations?

**Sa Kaeo.** The [2018 agency appeal checklist](https://acfs-backend.acfs.go.th/storage/regulations-to-operations/1b-55-%E0%B8%81%E0%B8%84(%E0%B8%81%E0%B8%AD%E0%B8%A3)%20%E0%B8%A7124%20%E0%B8%A5%E0%B8%A709.03.61.pdf#page=5) calls for copies of every quotation or price proposal. The form distinguishes the number submitting from the number qualifying. An appeal package could provide evidence if it exists. We found no public record establishing an appeal. The notice date and area listing differ by a day. Neither establishes the controlling publication time. Eight bidders, seven visible prices and an opening gap of 71,400.00 remain to be reconciled.

**Toner.** In the [annual workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx), sheet ซื้อ-จ้าง, P94 matches the project and the row confirms 15,728,800.00. The saved filter leaves 163 of 223 detail rows visible. These 163 entries match the sequence on [PDF pages 9–10](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm4/~edisp/uatucm538381.pdf#page=9), including a repeated identifier. Toner is among the 60 filtered rows. This describes coverage and does not establish how the PDF was made. The workbook date serials decode to 1966 despite the 2023 DGA dates. Neither the annual row nor its visibility identifies the missing submitter or resolves 2,450.00.

[16 filing sources](./v15.49/filing_sources49.csv) · [22 observations](./v15.49/filing_evidence49.csv) · [22 checks](./v15.49/filing_tests49.csv)

All four cases remain open. The amounts are in baht. The comparisons do not establish misconduct, collusion or financial loss.

## What changed in v15.48 · Previous release

[Version 15.48](./v15.48/) compared ACT and DGA amounts for 274 retained registers and tested alternative asset classifications. This version expands the status comparison and separates branch balances from project amounts.


## Scope and reproduction

In the [wider historical Excise sample](./v15.49/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 365 tables from v15.48 are unchanged. Fields ending in `_satang` use integer satang. Keep all 374 CSVs, the [verification script](./v15.49/check_snapshot.py) and the [hash list](./v15.49/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.49/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.49/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Account movements and dates

[branches49](./v15.49/branches49.csv) · [timing49](./v15.49/timing49.csv) · [case watch49](./v15.49/case_watch49.csv)

### Contract labels and end dates

[status sources49](./v15.49/status_sources49.csv) · [status pairs49](./v15.49/status_pairs49.csv) · [status groups49](./v15.49/status_groups49.csv)

### Filing and annual coverage

[filing sources49](./v15.49/filing_sources49.csv) · [filing evidence49](./v15.49/filing_evidence49.csv) · [filing tests49](./v15.49/filing_tests49.csv)

### Coverage and comparisons

[observed48](./v15.49/observed48.csv) · [alignment48](./v15.49/alignment48.csv) · [cohorts48](./v15.49/cohorts48.csv)

### Accounting checks and case records

[bounds48](./v15.49/bounds48.csv) · [cases48](./v15.49/cases48.csv) · [case watch48](./v15.49/case_watch48.csv)

### Filing calendars

[filing sources48](./v15.49/filing_sources48.csv) · [filing evidence48](./v15.49/filing_evidence48.csv) · [filing tests48](./v15.49/filing_tests48.csv)

### Source checks and examples

[lookup47](./v15.49/lookup47.csv) · [cases47](./v15.49/cases47.csv) · [case watch47](./v15.49/case_watch47.csv)

### Price stages and thresholds

[pathways47](./v15.49/pathways47.csv) · [switch47](./v15.49/switch47.csv) · [levels47](./v15.49/levels47.csv)

### Filing terms and observations

[filing sources47](./v15.49/filing_sources47.csv) · [filing evidence47](./v15.49/filing_evidence47.csv) · [filing tests47](./v15.49/filing_tests47.csv)

### Price comparisons

[amount parts46](./v15.49/amount_parts46.csv) · [checks46](./v15.49/checks46.csv) · [case watch46](./v15.49/case_watch46.csv)

### Checks by project and collection

[bins46](./v15.49/bins46.csv) · [omission46](./v15.49/omission46.csv) · [residual46](./v15.49/residual46.csv)

### Opening procedure

[filing sources46](./v15.49/filing_sources46.csv) · [filing evidence46](./v15.49/filing_evidence46.csv) · [filing tests46](./v15.49/filing_tests46.csv)

### Annual collections and case comparisons

[inventory45](./v15.49/inventory45.csv) · [years45](./v15.49/years45.csv) · [cases45](./v15.49/cases45.csv)

### Expanded control searches

[candidates45](./v15.49/candidates45.csv) · [comparison45](./v15.49/comparison45.csv) · [case watch45](./v15.49/case_watch45.csv)

### Document clocks and receipt checks

[filing sources45](./v15.49/filing_sources45.csv) · [filing evidence45](./v15.49/filing_evidence45.csv) · [filing tests45](./v15.49/filing_tests45.csv)

### Reference checks and controls

[reference files44](./v15.49/reference_files44.csv) · [reference rows44](./v15.49/reference_rows44.csv) · [reference counts44](./v15.49/reference_counts44.csv)

### Historic comparisons and missing reports

[case refs44](./v15.49/case_refs44.csv) · [bounds44](./v15.49/bounds44.csv) · [case watch44](./v15.49/case_watch44.csv)

### Filing and notice evidence

[filing sources44](./v15.49/filing_sources44.csv) · [filing evidence44](./v15.49/filing_evidence44.csv) · [filing tests44](./v15.49/filing_tests44.csv)

### Changed prices and selection

[change sources42](./v15.49/change_sources42.csv) · [linkage42](./v15.49/linkage42.csv) · [change counts42](./v15.49/change_counts42.csv)

### Amounts and response checks

[case prices42](./v15.49/case_prices42.csv) · [case checks42](./v15.49/case_checks42.csv) · [case watch42](./v15.49/case_watch42.csv)

### Opening and award evidence

[filing sources42](./v15.49/filing_sources42.csv) · [filing evidence42](./v15.49/filing_evidence42.csv) · [filing tests42](./v15.49/filing_tests42.csv)

### Archive coverage and recorded changes

[archive files41](./v15.49/archive_files41.csv) · [archive scope41](./v15.49/archive_scope41.csv) · [changes41](./v15.49/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.49/agreement41.csv) · [framework41](./v15.49/framework41.csv) · [case watch41](./v15.49/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.49/filing_sources41.csv) · [filing evidence41](./v15.49/filing_evidence41.csv) · [filing tests41](./v15.49/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.49/archive_files40.csv) · [archive flow40](./v15.49/archive_flow40.csv) · [precision40](./v15.49/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.49/agreement40.csv) · [timing40](./v15.49/timing40.csv) · [case watch40](./v15.49/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.49/filing_sources40.csv) · [filing evidence40](./v15.49/filing_evidence40.csv) · [filing tests40](./v15.49/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.49/survey_sources39.csv) · [survey pages39](./v15.49/survey_pages39.csv) · [survey prices39](./v15.49/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.49/survey_reports39.csv) · [survey checks39](./v15.49/survey_checks39.csv) · [case watch39](./v15.49/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.49/filing_sources39.csv) · [filing evidence39](./v15.49/filing_evidence39.csv) · [filing tests39](./v15.49/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.49/contract_sources38.csv) · [contract prices38](./v15.49/contract_prices38.csv) · [offer check38](./v15.49/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.49/revised_checks38.csv) · [bridge checks38](./v15.49/bridge_checks38.csv) · [case watch38](./v15.49/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.49/filing_sources38.csv) · [filing evidence38](./v15.49/filing_evidence38.csv) · [filing tests38](./v15.49/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.49/book_sources37.csv) · [book lines37](./v15.49/book_lines37.csv) · [book checks37](./v15.49/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.49/budget_paths37.csv) · [price checks37](./v15.49/price_checks37.csv) · [case watch37](./v15.49/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.49/filing_sources37.csv) · [filing evidence37](./v15.49/filing_evidence37.csv) · [filing tests37](./v15.49/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.49/finance_sources36.csv) · [transfer items36](./v15.49/transfer_items36.csv) · [transfer checks36](./v15.49/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.49/deposits36.csv) · [funding tests36](./v15.49/funding_tests36.csv) · [case watch36](./v15.49/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.49/filing_sources36.csv) · [filing evidence36](./v15.49/filing_evidence36.csv) · [filing tests36](./v15.49/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.49/plan_sources35.csv) · [plan lines35](./v15.49/plan_lines35.csv) · [plan totals35](./v15.49/plan_totals35.csv) · [plan bridge35](./v15.49/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.49/filing_guides35.csv) · [filing events35](./v15.49/filing_events35.csv) · [filing tests35](./v15.49/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.49/price_fields35.csv) · [case watch35](./v15.49/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.49/korat_sources34.csv) · [korat assets34](./v15.49/korat_assets34.csv) · [korat months34](./v15.49/korat_months34.csv) · [korat transfer34](./v15.49/korat_transfer34.csv)

[korat splits34](./v15.49/korat_splits34.csv) · [korat timing34](./v15.49/korat_timing34.csv) · [korat delays34](./v15.49/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.49/amount_depreciation34.csv) · [amount sources34](./v15.49/amount_sources34.csv) · [amount timing34](./v15.49/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.49/filing_cases34.csv) · [filing examples34](./v15.49/filing_examples34.csv) · [filing counts34](./v15.49/filing_counts34.csv) · [filing sources34](./v15.49/filing_sources34.csv)

[case watch34](./v15.49/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.49/korat_services33.csv) · [service sets33](./v15.49/service_sets33.csv) · [joint sets33](./v15.49/joint_sets33.csv) · [korat groups33](./v15.49/korat_groups33.csv)

[korat contracts33](./v15.49/korat_contracts33.csv) · [korat sources33](./v15.49/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.49/amount_contracts33.csv) · [amount assets33](./v15.49/amount_assets33.csv) · [amount sources33](./v15.49/amount_sources33.csv) · [amount tests33](./v15.49/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.49/filing_sources33.csv) · [filing forms33](./v15.49/filing_forms33.csv) · [filing lookup33](./v15.49/filing_lookup33.csv) · [filing controls33](./v15.49/filing_controls33.csv)

[case sources33](./v15.49/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.49/amount_sources32.csv) · [amount contracts32](./v15.49/amount_contracts32.csv) · [amount ledger32](./v15.49/amount_ledger32.csv) · [amount tests32](./v15.49/amount_tests32.csv)

[equipment sets32](./v15.49/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.49/filing_panels32.csv) · [filing repeats32](./v15.49/filing_repeats32.csv) · [filing groups32](./v15.49/filing_groups32.csv) · [filing sources32](./v15.49/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.49/order_links32.csv) · [method counts32](./v15.49/method_counts32.csv) · [buyer sources32](./v15.49/buyer_sources32.csv) · [offer rows32](./v15.49/offer_rows32.csv)

[portal lines32](./v15.49/portal_lines32.csv) · [portal files32](./v15.49/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.49/calendar31.csv) · [sheets31](./v15.49/sheets31.csv) · [repeats31](./v15.49/repeats31.csv) · [april31](./v15.49/april31.csv)

[monthly sources31](./v15.49/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.49/filing_types31.csv) · [filing links31](./v15.49/filing_links31.csv) · [filing sources31](./v15.49/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.49/amount_sources31.csv) · [amount tests31](./v15.49/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.49/offer_checks30.csv) · [offer rows30](./v15.49/offer_rows30.csv) · [award notes30](./v15.49/award_notes30.csv) · [buyer files30](./v15.49/buyer_files30.csv)

[matched orders30](./v15.49/matched_orders30.csv) · [comparison tests30](./v15.49/comparison_tests30.csv) · [contract lines30](./v15.49/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.49/filing_tests30.csv) · [filing evidence30](./v15.49/filing_evidence30.csv) · [filing sources30](./v15.49/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.49/source_lines30.csv) · [posting tests30](./v15.49/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.49/security_sources29.csv) · [security bridge29](./v15.49/security_bridge29.csv) · [guarantee cohorts29](./v15.49/guarantee_cohorts29.csv) · [fine controls29](./v15.49/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.49/filing_tests29.csv) · [filing examples29](./v15.49/filing_examples29.csv) · [filing cells29](./v15.49/filing_cells29.csv) · [document views29](./v15.49/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.49/order_chain29.csv) · [reference totals29](./v15.49/reference_totals29.csv) · [prior orders29](./v15.49/prior_orders29.csv) · [ebid terms29](./v15.49/ebid_terms29.csv)

[tender objects29](./v15.49/tender_objects29.csv) · [buyer files29](./v15.49/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.49/buyer_files28.csv) · [buyer scope28](./v15.49/buyer_scope28.csv) · [service terms28](./v15.49/service_terms28.csv) · [price steps28](./v15.49/price_steps28.csv)

[reference tests28](./v15.49/reference_tests28.csv) · [order review28](./v15.49/order_review28.csv) · [offer rows28](./v15.49/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.49/filing_fields28.csv) · [filing shapes28](./v15.49/filing_shapes28.csv) · [filing tests28](./v15.49/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.49/carryover28.csv) · [fine limits28](./v15.49/fine_limits28.csv) · [later entries28](./v15.49/later_entries28.csv) · [release limits28](./v15.49/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.49/filing_files27.csv) · [filing groups27](./v15.49/filing_groups27.csv) · [filing pairs27](./v15.49/filing_pairs27.csv) · [filing matches27](./v15.49/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.49/price_intervals.csv) · [deduction tests](./v15.49/deduction_tests.csv) · [deduction windows](./v15.49/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.49/basis_sources.csv) · [service basis](./v15.49/service_basis.csv) · [selection months](./v15.49/selection_months.csv) · [selection rows](./v15.49/selection_rows.csv)

[selection checks](./v15.49/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.49/filing_controls26.csv) · [filing views](./v15.49/filing_views.csv) · [filing alignment](./v15.49/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.49/posting_limits.csv) · [posting offsets](./v15.49/posting_offsets.csv) · [posting windows](./v15.49/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.49/monthly_crosswalk.csv) · [monthly pool](./v15.49/monthly_pool.csv) · [order sources](./v15.49/order_sources.csv) · [project checks](./v15.49/project_checks.csv)

[candidate checks](./v15.49/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.49/filing_replay.csv) · [filing bounds](./v15.49/filing_bounds.csv) · [filing sources](./v15.49/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.49/clearing_inputs.csv) · [clearing flows](./v15.49/clearing_flows.csv) · [paired balances](./v15.49/paired_balances.csv) · [paired paths](./v15.49/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.49/award_rows.csv) · [document times](./v15.49/document_times.csv) · [link review](./v15.49/link_review.csv) · [archive checks](./v15.49/archive_checks.csv)

[date audit](./v15.49/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.49/opening_floor.csv) · [mask tests](./v15.49/mask_tests.csv) · [mask cases](./v15.49/mask_cases.csv) · [filing guides](./v15.49/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.49/line_tests.csv) · [line matches](./v15.49/line_matches.csv) · [opening tests](./v15.49/opening_tests.csv) · [opening matches](./v15.49/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.49/date_checks.csv) · [outage index](./v15.49/outage_index.csv) · [source clocks](./v15.49/source_clocks.csv) · [package clocks](./v15.49/package_clocks.csv)

[transition sources](./v15.49/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.49/instruments.csv) · [excise notices](./v15.49/excise_notices.csv) · [calendar windows](./v15.49/calendar_windows.csv) · [event routes](./v15.49/event_routes.csv)

[comparison sets](./v15.49/comparison_sets.csv) · [goods manual](./v15.49/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.49/benchmark.csv) · [verified](./v15.49/verified.csv) · [recovery](./v15.49/recovery.csv) · [bids](./v15.49/bids.csv)

[gaps](./v15.49/gaps.csv) · [conflicts](./v15.49/conflicts.csv) · [context](./v15.49/context.csv) · [registers](./v15.49/registers.csv)

[annual](./v15.49/annual.csv) · [agreements](./v15.49/agreements.csv) · [followup](./v15.49/followup.csv) · [field audit](./v15.49/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.49/overlap_inputs.csv) · [overlap checks](./v15.49/overlap_checks.csv) · [overlap stress](./v15.49/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.49/report_check.csv) · [row checks](./v15.49/row_checks.csv) · [row order](./v15.49/row_order.csv) · [collector checks](./v15.49/collector_checks.csv)

[position checks](./v15.49/position_checks.csv) · [hidden prices](./v15.49/hidden_prices.csv) · [filing controls](./v15.49/filing_controls.csv) · [archived roles](./v15.49/archived_roles.csv)

[archived slots](./v15.49/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.49/source_files.csv) · [source parts](./v15.49/source_parts.csv) · [archive coverage](./v15.49/archive_coverage.csv) · [source checks](./v15.49/source_checks.csv)

[document checks](./v15.49/document_checks.csv) · [attachment checks](./v15.49/attachment_checks.csv) · [search refresh](./v15.49/search_refresh.csv) · [case refresh](./v15.49/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.49/service_contracts.csv) · [service returns](./v15.49/service_returns.csv) · [service sample](./v15.49/service_sample.csv) · [annual lines](./v15.49/annual_lines.csv)

[annual parts](./v15.49/annual_parts.csv) · [agency scan](./v15.49/agency_scan.csv) · [agency parts](./v15.49/agency_parts.csv) · [fiscal review](./v15.49/fiscal_review.csv)

[construction files](./v15.49/construction_files.csv) · [cost bids](./v15.49/cost_bids.csv) · [contract fields](./v15.49/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.49/buyer_review.csv) · [buyer pairs](./v15.49/buyer_pairs.csv) · [buyer sources](./v15.49/buyer_sources.csv) · [selection log](./v15.49/selection_log.csv)

[selection controls](./v15.49/selection_controls.csv) · [pair candidates](./v15.49/pair_candidates.csv) · [key checks](./v15.49/key_checks.csv) · [year window](./v15.49/year_window.csv)

[window controls](./v15.49/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.49/date_fields.csv) · [date pairs](./v15.49/date_pairs.csv) · [date rules](./v15.49/date_rules.csv) · [form timing](./v15.49/form_timing.csv)

[legal forms](./v15.49/legal_forms.csv) · [display groups](./v15.49/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.49/monthly_reading.csv) · [schedule index](./v15.49/schedule_index.csv) · [progress](./v15.49/progress.csv) · [drafts](./v15.49/drafts.csv)

[stage check](./v15.49/stage_check.csv) · [stage inputs](./v15.49/stage_inputs.csv) · [stage blocks](./v15.49/stage_blocks.csv) · [stage order](./v15.49/stage_order.csv)

[direction checks](./v15.49/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.49/survey_lines.csv) · [price models](./v15.49/price_models.csv) · [estimate lines](./v15.49/estimate_lines.csv) · [quantity tests](./v15.49/quantity_tests.csv)

[whole fits](./v15.49/whole_fits.csv) · [nearby](./v15.49/nearby.csv) · [k rules](./v15.49/k_rules.csv) · [k months](./v15.49/k_months.csv)

[k ranges](./v15.49/k_ranges.csv) · [candidate prices](./v15.49/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.49/office_periods.csv) · [office refresh](./v15.49/office_refresh.csv) · [office trace](./v15.49/office_trace.csv) · [office choices](./v15.49/office_choices.csv)

[office stocks](./v15.49/office_stocks.csv) · [account checks](./v15.49/account_checks.csv) · [offset limits](./v15.49/offset_limits.csv) · [opening pairs](./v15.49/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.49/stock_paths.csv) · [credit share](./v15.49/credit_share.csv) · [boundary tests](./v15.49/boundary_tests.csv) · [boundary paths](./v15.49/boundary_paths.csv)

[timing checks](./v15.49/timing_checks.csv) · [amount stocks](./v15.49/amount_stocks.csv) · [amount timing](./v15.49/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.49/amount_replay.csv) · [amount bounds](./v15.49/amount_bounds.csv) · [amount relaxation](./v15.49/amount_relaxation.csv) · [amount omissions](./v15.49/amount_omissions.csv)

[amount subsets](./v15.49/amount_subsets.csv) · [amount choices](./v15.49/amount_choices.csv) · [amount witnesses](./v15.49/amount_witnesses.csv)
