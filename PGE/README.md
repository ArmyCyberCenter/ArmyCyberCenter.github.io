# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.48/) · [Test the accounting assumptions](https://probing.you/PGE/v15.48/#review48) · [Compare coverage](https://probing.you/PGE/v15.48/#accounts48) · [Check working days](https://probing.you/PGE/v15.48/#records48)

## What changed in v15.48 · Evidence through 30 December 2026

**Two online services show the same amounts for both disputed construction projects. The printed summaries show lower amounts.** The services may use common underlying records. Agreement between them cannot explain what changed or establish a final payment.

[![Coverage of the two service comparisons and the selected print checks](./coverage.svg)](https://probing.you/PGE/v15.48/#accounts48)

### What the two services cover

For each of 274 projects with opening records, we compared the pinned [DGA project data](./v15.48/lookup47.csv) with two public ACT responses, a project summary and contract rows. The [source register](./v15.48/observed48.csv) identifies the 548 requests or reused responses and their retrieval status. It does not include raw supplier records. We also repeated [31 earlier checks](./v15.48/case_watch48.csv) and obtained identical bytes.

| Comparison | Starting projects | Comparable | Same amount | Also checked against print | Same as print |
|---|---:|---:|---:|---:|---:|
| Project summary | 274 | 268 | 268 | 16 | 14 |
| Contract rows | 274 | 256 | 256 | 15 | 13 |

Four project summaries returned HTTP 404 and two reported zero. The latter were set aside because the service values under comparison were positive. The contract endpoint responded for all 274, but 15 had no rows. Another three had multiple DGA rows against one ACT row. We did not substitute zero for a missing amount or assume that a component was the whole contract.

The 256 one-to-one comparisons agree on amount and signing date in Thailand. One timestamp, 2024-09-29 at 17:00 UTC, falls on 2024-09-30 in Bangkok. Comparing the calendar date before conversion would create a spurious disagreement. Of 270 returned summaries, 266 agree with DGA on all three of budget, reference estimate and contract amount. A record’s update date need not be its transaction date.

The print checks start with [20 earlier reviews](./v15.48/agreements.csv). Excluding four member-level records leaves 16 whole-project comparisons. The line check excludes one more project for scope. These selected cases cannot estimate an error rate across the department. See the [project comparisons](./v15.48/alignment48.csv) and [twelve group totals](./v15.48/cohorts48.csv).

### What the asset accounts can rule out

| Project | DGA and ACT | Printed summary | Difference |
|---|---:|---:|---:|
| Bua Yai | 9,881,330.00 | 9,795,403.17 | 85,926.83 |
| Ban Phue | 14,165,499.65 | 13,590,885.93 | 574,613.72 |

Figures are in Thai baht. The following tests compare draft estimates with aggregate accounting amounts under explicit assumptions. They do not assign a transaction to any contract.

**Bua Yai.** Suppose the [May 2020 gross debits, page 2](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408421.pdf#page=2) concern only Bua Yai and Phimai. Allow Phimai its entire printed amount of 6,332,481.00 against the office debit of 12,111,791.18. Bua Yai would need at least 5,779,310.18. Even the full estimated building group would require a multiplier of at least 77.487787%. Assigning the whole 260,308 transformer package to the electrical debit of 199,362 limits the same multiplier to 76.586966%.

A single multiplier cannot meet both conditions. The package includes a meter and related charges. At least 2,344.91 would have to sit outside electrical if the building group alone has to meet the office minimum. If the reallocated charge also counts toward buildings, the minimum instead becomes 2,265.83. These are alternative scenarios. The [reconciliation manual, pages 12–15](https://finance.dmh.go.th/DATA/Manuals/BCH/คู่มือ%20การจัดทำรายการกระทบยอดมูลค่าบัญชี.pdf#page=15) illustrates categories used by another department. It does not identify the actual classification.

**Ban Phue.** The [July 2022 opening balance](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndyz/~edisp/uatucm463601.pdf#page=2) and [September 2023 closing balance](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nte0/~edisp/uatucm514795.pdf#page=2) differ by 8,216,602.44. The latter balance was already present at the [April 2023 opening](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndk0/~edisp/uatucm494400.pdf#page=2). Assigning the full increase to Ban Phue with no uplift leaves a shortfall of 181,902.03 even using the full estimated building group. Other assets, disposals, timing and item rates could change the comparison.

[Six accounting tests](./v15.48/bounds48.csv) · [Draft estimate lines](./v15.48/estimate_lines.csv) · [Five examples](./v15.48/cases48.csv)

### Filing calendars and the two missing receipts

**Sa Kaeo.** The [terms](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf) cite 2019-08-29. The [area archive](https://www.excise.go.th/sakaeo-old/PUB_NEWS/BID_NEWS/index.htm?StartRow=9&_NextRow=9) records the linked tender on 2019-09-03. Following the [2019 CGD buyer guide, page 64, source key old](./v15.48/filing_sources48.csv), count weekdays after the starting date through the day before the 2019-09-06 filing. The two dates imply five or two working days respectively. Only the original publication confirmation can establish the e-GP event. The price difference remains 71,400.00.

**Toner.** From the [invitation](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492336.pdf) dated 2023-04-19 to the day before filing on 2023-05-10, excluding the start gives 14 weekdays. Removing the [4 and 5 May holidays](https://www.moe.go.th/360-public-holiday-2566/) leaves 12. The [2023 CGD training calendar, page 77, source key guide](./v15.48/filing_sources48.csv) is illustrative. The source register gives the document fingerprints for these two guides and links to the archive portal. The price difference remains 2,450.00.

The applicable amount bands are considered using the project budgets. Neither calendar identifies a bidder. The original successful submission confirmations and the two signed construction reconciliations remain outstanding. The four open questions do not establish misconduct, collusion or financial loss.

[14 source records](./v15.48/filing_sources48.csv) · [19 observations](./v15.48/filing_evidence48.csv) · [19 checks](./v15.48/filing_tests48.csv)

## What changed in v15.47 · Previous release

[Version 15.47](./v15.47/) tested the price denominator and the relationship between the award, spending service and printed summary. The new release keeps those inputs unchanged.


## Scope and reproduction

In the [wider historical Excise sample](./v15.48/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 356 tables from v15.47 are unchanged. Fields ending in `_satang` use integer satang. Keep all 365 CSVs, the [verification script](./v15.48/check_snapshot.py) and the [hash list](./v15.48/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.48/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.48/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Coverage and comparisons

[observed48](./v15.48/observed48.csv) · [alignment48](./v15.48/alignment48.csv) · [cohorts48](./v15.48/cohorts48.csv)

### Accounting checks and case records

[bounds48](./v15.48/bounds48.csv) · [cases48](./v15.48/cases48.csv) · [case watch48](./v15.48/case_watch48.csv)

### Filing calendars

[filing sources48](./v15.48/filing_sources48.csv) · [filing evidence48](./v15.48/filing_evidence48.csv) · [filing tests48](./v15.48/filing_tests48.csv)

### Source checks and examples

[lookup47](./v15.48/lookup47.csv) · [cases47](./v15.48/cases47.csv) · [case watch47](./v15.48/case_watch47.csv)

### Price stages and thresholds

[pathways47](./v15.48/pathways47.csv) · [switch47](./v15.48/switch47.csv) · [levels47](./v15.48/levels47.csv)

### Filing terms and observations

[filing sources47](./v15.48/filing_sources47.csv) · [filing evidence47](./v15.48/filing_evidence47.csv) · [filing tests47](./v15.48/filing_tests47.csv)

### Price comparisons

[amount parts46](./v15.48/amount_parts46.csv) · [checks46](./v15.48/checks46.csv) · [case watch46](./v15.48/case_watch46.csv)

### Checks by project and collection

[bins46](./v15.48/bins46.csv) · [omission46](./v15.48/omission46.csv) · [residual46](./v15.48/residual46.csv)

### Opening procedure

[filing sources46](./v15.48/filing_sources46.csv) · [filing evidence46](./v15.48/filing_evidence46.csv) · [filing tests46](./v15.48/filing_tests46.csv)

### Annual collections and case comparisons

[inventory45](./v15.48/inventory45.csv) · [years45](./v15.48/years45.csv) · [cases45](./v15.48/cases45.csv)

### Expanded control searches

[candidates45](./v15.48/candidates45.csv) · [comparison45](./v15.48/comparison45.csv) · [case watch45](./v15.48/case_watch45.csv)

### Document clocks and receipt checks

[filing sources45](./v15.48/filing_sources45.csv) · [filing evidence45](./v15.48/filing_evidence45.csv) · [filing tests45](./v15.48/filing_tests45.csv)

### Reference checks and controls

[reference files44](./v15.48/reference_files44.csv) · [reference rows44](./v15.48/reference_rows44.csv) · [reference counts44](./v15.48/reference_counts44.csv)

### Historic comparisons and missing reports

[case refs44](./v15.48/case_refs44.csv) · [bounds44](./v15.48/bounds44.csv) · [case watch44](./v15.48/case_watch44.csv)

### Filing and notice evidence

[filing sources44](./v15.48/filing_sources44.csv) · [filing evidence44](./v15.48/filing_evidence44.csv) · [filing tests44](./v15.48/filing_tests44.csv)

### Changed prices and selection

[change sources42](./v15.48/change_sources42.csv) · [linkage42](./v15.48/linkage42.csv) · [change counts42](./v15.48/change_counts42.csv)

### Amounts and response checks

[case prices42](./v15.48/case_prices42.csv) · [case checks42](./v15.48/case_checks42.csv) · [case watch42](./v15.48/case_watch42.csv)

### Opening and award evidence

[filing sources42](./v15.48/filing_sources42.csv) · [filing evidence42](./v15.48/filing_evidence42.csv) · [filing tests42](./v15.48/filing_tests42.csv)

### Archive coverage and recorded changes

[archive files41](./v15.48/archive_files41.csv) · [archive scope41](./v15.48/archive_scope41.csv) · [changes41](./v15.48/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.48/agreement41.csv) · [framework41](./v15.48/framework41.csv) · [case watch41](./v15.48/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.48/filing_sources41.csv) · [filing evidence41](./v15.48/filing_evidence41.csv) · [filing tests41](./v15.48/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.48/archive_files40.csv) · [archive flow40](./v15.48/archive_flow40.csv) · [precision40](./v15.48/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.48/agreement40.csv) · [timing40](./v15.48/timing40.csv) · [case watch40](./v15.48/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.48/filing_sources40.csv) · [filing evidence40](./v15.48/filing_evidence40.csv) · [filing tests40](./v15.48/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.48/survey_sources39.csv) · [survey pages39](./v15.48/survey_pages39.csv) · [survey prices39](./v15.48/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.48/survey_reports39.csv) · [survey checks39](./v15.48/survey_checks39.csv) · [case watch39](./v15.48/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.48/filing_sources39.csv) · [filing evidence39](./v15.48/filing_evidence39.csv) · [filing tests39](./v15.48/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.48/contract_sources38.csv) · [contract prices38](./v15.48/contract_prices38.csv) · [offer check38](./v15.48/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.48/revised_checks38.csv) · [bridge checks38](./v15.48/bridge_checks38.csv) · [case watch38](./v15.48/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.48/filing_sources38.csv) · [filing evidence38](./v15.48/filing_evidence38.csv) · [filing tests38](./v15.48/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.48/book_sources37.csv) · [book lines37](./v15.48/book_lines37.csv) · [book checks37](./v15.48/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.48/budget_paths37.csv) · [price checks37](./v15.48/price_checks37.csv) · [case watch37](./v15.48/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.48/filing_sources37.csv) · [filing evidence37](./v15.48/filing_evidence37.csv) · [filing tests37](./v15.48/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.48/finance_sources36.csv) · [transfer items36](./v15.48/transfer_items36.csv) · [transfer checks36](./v15.48/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.48/deposits36.csv) · [funding tests36](./v15.48/funding_tests36.csv) · [case watch36](./v15.48/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.48/filing_sources36.csv) · [filing evidence36](./v15.48/filing_evidence36.csv) · [filing tests36](./v15.48/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.48/plan_sources35.csv) · [plan lines35](./v15.48/plan_lines35.csv) · [plan totals35](./v15.48/plan_totals35.csv) · [plan bridge35](./v15.48/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.48/filing_guides35.csv) · [filing events35](./v15.48/filing_events35.csv) · [filing tests35](./v15.48/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.48/price_fields35.csv) · [case watch35](./v15.48/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.48/korat_sources34.csv) · [korat assets34](./v15.48/korat_assets34.csv) · [korat months34](./v15.48/korat_months34.csv) · [korat transfer34](./v15.48/korat_transfer34.csv)

[korat splits34](./v15.48/korat_splits34.csv) · [korat timing34](./v15.48/korat_timing34.csv) · [korat delays34](./v15.48/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.48/amount_depreciation34.csv) · [amount sources34](./v15.48/amount_sources34.csv) · [amount timing34](./v15.48/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.48/filing_cases34.csv) · [filing examples34](./v15.48/filing_examples34.csv) · [filing counts34](./v15.48/filing_counts34.csv) · [filing sources34](./v15.48/filing_sources34.csv)

[case watch34](./v15.48/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.48/korat_services33.csv) · [service sets33](./v15.48/service_sets33.csv) · [joint sets33](./v15.48/joint_sets33.csv) · [korat groups33](./v15.48/korat_groups33.csv)

[korat contracts33](./v15.48/korat_contracts33.csv) · [korat sources33](./v15.48/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.48/amount_contracts33.csv) · [amount assets33](./v15.48/amount_assets33.csv) · [amount sources33](./v15.48/amount_sources33.csv) · [amount tests33](./v15.48/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.48/filing_sources33.csv) · [filing forms33](./v15.48/filing_forms33.csv) · [filing lookup33](./v15.48/filing_lookup33.csv) · [filing controls33](./v15.48/filing_controls33.csv)

[case sources33](./v15.48/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.48/amount_sources32.csv) · [amount contracts32](./v15.48/amount_contracts32.csv) · [amount ledger32](./v15.48/amount_ledger32.csv) · [amount tests32](./v15.48/amount_tests32.csv)

[equipment sets32](./v15.48/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.48/filing_panels32.csv) · [filing repeats32](./v15.48/filing_repeats32.csv) · [filing groups32](./v15.48/filing_groups32.csv) · [filing sources32](./v15.48/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.48/order_links32.csv) · [method counts32](./v15.48/method_counts32.csv) · [buyer sources32](./v15.48/buyer_sources32.csv) · [offer rows32](./v15.48/offer_rows32.csv)

[portal lines32](./v15.48/portal_lines32.csv) · [portal files32](./v15.48/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.48/calendar31.csv) · [sheets31](./v15.48/sheets31.csv) · [repeats31](./v15.48/repeats31.csv) · [april31](./v15.48/april31.csv)

[monthly sources31](./v15.48/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.48/filing_types31.csv) · [filing links31](./v15.48/filing_links31.csv) · [filing sources31](./v15.48/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.48/amount_sources31.csv) · [amount tests31](./v15.48/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.48/offer_checks30.csv) · [offer rows30](./v15.48/offer_rows30.csv) · [award notes30](./v15.48/award_notes30.csv) · [buyer files30](./v15.48/buyer_files30.csv)

[matched orders30](./v15.48/matched_orders30.csv) · [comparison tests30](./v15.48/comparison_tests30.csv) · [contract lines30](./v15.48/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.48/filing_tests30.csv) · [filing evidence30](./v15.48/filing_evidence30.csv) · [filing sources30](./v15.48/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.48/source_lines30.csv) · [posting tests30](./v15.48/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.48/security_sources29.csv) · [security bridge29](./v15.48/security_bridge29.csv) · [guarantee cohorts29](./v15.48/guarantee_cohorts29.csv) · [fine controls29](./v15.48/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.48/filing_tests29.csv) · [filing examples29](./v15.48/filing_examples29.csv) · [filing cells29](./v15.48/filing_cells29.csv) · [document views29](./v15.48/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.48/order_chain29.csv) · [reference totals29](./v15.48/reference_totals29.csv) · [prior orders29](./v15.48/prior_orders29.csv) · [ebid terms29](./v15.48/ebid_terms29.csv)

[tender objects29](./v15.48/tender_objects29.csv) · [buyer files29](./v15.48/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.48/buyer_files28.csv) · [buyer scope28](./v15.48/buyer_scope28.csv) · [service terms28](./v15.48/service_terms28.csv) · [price steps28](./v15.48/price_steps28.csv)

[reference tests28](./v15.48/reference_tests28.csv) · [order review28](./v15.48/order_review28.csv) · [offer rows28](./v15.48/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.48/filing_fields28.csv) · [filing shapes28](./v15.48/filing_shapes28.csv) · [filing tests28](./v15.48/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.48/carryover28.csv) · [fine limits28](./v15.48/fine_limits28.csv) · [later entries28](./v15.48/later_entries28.csv) · [release limits28](./v15.48/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.48/filing_files27.csv) · [filing groups27](./v15.48/filing_groups27.csv) · [filing pairs27](./v15.48/filing_pairs27.csv) · [filing matches27](./v15.48/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.48/price_intervals.csv) · [deduction tests](./v15.48/deduction_tests.csv) · [deduction windows](./v15.48/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.48/basis_sources.csv) · [service basis](./v15.48/service_basis.csv) · [selection months](./v15.48/selection_months.csv) · [selection rows](./v15.48/selection_rows.csv)

[selection checks](./v15.48/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.48/filing_controls26.csv) · [filing views](./v15.48/filing_views.csv) · [filing alignment](./v15.48/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.48/posting_limits.csv) · [posting offsets](./v15.48/posting_offsets.csv) · [posting windows](./v15.48/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.48/monthly_crosswalk.csv) · [monthly pool](./v15.48/monthly_pool.csv) · [order sources](./v15.48/order_sources.csv) · [project checks](./v15.48/project_checks.csv)

[candidate checks](./v15.48/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.48/filing_replay.csv) · [filing bounds](./v15.48/filing_bounds.csv) · [filing sources](./v15.48/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.48/clearing_inputs.csv) · [clearing flows](./v15.48/clearing_flows.csv) · [paired balances](./v15.48/paired_balances.csv) · [paired paths](./v15.48/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.48/award_rows.csv) · [document times](./v15.48/document_times.csv) · [link review](./v15.48/link_review.csv) · [archive checks](./v15.48/archive_checks.csv)

[date audit](./v15.48/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.48/opening_floor.csv) · [mask tests](./v15.48/mask_tests.csv) · [mask cases](./v15.48/mask_cases.csv) · [filing guides](./v15.48/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.48/line_tests.csv) · [line matches](./v15.48/line_matches.csv) · [opening tests](./v15.48/opening_tests.csv) · [opening matches](./v15.48/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.48/date_checks.csv) · [outage index](./v15.48/outage_index.csv) · [source clocks](./v15.48/source_clocks.csv) · [package clocks](./v15.48/package_clocks.csv)

[transition sources](./v15.48/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.48/instruments.csv) · [excise notices](./v15.48/excise_notices.csv) · [calendar windows](./v15.48/calendar_windows.csv) · [event routes](./v15.48/event_routes.csv)

[comparison sets](./v15.48/comparison_sets.csv) · [goods manual](./v15.48/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.48/benchmark.csv) · [verified](./v15.48/verified.csv) · [recovery](./v15.48/recovery.csv) · [bids](./v15.48/bids.csv)

[gaps](./v15.48/gaps.csv) · [conflicts](./v15.48/conflicts.csv) · [context](./v15.48/context.csv) · [registers](./v15.48/registers.csv)

[annual](./v15.48/annual.csv) · [agreements](./v15.48/agreements.csv) · [followup](./v15.48/followup.csv) · [field audit](./v15.48/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.48/overlap_inputs.csv) · [overlap checks](./v15.48/overlap_checks.csv) · [overlap stress](./v15.48/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.48/report_check.csv) · [row checks](./v15.48/row_checks.csv) · [row order](./v15.48/row_order.csv) · [collector checks](./v15.48/collector_checks.csv)

[position checks](./v15.48/position_checks.csv) · [hidden prices](./v15.48/hidden_prices.csv) · [filing controls](./v15.48/filing_controls.csv) · [archived roles](./v15.48/archived_roles.csv)

[archived slots](./v15.48/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.48/source_files.csv) · [source parts](./v15.48/source_parts.csv) · [archive coverage](./v15.48/archive_coverage.csv) · [source checks](./v15.48/source_checks.csv)

[document checks](./v15.48/document_checks.csv) · [attachment checks](./v15.48/attachment_checks.csv) · [search refresh](./v15.48/search_refresh.csv) · [case refresh](./v15.48/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.48/service_contracts.csv) · [service returns](./v15.48/service_returns.csv) · [service sample](./v15.48/service_sample.csv) · [annual lines](./v15.48/annual_lines.csv)

[annual parts](./v15.48/annual_parts.csv) · [agency scan](./v15.48/agency_scan.csv) · [agency parts](./v15.48/agency_parts.csv) · [fiscal review](./v15.48/fiscal_review.csv)

[construction files](./v15.48/construction_files.csv) · [cost bids](./v15.48/cost_bids.csv) · [contract fields](./v15.48/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.48/buyer_review.csv) · [buyer pairs](./v15.48/buyer_pairs.csv) · [buyer sources](./v15.48/buyer_sources.csv) · [selection log](./v15.48/selection_log.csv)

[selection controls](./v15.48/selection_controls.csv) · [pair candidates](./v15.48/pair_candidates.csv) · [key checks](./v15.48/key_checks.csv) · [year window](./v15.48/year_window.csv)

[window controls](./v15.48/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.48/date_fields.csv) · [date pairs](./v15.48/date_pairs.csv) · [date rules](./v15.48/date_rules.csv) · [form timing](./v15.48/form_timing.csv)

[legal forms](./v15.48/legal_forms.csv) · [display groups](./v15.48/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.48/monthly_reading.csv) · [schedule index](./v15.48/schedule_index.csv) · [progress](./v15.48/progress.csv) · [drafts](./v15.48/drafts.csv)

[stage check](./v15.48/stage_check.csv) · [stage inputs](./v15.48/stage_inputs.csv) · [stage blocks](./v15.48/stage_blocks.csv) · [stage order](./v15.48/stage_order.csv)

[direction checks](./v15.48/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.48/survey_lines.csv) · [price models](./v15.48/price_models.csv) · [estimate lines](./v15.48/estimate_lines.csv) · [quantity tests](./v15.48/quantity_tests.csv)

[whole fits](./v15.48/whole_fits.csv) · [nearby](./v15.48/nearby.csv) · [k rules](./v15.48/k_rules.csv) · [k months](./v15.48/k_months.csv)

[k ranges](./v15.48/k_ranges.csv) · [candidate prices](./v15.48/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.48/office_periods.csv) · [office refresh](./v15.48/office_refresh.csv) · [office trace](./v15.48/office_trace.csv) · [office choices](./v15.48/office_choices.csv)

[office stocks](./v15.48/office_stocks.csv) · [account checks](./v15.48/account_checks.csv) · [offset limits](./v15.48/offset_limits.csv) · [opening pairs](./v15.48/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.48/stock_paths.csv) · [credit share](./v15.48/credit_share.csv) · [boundary tests](./v15.48/boundary_tests.csv) · [boundary paths](./v15.48/boundary_paths.csv)

[timing checks](./v15.48/timing_checks.csv) · [amount stocks](./v15.48/amount_stocks.csv) · [amount timing](./v15.48/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.48/amount_replay.csv) · [amount bounds](./v15.48/amount_bounds.csv) · [amount relaxation](./v15.48/amount_relaxation.csv) · [amount omissions](./v15.48/amount_omissions.csv)

[amount subsets](./v15.48/amount_subsets.csv) · [amount choices](./v15.48/amount_choices.csv) · [amount witnesses](./v15.48/amount_witnesses.csv)
