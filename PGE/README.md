# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.34/) · [Check the Khorat transfer](https://probing.you/PGE/v15.34/#review34) · [Compare Udon dates](https://probing.you/PGE/v15.34/#accounts34) · [Inspect registration records](https://probing.you/PGE/v15.34/#records34)

## What changed in v15.34 · 29 December 2026

**Five asset debits in Khorat add up to the May 2020 construction credit of 16,127,884.17.** The trial balance gives office totals. It does not say which project supplied each debit. That distinction matters for Bua Yai. Amounts in this guide are in baht.

[![Khorat, May 2020. Five asset debits total 16,127,884.17 before same-month credits.](./coverage.svg)](https://probing.you/PGE/v15.34/#review34)

### Bua Yai · Two readings of the same month

The [May trial balance, pages 2 and 3](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408421.pdf#page=2) opens construction in progress at 15,368,954.17. A debit of 758,930 and credit of 16,127,884.17 leave zero. The following figures come from different asset rows.

| Asset class | Debit | Credit | Net increase |
| --- | ---: | ---: | ---: |
| Office buildings | 12,111,791.18 | 0 | 12,111,791.18 |
| Other-use buildings | 373,161.22 | 0 | 373,161.22 |
| Structures | 3,004,929.77 | 758,930.00 | 2,245,999.77 |
| Office equipment | 438,640.00 | 182,940.00 | 255,700.00 |
| Electrical and radio equipment | 199,362.00 | 0 | 199,362.00 |
| **Total** | **16,127,884.17** | **941,870.00** | **15,186,014.17** |

Only May has a nonzero construction credit in the [12 months checked](./v15.34/korat_months34.csv). The [gross and net table](./v15.34/korat_transfer34.csv) prevents treating this equality as growth in the assets’ closing balances. The office ledger and an annual summary are not independent confirmations of a project posting.

**What would have to be true?** Allocate the entire credit to just two projects. Keep Phimai at its documented 6,332,481. This leaves 9,795,403.17 for Bua Yai, matching the e-GP print. DGA shows 9,881,330. Keeping that figure would require lowering the Phimai allocation to 6,246,554.17. The [six comparisons](./v15.34/korat_splits34.csv) preserve the assumptions separately from the recorded figures. The **85,926.83 difference remains open**.

* Between [September closing](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzy0/~edisp/uatucm364859.rtf) and [October opening](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=2), office equipment increases by 5,200 and its clearing account decreases by 5,200. In May, the 182,940 office equipment credit exceeds the [below-threshold expense](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408421.pdf#page=8) of 177,740 by 5,200.
* In [June](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408420.pdf#page=2), office equipment falls by a net 164,700 while the below-threshold expense increases by the same amount. Separate office purchases in the [earlier archive](./v15.34/amount_contracts32.csv) have values of 5,200 and 164,700. These repetitions supply leads only. Reducing Phimai by 5,200 still leaves 80,726.83 of the DGA difference.
* The [source ledger](./v15.34/korat_sources34.csv) gives the ACT document index for the 5,200 purchase. The two HTML rows ending in -0 and -1 refer to the award and contract summary at zero-based positions 0 and 1 in the index. Their hashes identify those child files. The document JSON row hashes the index itself. [243 office entries](./v15.34/korat_assets34.csv)

### When might the assets have started depreciating?

The [Excise fiscal 2020 report, note 4.4](https://webdev.excise.go.th/annual-reports/2020/DATA/eBook/files/extfile/DownloadURL.pdf#page=130) describes straight-line depreciation and useful lives. It excludes construction in progress from depreciation. To test timing, assume the old assets continue at a constant daily rate and the excess May charge represents accumulated depreciation on additions. This is a diagnostic for choosing records to inspect.

For other-use buildings, the April, May and June charge magnitudes are 2,606.02, 8,402.48 and 3,370.70. Subtract 31 days of the April daily rate from May. Divide by the increase in the daily rate between April and June. The result is 223.9993 equivalent days through May 31. Rounded to a whole day, that corresponds to **October 21, 2019**, five days after the displayed Bua Yai delivery. The other-use balance could combine different assets. No inspected document names October 21 as an acceptance date.

In the [timing test](./v15.34/korat_delays34.csv), the two printed amounts stay fixed. For three asset classes each project’s modeled start can move from its delivery day to the selected maximum delay. The charge age is a cost-weighted average. We allow half a day of tolerance and allocate amounts to integer satang. Structures and office equipment remain unconstrained by age because of additional credits. February, March and April baselines each use two alternative daily rates, one from June and one from the modeled cost and life over 366 days. None of the six specifications fits with a four-day limit. All fit at five days. This result cannot validate a contract price or date. [Inputs and diagnostics](./v15.34/korat_timing34.csv)

### Ban Phue · A date to look for in the asset records

Udon’s [September 2023 report](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nte0/~edisp/uatucm514795.pdf#page=2) and earlier balances permit a separate timing check. With the April 2022 opening as the baseline, the following three estimates round to 11 days through September 30, 2022.

| Class | Conditional gross increase | Equivalent days | Residual against 11 days |
| --- | ---: | ---: | ---: |
| Office buildings | 8,216,602.44 | 10.9915 | −4.78 |
| Other-use buildings | 667,332.87 | 10.9999 | 0.00 rounded |
| Structures | 3,636,927.11 | 10.9999 | −0.04 |

The implied date is **September 20, 2022**, eleven days after the displayed delivery. The three increases total 12,520,862.42. That is 1,070,023.51 below the printed Ban Phue contract. The rows come from one office. They cannot be attributed to that contract from date similarity alone.

The [April ledger](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndu2/~edisp/uatucm456822.pdf#page=2) includes a reversal. Using its closing observation breaks the office-building estimate. The May opening produces a close result. The earlier other-use line was absent, so zero is an explicit assumption. Residential buildings had no gross increase. [Source lines](./v15.34/amount_depreciation34.csv) · [Timing alternatives](./v15.34/amount_timing34.csv) · [Reports and accounting notes](./v15.34/amount_sources34.csv)

The **574,613.72 difference remains open**. For both construction cases a journal with the asset number, project reference, document date, value date, posting date and amount would make the comparison more decisive. Signed changes, acceptance and settlement records remain important.

### Sa Kaeo and toner · Which name was used at filing?

The [two case timelines](./v15.34/filing_cases34.csv) separate three dates. Sa Kaeo’s later legal form was registered 69 days after filing and 55 days after signature. The contract key points to the earlier form and the printed label to the later one. In the toner case, registration followed filing by two days and preceded signature by 41 days. The ACT company files predate that filing.

For the comparison, we read **part one only** of three public archives, [FY 2562](https://data.go.th/dataset/cgd-contract-2562), [FY 2563](https://data.go.th/dataset/cgd-contract-2563) and [FY 2566](https://data.go.th/dataset/cdg-contract-2566). The [filter table](./v15.34/filing_counts34.csv) follows 1,545,309 rows through a scientific-notation display check, one literal ACT label hit, an available registration date and compatibility of the rounded key. Of 972,813 comparable rows, 15 were signed 7–44 days before the registration dates shown by both ACT and DBD. DGA corroborates the displayed seller, full key, price and signing date in each example. The 15 examples represent only eight company rows. Eight projects share one of those rows.

One displayed registration date differs by a day across sources. The ACT timestamp lacks a time zone, so we preserve both dates. The comparison is a check on interpreting current labels. It cannot reconstruct the names on missing receipts. S2562R12948 denotes annual part one, fiscal 2562, data row 12948. A company locator such as S4R3989 gives a split and a data row. Direct names and business keys are omitted. Public locators remain traceable. [Examples](./v15.34/filing_examples34.csv) · [Sources and hashes](./v15.34/filing_sources34.csv)

At Sa Kaeo, 378 ACT keys could produce the same rounded annual display. For toner, the earlier ACT files give no compatible key. The opening-price differences remain **71,400** and **2,450** respectively. Both cases still need the receipt, quotation and committee record linked by a common reference.

All [27 earlier case sources and four monthly reports](./v15.34/case_watch34.csv) matched their saved bytes on December 29. The [four historical questions](./v15.34/followup.csv) remain unresolved. The discrepancies do not establish misconduct, collusion or loss.

## What changed in v15.33 · 29 December 2026

The [previous edition](https://probing.you/PGE/v15.33/) tested pairing two Khorat debits without reusing contracts, extended coverage in Udon and separated company records from the original filing evidence.


## Scope and reproduction

In the [wider historical Excise sample](./v15.34/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain fifteen new tables. The 233 tables from v15.33 are unchanged. Fields ending in `_satang` use integer satang. Keep all 248 CSVs, the [verification script](./v15.34/check_snapshot.py) and the [hash list](./v15.34/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.34/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.34/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Khorat asset transfers and timing

[korat sources34](./v15.34/korat_sources34.csv) · [korat assets34](./v15.34/korat_assets34.csv) · [korat months34](./v15.34/korat_months34.csv) · [korat transfer34](./v15.34/korat_transfer34.csv)

[korat splits34](./v15.34/korat_splits34.csv) · [korat timing34](./v15.34/korat_timing34.csv) · [korat delays34](./v15.34/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.34/amount_depreciation34.csv) · [amount sources34](./v15.34/amount_sources34.csv) · [amount timing34](./v15.34/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.34/filing_cases34.csv) · [filing examples34](./v15.34/filing_examples34.csv) · [filing counts34](./v15.34/filing_counts34.csv) · [filing sources34](./v15.34/filing_sources34.csv)

[case watch34](./v15.34/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.34/korat_services33.csv) · [service sets33](./v15.34/service_sets33.csv) · [joint sets33](./v15.34/joint_sets33.csv) · [korat groups33](./v15.34/korat_groups33.csv)

[korat contracts33](./v15.34/korat_contracts33.csv) · [korat sources33](./v15.34/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.34/amount_contracts33.csv) · [amount assets33](./v15.34/amount_assets33.csv) · [amount sources33](./v15.34/amount_sources33.csv) · [amount tests33](./v15.34/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.34/filing_sources33.csv) · [filing forms33](./v15.34/filing_forms33.csv) · [filing lookup33](./v15.34/filing_lookup33.csv) · [filing controls33](./v15.34/filing_controls33.csv)

[case sources33](./v15.34/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.34/amount_sources32.csv) · [amount contracts32](./v15.34/amount_contracts32.csv) · [amount ledger32](./v15.34/amount_ledger32.csv) · [amount tests32](./v15.34/amount_tests32.csv)

[equipment sets32](./v15.34/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.34/filing_panels32.csv) · [filing repeats32](./v15.34/filing_repeats32.csv) · [filing groups32](./v15.34/filing_groups32.csv) · [filing sources32](./v15.34/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.34/order_links32.csv) · [method counts32](./v15.34/method_counts32.csv) · [buyer sources32](./v15.34/buyer_sources32.csv) · [offer rows32](./v15.34/offer_rows32.csv)

[portal lines32](./v15.34/portal_lines32.csv) · [portal files32](./v15.34/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.34/calendar31.csv) · [sheets31](./v15.34/sheets31.csv) · [repeats31](./v15.34/repeats31.csv) · [april31](./v15.34/april31.csv)

[monthly sources31](./v15.34/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.34/filing_types31.csv) · [filing links31](./v15.34/filing_links31.csv) · [filing sources31](./v15.34/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.34/amount_sources31.csv) · [amount tests31](./v15.34/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.34/offer_checks30.csv) · [offer rows30](./v15.34/offer_rows30.csv) · [award notes30](./v15.34/award_notes30.csv) · [buyer files30](./v15.34/buyer_files30.csv)

[matched orders30](./v15.34/matched_orders30.csv) · [comparison tests30](./v15.34/comparison_tests30.csv) · [contract lines30](./v15.34/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.34/filing_tests30.csv) · [filing evidence30](./v15.34/filing_evidence30.csv) · [filing sources30](./v15.34/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.34/source_lines30.csv) · [posting tests30](./v15.34/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.34/security_sources29.csv) · [security bridge29](./v15.34/security_bridge29.csv) · [guarantee cohorts29](./v15.34/guarantee_cohorts29.csv) · [fine controls29](./v15.34/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.34/filing_tests29.csv) · [filing examples29](./v15.34/filing_examples29.csv) · [filing cells29](./v15.34/filing_cells29.csv) · [document views29](./v15.34/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.34/order_chain29.csv) · [reference totals29](./v15.34/reference_totals29.csv) · [prior orders29](./v15.34/prior_orders29.csv) · [ebid terms29](./v15.34/ebid_terms29.csv)

[tender objects29](./v15.34/tender_objects29.csv) · [buyer files29](./v15.34/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.34/buyer_files28.csv) · [buyer scope28](./v15.34/buyer_scope28.csv) · [service terms28](./v15.34/service_terms28.csv) · [price steps28](./v15.34/price_steps28.csv)

[reference tests28](./v15.34/reference_tests28.csv) · [order review28](./v15.34/order_review28.csv) · [offer rows28](./v15.34/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.34/filing_fields28.csv) · [filing shapes28](./v15.34/filing_shapes28.csv) · [filing tests28](./v15.34/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.34/carryover28.csv) · [fine limits28](./v15.34/fine_limits28.csv) · [later entries28](./v15.34/later_entries28.csv) · [release limits28](./v15.34/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.34/filing_files27.csv) · [filing groups27](./v15.34/filing_groups27.csv) · [filing pairs27](./v15.34/filing_pairs27.csv) · [filing matches27](./v15.34/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.34/price_intervals.csv) · [deduction tests](./v15.34/deduction_tests.csv) · [deduction windows](./v15.34/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.34/basis_sources.csv) · [service basis](./v15.34/service_basis.csv) · [selection months](./v15.34/selection_months.csv) · [selection rows](./v15.34/selection_rows.csv)

[selection checks](./v15.34/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.34/filing_controls26.csv) · [filing views](./v15.34/filing_views.csv) · [filing alignment](./v15.34/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.34/posting_limits.csv) · [posting offsets](./v15.34/posting_offsets.csv) · [posting windows](./v15.34/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.34/monthly_crosswalk.csv) · [monthly pool](./v15.34/monthly_pool.csv) · [order sources](./v15.34/order_sources.csv) · [project checks](./v15.34/project_checks.csv)

[candidate checks](./v15.34/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.34/filing_replay.csv) · [filing bounds](./v15.34/filing_bounds.csv) · [filing sources](./v15.34/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.34/clearing_inputs.csv) · [clearing flows](./v15.34/clearing_flows.csv) · [paired balances](./v15.34/paired_balances.csv) · [paired paths](./v15.34/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.34/award_rows.csv) · [document times](./v15.34/document_times.csv) · [link review](./v15.34/link_review.csv) · [archive checks](./v15.34/archive_checks.csv)

[date audit](./v15.34/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.34/opening_floor.csv) · [mask tests](./v15.34/mask_tests.csv) · [mask cases](./v15.34/mask_cases.csv) · [filing guides](./v15.34/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.34/line_tests.csv) · [line matches](./v15.34/line_matches.csv) · [opening tests](./v15.34/opening_tests.csv) · [opening matches](./v15.34/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.34/date_checks.csv) · [outage index](./v15.34/outage_index.csv) · [source clocks](./v15.34/source_clocks.csv) · [package clocks](./v15.34/package_clocks.csv)

[transition sources](./v15.34/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.34/instruments.csv) · [excise notices](./v15.34/excise_notices.csv) · [calendar windows](./v15.34/calendar_windows.csv) · [event routes](./v15.34/event_routes.csv)

[comparison sets](./v15.34/comparison_sets.csv) · [goods manual](./v15.34/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.34/benchmark.csv) · [verified](./v15.34/verified.csv) · [recovery](./v15.34/recovery.csv) · [bids](./v15.34/bids.csv)

[gaps](./v15.34/gaps.csv) · [conflicts](./v15.34/conflicts.csv) · [context](./v15.34/context.csv) · [registers](./v15.34/registers.csv)

[annual](./v15.34/annual.csv) · [agreements](./v15.34/agreements.csv) · [followup](./v15.34/followup.csv) · [field audit](./v15.34/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.34/overlap_inputs.csv) · [overlap checks](./v15.34/overlap_checks.csv) · [overlap stress](./v15.34/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.34/report_check.csv) · [row checks](./v15.34/row_checks.csv) · [row order](./v15.34/row_order.csv) · [collector checks](./v15.34/collector_checks.csv)

[position checks](./v15.34/position_checks.csv) · [hidden prices](./v15.34/hidden_prices.csv) · [filing controls](./v15.34/filing_controls.csv) · [archived roles](./v15.34/archived_roles.csv)

[archived slots](./v15.34/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.34/source_files.csv) · [source parts](./v15.34/source_parts.csv) · [archive coverage](./v15.34/archive_coverage.csv) · [source checks](./v15.34/source_checks.csv)

[document checks](./v15.34/document_checks.csv) · [attachment checks](./v15.34/attachment_checks.csv) · [search refresh](./v15.34/search_refresh.csv) · [case refresh](./v15.34/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.34/service_contracts.csv) · [service returns](./v15.34/service_returns.csv) · [service sample](./v15.34/service_sample.csv) · [annual lines](./v15.34/annual_lines.csv)

[annual parts](./v15.34/annual_parts.csv) · [agency scan](./v15.34/agency_scan.csv) · [agency parts](./v15.34/agency_parts.csv) · [fiscal review](./v15.34/fiscal_review.csv)

[construction files](./v15.34/construction_files.csv) · [cost bids](./v15.34/cost_bids.csv) · [contract fields](./v15.34/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.34/buyer_review.csv) · [buyer pairs](./v15.34/buyer_pairs.csv) · [buyer sources](./v15.34/buyer_sources.csv) · [selection log](./v15.34/selection_log.csv)

[selection controls](./v15.34/selection_controls.csv) · [pair candidates](./v15.34/pair_candidates.csv) · [key checks](./v15.34/key_checks.csv) · [year window](./v15.34/year_window.csv)

[window controls](./v15.34/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.34/date_fields.csv) · [date pairs](./v15.34/date_pairs.csv) · [date rules](./v15.34/date_rules.csv) · [form timing](./v15.34/form_timing.csv)

[legal forms](./v15.34/legal_forms.csv) · [display groups](./v15.34/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.34/monthly_reading.csv) · [schedule index](./v15.34/schedule_index.csv) · [progress](./v15.34/progress.csv) · [drafts](./v15.34/drafts.csv)

[stage check](./v15.34/stage_check.csv) · [stage inputs](./v15.34/stage_inputs.csv) · [stage blocks](./v15.34/stage_blocks.csv) · [stage order](./v15.34/stage_order.csv)

[direction checks](./v15.34/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.34/survey_lines.csv) · [price models](./v15.34/price_models.csv) · [estimate lines](./v15.34/estimate_lines.csv) · [quantity tests](./v15.34/quantity_tests.csv)

[whole fits](./v15.34/whole_fits.csv) · [nearby](./v15.34/nearby.csv) · [k rules](./v15.34/k_rules.csv) · [k months](./v15.34/k_months.csv)

[k ranges](./v15.34/k_ranges.csv) · [candidate prices](./v15.34/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.34/office_periods.csv) · [office refresh](./v15.34/office_refresh.csv) · [office trace](./v15.34/office_trace.csv) · [office choices](./v15.34/office_choices.csv)

[office stocks](./v15.34/office_stocks.csv) · [account checks](./v15.34/account_checks.csv) · [offset limits](./v15.34/offset_limits.csv) · [opening pairs](./v15.34/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.34/stock_paths.csv) · [credit share](./v15.34/credit_share.csv) · [boundary tests](./v15.34/boundary_tests.csv) · [boundary paths](./v15.34/boundary_paths.csv)

[timing checks](./v15.34/timing_checks.csv) · [amount stocks](./v15.34/amount_stocks.csv) · [amount timing](./v15.34/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.34/amount_replay.csv) · [amount bounds](./v15.34/amount_bounds.csv) · [amount relaxation](./v15.34/amount_relaxation.csv) · [amount omissions](./v15.34/amount_omissions.csv)

[amount subsets](./v15.34/amount_subsets.csv) · [amount choices](./v15.34/amount_choices.csv) · [amount witnesses](./v15.34/amount_witnesses.csv)
