# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.50/) · [Test payment splits](https://probing.you/PGE/v15.50/#review50) · [Compare project status](https://probing.you/PGE/v15.50/#accounts50) · [Check annual accounts](https://probing.you/PGE/v15.50/#records50)

## What changed in v15.50 · Evidence through 30 December 2026

**Four cases remain open.** Exact arithmetic can rule out a proposed explanation. It cannot tell us which work a payment covered or who filed a bid. The comparisons below do not establish collusion, loss or wrongdoing. All amounts are Thai baht.

[![Two contract differences and how a payment split changes the arithmetic](./coverage.svg)](https://probing.you/PGE/v15.50/#review50)

### What does a price match establish?

[Excise guidance, pp. 1–3 and 6](https://www.excise.go.th/cs/groups/public/documents/document/mjaw/mti2/~edisp/webportal16200126173.pdf) separates work categories. The Budget Bureau handbook on construction price adjustments (pp. 18–20) distinguishes concrete and steel by weight and description. The guidance does not establish which items qualified in either project. A claim receipt and a later accounting entry document different events.

We tested [16 estimated payments](./v15.50/blocks50.csv). Using one formula per payment, none of [24 scenarios](./v15.50/counter50.csv) hits its target. We allowed one, four or six work types, recorded months or months in order with the last fixed, and either no cap or the lower of due and later indices after the due month. In the scenario CSV, assignment counts use comma grouping inside quoted fields. The lower cap is a sensitivity assumption. Submission months stand in for price bases. We truncate ratios and weighted terms to three decimals, apply only the movement beyond four percent in the tested direction and round half up per payment.

The [remainder test](./v15.50/arithmetic50.csv) explains the misses. Except for payments 1 and 7, every modeled adjustment is a multiple of 405.44 at Bua Yai or 567.80 at Ban Phue. Even allowing every integer rate in thousandths through the tested maximum on those two exceptions leaves a nonzero remainder. [Dividing one payment](./v15.50/split50.csv) removes that constraint.

**Bua Yai.** The project service shows 9,881,330.00 and the printed summary shows 9,795,403.17. None of the four core work types yields a recovery. A hypothetical steel portion of 1,481,497.07 at 58 per thousand reproduces the 85,926.83 difference. Seventeen adjacent satang allocations work. No record assigns that amount to steel.

**Ban Phue.** The comparison is 14,165,499.65 against 13,590,885.93. The difference remains 574,613.72. A [May area debit, p. 9](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntax/~edisp/uatucm501858.pdf#page=9) of 177,877.44 lacks a project key. One illustrative split of the April payment applies 31 per thousand to 852,850.65 and zero to 282,749.35. Adding the 151,439.07 modeled for other payments matches the debit. Thirty-two allocations fit. This does not reconcile the contract. Both cases still need signed changes, itemized quantities, acceptance records and final calculations.

### Does source agreement depend on the selected records?

Among 695 projects the DGA and ACT project labels agree in 269 of 274 with a retained opening register and 61 of 421 without one. There are 39 unavailable ACT results and one other project with two DGA fiscal years. Counting unknowns in opposite directions bounds the difference at 75.13 to 85.15 percentage points, higher with a register. In [16 shared year and method groups](./v15.50/strata50.csv) covering 623 projects, weighting both groups by the same combined project counts gives 79.38 to 90.94 points. Bounds are rounded. These are descriptive comparisons of [recorded statuses](./v15.50/status_pairs49.csv). Shared upstream data and the selection of registers preclude treating agreement as independent verification of completion. [All 31 repeat checks](./v15.50/case_watch50.csv) returned the prior bytes.

### What can an annual report confirm?

**Sa Kaeo.** The [24-item schedule](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzg5/~edisp/uatucm389764.pdf) matches its [cover memo](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzky/~edisp/uatucm392780.pdf) at 218,178,295 spent. The [area index](https://www.excise.go.th/excise2017/NEWS/SKR1/index.htm) lists September without a link for fiscal 2019. Neither supplies the missing receipt. Eight filings, seven visible prices and a difference of 71,400.00 remain.

**Toner.** The [annual workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx) contains 16 numeric e-bidding cells totaling 985,186,465 and five text cells with two amounts each totaling 209,983,000. Together they reproduce [table 3, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm4/~edisp/uatucm538381.pdf#page=5) at 1,195,169,465. The workbook summary is 564,960 higher. Holding prices fixed, no single change and only one pair among 222,777 two-row changes reproduces the four summary counts and amounts. DGA supports the original classifications at rows 86 and 171. No record was reclassified. Two filings, one visible price and a difference of 2,450.00 remain.

Both cases require an individual filing receipt or original opening entry linking the submitter and price. See [sources](./v15.50/filing_sources50.csv), [observations](./v15.50/filing_evidence50.csv) and [tests](./v15.50/filing_tests50.csv).

## What changed in v15.49 · Previous release

[Version 15.49](./v15.49/) compared branch balances, end dates and the coverage of annual reports.


## Scope and reproduction

In the [wider historical Excise sample](./v15.50/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 374 tables from v15.49 are unchanged. Fields ending in `_satang` use integer satang. Keep all 383 CSVs, the [verification script](./v15.50/check_snapshot.py) and the [hash list](./v15.50/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.50/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.50/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Price adjustments and split payments

[blocks50](./v15.50/blocks50.csv) · [counter50](./v15.50/counter50.csv) · [arithmetic50](./v15.50/arithmetic50.csv) · [split50](./v15.50/split50.csv)

### Status comparisons and rechecks

[strata50](./v15.50/strata50.csv) · [case watch50](./v15.50/case_watch50.csv)

### Annual totals and receipt evidence

[filing sources50](./v15.50/filing_sources50.csv) · [filing evidence50](./v15.50/filing_evidence50.csv) · [filing tests50](./v15.50/filing_tests50.csv)

### Account movements and dates

[branches49](./v15.50/branches49.csv) · [timing49](./v15.50/timing49.csv) · [case watch49](./v15.50/case_watch49.csv)

### Contract labels and end dates

[status sources49](./v15.50/status_sources49.csv) · [status pairs49](./v15.50/status_pairs49.csv) · [status groups49](./v15.50/status_groups49.csv)

### Filing and annual coverage

[filing sources49](./v15.50/filing_sources49.csv) · [filing evidence49](./v15.50/filing_evidence49.csv) · [filing tests49](./v15.50/filing_tests49.csv)

### Coverage and comparisons

[observed48](./v15.50/observed48.csv) · [alignment48](./v15.50/alignment48.csv) · [cohorts48](./v15.50/cohorts48.csv)

### Accounting checks and case records

[bounds48](./v15.50/bounds48.csv) · [cases48](./v15.50/cases48.csv) · [case watch48](./v15.50/case_watch48.csv)

### Filing calendars

[filing sources48](./v15.50/filing_sources48.csv) · [filing evidence48](./v15.50/filing_evidence48.csv) · [filing tests48](./v15.50/filing_tests48.csv)

### Source checks and examples

[lookup47](./v15.50/lookup47.csv) · [cases47](./v15.50/cases47.csv) · [case watch47](./v15.50/case_watch47.csv)

### Price stages and thresholds

[pathways47](./v15.50/pathways47.csv) · [switch47](./v15.50/switch47.csv) · [levels47](./v15.50/levels47.csv)

### Filing terms and observations

[filing sources47](./v15.50/filing_sources47.csv) · [filing evidence47](./v15.50/filing_evidence47.csv) · [filing tests47](./v15.50/filing_tests47.csv)

### Price comparisons

[amount parts46](./v15.50/amount_parts46.csv) · [checks46](./v15.50/checks46.csv) · [case watch46](./v15.50/case_watch46.csv)

### Checks by project and collection

[bins46](./v15.50/bins46.csv) · [omission46](./v15.50/omission46.csv) · [residual46](./v15.50/residual46.csv)

### Opening procedure

[filing sources46](./v15.50/filing_sources46.csv) · [filing evidence46](./v15.50/filing_evidence46.csv) · [filing tests46](./v15.50/filing_tests46.csv)

### Annual collections and case comparisons

[inventory45](./v15.50/inventory45.csv) · [years45](./v15.50/years45.csv) · [cases45](./v15.50/cases45.csv)

### Expanded control searches

[candidates45](./v15.50/candidates45.csv) · [comparison45](./v15.50/comparison45.csv) · [case watch45](./v15.50/case_watch45.csv)

### Document clocks and receipt checks

[filing sources45](./v15.50/filing_sources45.csv) · [filing evidence45](./v15.50/filing_evidence45.csv) · [filing tests45](./v15.50/filing_tests45.csv)

### Reference checks and controls

[reference files44](./v15.50/reference_files44.csv) · [reference rows44](./v15.50/reference_rows44.csv) · [reference counts44](./v15.50/reference_counts44.csv)

### Historic comparisons and missing reports

[case refs44](./v15.50/case_refs44.csv) · [bounds44](./v15.50/bounds44.csv) · [case watch44](./v15.50/case_watch44.csv)

### Filing and notice evidence

[filing sources44](./v15.50/filing_sources44.csv) · [filing evidence44](./v15.50/filing_evidence44.csv) · [filing tests44](./v15.50/filing_tests44.csv)

### Changed prices and selection

[change sources42](./v15.50/change_sources42.csv) · [linkage42](./v15.50/linkage42.csv) · [change counts42](./v15.50/change_counts42.csv)

### Amounts and response checks

[case prices42](./v15.50/case_prices42.csv) · [case checks42](./v15.50/case_checks42.csv) · [case watch42](./v15.50/case_watch42.csv)

### Opening and award evidence

[filing sources42](./v15.50/filing_sources42.csv) · [filing evidence42](./v15.50/filing_evidence42.csv) · [filing tests42](./v15.50/filing_tests42.csv)

### Archive coverage and recorded changes

[archive files41](./v15.50/archive_files41.csv) · [archive scope41](./v15.50/archive_scope41.csv) · [changes41](./v15.50/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.50/agreement41.csv) · [framework41](./v15.50/framework41.csv) · [case watch41](./v15.50/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.50/filing_sources41.csv) · [filing evidence41](./v15.50/filing_evidence41.csv) · [filing tests41](./v15.50/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.50/archive_files40.csv) · [archive flow40](./v15.50/archive_flow40.csv) · [precision40](./v15.50/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.50/agreement40.csv) · [timing40](./v15.50/timing40.csv) · [case watch40](./v15.50/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.50/filing_sources40.csv) · [filing evidence40](./v15.50/filing_evidence40.csv) · [filing tests40](./v15.50/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.50/survey_sources39.csv) · [survey pages39](./v15.50/survey_pages39.csv) · [survey prices39](./v15.50/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.50/survey_reports39.csv) · [survey checks39](./v15.50/survey_checks39.csv) · [case watch39](./v15.50/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.50/filing_sources39.csv) · [filing evidence39](./v15.50/filing_evidence39.csv) · [filing tests39](./v15.50/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.50/contract_sources38.csv) · [contract prices38](./v15.50/contract_prices38.csv) · [offer check38](./v15.50/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.50/revised_checks38.csv) · [bridge checks38](./v15.50/bridge_checks38.csv) · [case watch38](./v15.50/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.50/filing_sources38.csv) · [filing evidence38](./v15.50/filing_evidence38.csv) · [filing tests38](./v15.50/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.50/book_sources37.csv) · [book lines37](./v15.50/book_lines37.csv) · [book checks37](./v15.50/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.50/budget_paths37.csv) · [price checks37](./v15.50/price_checks37.csv) · [case watch37](./v15.50/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.50/filing_sources37.csv) · [filing evidence37](./v15.50/filing_evidence37.csv) · [filing tests37](./v15.50/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.50/finance_sources36.csv) · [transfer items36](./v15.50/transfer_items36.csv) · [transfer checks36](./v15.50/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.50/deposits36.csv) · [funding tests36](./v15.50/funding_tests36.csv) · [case watch36](./v15.50/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.50/filing_sources36.csv) · [filing evidence36](./v15.50/filing_evidence36.csv) · [filing tests36](./v15.50/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.50/plan_sources35.csv) · [plan lines35](./v15.50/plan_lines35.csv) · [plan totals35](./v15.50/plan_totals35.csv) · [plan bridge35](./v15.50/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.50/filing_guides35.csv) · [filing events35](./v15.50/filing_events35.csv) · [filing tests35](./v15.50/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.50/price_fields35.csv) · [case watch35](./v15.50/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.50/korat_sources34.csv) · [korat assets34](./v15.50/korat_assets34.csv) · [korat months34](./v15.50/korat_months34.csv) · [korat transfer34](./v15.50/korat_transfer34.csv)

[korat splits34](./v15.50/korat_splits34.csv) · [korat timing34](./v15.50/korat_timing34.csv) · [korat delays34](./v15.50/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.50/amount_depreciation34.csv) · [amount sources34](./v15.50/amount_sources34.csv) · [amount timing34](./v15.50/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.50/filing_cases34.csv) · [filing examples34](./v15.50/filing_examples34.csv) · [filing counts34](./v15.50/filing_counts34.csv) · [filing sources34](./v15.50/filing_sources34.csv)

[case watch34](./v15.50/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.50/korat_services33.csv) · [service sets33](./v15.50/service_sets33.csv) · [joint sets33](./v15.50/joint_sets33.csv) · [korat groups33](./v15.50/korat_groups33.csv)

[korat contracts33](./v15.50/korat_contracts33.csv) · [korat sources33](./v15.50/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.50/amount_contracts33.csv) · [amount assets33](./v15.50/amount_assets33.csv) · [amount sources33](./v15.50/amount_sources33.csv) · [amount tests33](./v15.50/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.50/filing_sources33.csv) · [filing forms33](./v15.50/filing_forms33.csv) · [filing lookup33](./v15.50/filing_lookup33.csv) · [filing controls33](./v15.50/filing_controls33.csv)

[case sources33](./v15.50/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.50/amount_sources32.csv) · [amount contracts32](./v15.50/amount_contracts32.csv) · [amount ledger32](./v15.50/amount_ledger32.csv) · [amount tests32](./v15.50/amount_tests32.csv)

[equipment sets32](./v15.50/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.50/filing_panels32.csv) · [filing repeats32](./v15.50/filing_repeats32.csv) · [filing groups32](./v15.50/filing_groups32.csv) · [filing sources32](./v15.50/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.50/order_links32.csv) · [method counts32](./v15.50/method_counts32.csv) · [buyer sources32](./v15.50/buyer_sources32.csv) · [offer rows32](./v15.50/offer_rows32.csv)

[portal lines32](./v15.50/portal_lines32.csv) · [portal files32](./v15.50/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.50/calendar31.csv) · [sheets31](./v15.50/sheets31.csv) · [repeats31](./v15.50/repeats31.csv) · [april31](./v15.50/april31.csv)

[monthly sources31](./v15.50/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.50/filing_types31.csv) · [filing links31](./v15.50/filing_links31.csv) · [filing sources31](./v15.50/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.50/amount_sources31.csv) · [amount tests31](./v15.50/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.50/offer_checks30.csv) · [offer rows30](./v15.50/offer_rows30.csv) · [award notes30](./v15.50/award_notes30.csv) · [buyer files30](./v15.50/buyer_files30.csv)

[matched orders30](./v15.50/matched_orders30.csv) · [comparison tests30](./v15.50/comparison_tests30.csv) · [contract lines30](./v15.50/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.50/filing_tests30.csv) · [filing evidence30](./v15.50/filing_evidence30.csv) · [filing sources30](./v15.50/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.50/source_lines30.csv) · [posting tests30](./v15.50/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.50/security_sources29.csv) · [security bridge29](./v15.50/security_bridge29.csv) · [guarantee cohorts29](./v15.50/guarantee_cohorts29.csv) · [fine controls29](./v15.50/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.50/filing_tests29.csv) · [filing examples29](./v15.50/filing_examples29.csv) · [filing cells29](./v15.50/filing_cells29.csv) · [document views29](./v15.50/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.50/order_chain29.csv) · [reference totals29](./v15.50/reference_totals29.csv) · [prior orders29](./v15.50/prior_orders29.csv) · [ebid terms29](./v15.50/ebid_terms29.csv)

[tender objects29](./v15.50/tender_objects29.csv) · [buyer files29](./v15.50/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.50/buyer_files28.csv) · [buyer scope28](./v15.50/buyer_scope28.csv) · [service terms28](./v15.50/service_terms28.csv) · [price steps28](./v15.50/price_steps28.csv)

[reference tests28](./v15.50/reference_tests28.csv) · [order review28](./v15.50/order_review28.csv) · [offer rows28](./v15.50/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.50/filing_fields28.csv) · [filing shapes28](./v15.50/filing_shapes28.csv) · [filing tests28](./v15.50/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.50/carryover28.csv) · [fine limits28](./v15.50/fine_limits28.csv) · [later entries28](./v15.50/later_entries28.csv) · [release limits28](./v15.50/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.50/filing_files27.csv) · [filing groups27](./v15.50/filing_groups27.csv) · [filing pairs27](./v15.50/filing_pairs27.csv) · [filing matches27](./v15.50/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.50/price_intervals.csv) · [deduction tests](./v15.50/deduction_tests.csv) · [deduction windows](./v15.50/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.50/basis_sources.csv) · [service basis](./v15.50/service_basis.csv) · [selection months](./v15.50/selection_months.csv) · [selection rows](./v15.50/selection_rows.csv)

[selection checks](./v15.50/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.50/filing_controls26.csv) · [filing views](./v15.50/filing_views.csv) · [filing alignment](./v15.50/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.50/posting_limits.csv) · [posting offsets](./v15.50/posting_offsets.csv) · [posting windows](./v15.50/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.50/monthly_crosswalk.csv) · [monthly pool](./v15.50/monthly_pool.csv) · [order sources](./v15.50/order_sources.csv) · [project checks](./v15.50/project_checks.csv)

[candidate checks](./v15.50/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.50/filing_replay.csv) · [filing bounds](./v15.50/filing_bounds.csv) · [filing sources](./v15.50/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.50/clearing_inputs.csv) · [clearing flows](./v15.50/clearing_flows.csv) · [paired balances](./v15.50/paired_balances.csv) · [paired paths](./v15.50/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.50/award_rows.csv) · [document times](./v15.50/document_times.csv) · [link review](./v15.50/link_review.csv) · [archive checks](./v15.50/archive_checks.csv)

[date audit](./v15.50/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.50/opening_floor.csv) · [mask tests](./v15.50/mask_tests.csv) · [mask cases](./v15.50/mask_cases.csv) · [filing guides](./v15.50/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.50/line_tests.csv) · [line matches](./v15.50/line_matches.csv) · [opening tests](./v15.50/opening_tests.csv) · [opening matches](./v15.50/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.50/date_checks.csv) · [outage index](./v15.50/outage_index.csv) · [source clocks](./v15.50/source_clocks.csv) · [package clocks](./v15.50/package_clocks.csv)

[transition sources](./v15.50/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.50/instruments.csv) · [excise notices](./v15.50/excise_notices.csv) · [calendar windows](./v15.50/calendar_windows.csv) · [event routes](./v15.50/event_routes.csv)

[comparison sets](./v15.50/comparison_sets.csv) · [goods manual](./v15.50/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.50/benchmark.csv) · [verified](./v15.50/verified.csv) · [recovery](./v15.50/recovery.csv) · [bids](./v15.50/bids.csv)

[gaps](./v15.50/gaps.csv) · [conflicts](./v15.50/conflicts.csv) · [context](./v15.50/context.csv) · [registers](./v15.50/registers.csv)

[annual](./v15.50/annual.csv) · [agreements](./v15.50/agreements.csv) · [followup](./v15.50/followup.csv) · [field audit](./v15.50/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.50/overlap_inputs.csv) · [overlap checks](./v15.50/overlap_checks.csv) · [overlap stress](./v15.50/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.50/report_check.csv) · [row checks](./v15.50/row_checks.csv) · [row order](./v15.50/row_order.csv) · [collector checks](./v15.50/collector_checks.csv)

[position checks](./v15.50/position_checks.csv) · [hidden prices](./v15.50/hidden_prices.csv) · [filing controls](./v15.50/filing_controls.csv) · [archived roles](./v15.50/archived_roles.csv)

[archived slots](./v15.50/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.50/source_files.csv) · [source parts](./v15.50/source_parts.csv) · [archive coverage](./v15.50/archive_coverage.csv) · [source checks](./v15.50/source_checks.csv)

[document checks](./v15.50/document_checks.csv) · [attachment checks](./v15.50/attachment_checks.csv) · [search refresh](./v15.50/search_refresh.csv) · [case refresh](./v15.50/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.50/service_contracts.csv) · [service returns](./v15.50/service_returns.csv) · [service sample](./v15.50/service_sample.csv) · [annual lines](./v15.50/annual_lines.csv)

[annual parts](./v15.50/annual_parts.csv) · [agency scan](./v15.50/agency_scan.csv) · [agency parts](./v15.50/agency_parts.csv) · [fiscal review](./v15.50/fiscal_review.csv)

[construction files](./v15.50/construction_files.csv) · [cost bids](./v15.50/cost_bids.csv) · [contract fields](./v15.50/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.50/buyer_review.csv) · [buyer pairs](./v15.50/buyer_pairs.csv) · [buyer sources](./v15.50/buyer_sources.csv) · [selection log](./v15.50/selection_log.csv)

[selection controls](./v15.50/selection_controls.csv) · [pair candidates](./v15.50/pair_candidates.csv) · [key checks](./v15.50/key_checks.csv) · [year window](./v15.50/year_window.csv)

[window controls](./v15.50/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.50/date_fields.csv) · [date pairs](./v15.50/date_pairs.csv) · [date rules](./v15.50/date_rules.csv) · [form timing](./v15.50/form_timing.csv)

[legal forms](./v15.50/legal_forms.csv) · [display groups](./v15.50/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.50/monthly_reading.csv) · [schedule index](./v15.50/schedule_index.csv) · [progress](./v15.50/progress.csv) · [drafts](./v15.50/drafts.csv)

[stage check](./v15.50/stage_check.csv) · [stage inputs](./v15.50/stage_inputs.csv) · [stage blocks](./v15.50/stage_blocks.csv) · [stage order](./v15.50/stage_order.csv)

[direction checks](./v15.50/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.50/survey_lines.csv) · [price models](./v15.50/price_models.csv) · [estimate lines](./v15.50/estimate_lines.csv) · [quantity tests](./v15.50/quantity_tests.csv)

[whole fits](./v15.50/whole_fits.csv) · [nearby](./v15.50/nearby.csv) · [k rules](./v15.50/k_rules.csv) · [k months](./v15.50/k_months.csv)

[k ranges](./v15.50/k_ranges.csv) · [candidate prices](./v15.50/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.50/office_periods.csv) · [office refresh](./v15.50/office_refresh.csv) · [office trace](./v15.50/office_trace.csv) · [office choices](./v15.50/office_choices.csv)

[office stocks](./v15.50/office_stocks.csv) · [account checks](./v15.50/account_checks.csv) · [offset limits](./v15.50/offset_limits.csv) · [opening pairs](./v15.50/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.50/stock_paths.csv) · [credit share](./v15.50/credit_share.csv) · [boundary tests](./v15.50/boundary_tests.csv) · [boundary paths](./v15.50/boundary_paths.csv)

[timing checks](./v15.50/timing_checks.csv) · [amount stocks](./v15.50/amount_stocks.csv) · [amount timing](./v15.50/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.50/amount_replay.csv) · [amount bounds](./v15.50/amount_bounds.csv) · [amount relaxation](./v15.50/amount_relaxation.csv) · [amount omissions](./v15.50/amount_omissions.csv)

[amount subsets](./v15.50/amount_subsets.csv) · [amount choices](./v15.50/amount_choices.csv) · [amount witnesses](./v15.50/amount_witnesses.csv)
