# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.39/) · [Check prices](https://probing.you/PGE/v15.39/#review39) · [Compare coverage](https://probing.you/PGE/v15.39/#accounts39) · [Trace filings](https://probing.you/PGE/v15.39/#records39)

## What changed in v15.39 · 29 December 2026

**Agreement between services would have missed both open contract differences.** In a screen of 21 construction projects, DGA and ACT display identical figures in 18. Two of those 18 have a lower figure in a separately retained e-GP contract summary. All amounts below are in baht.

[![Comparison of two services against seven indexed and three separately retained reports. Eleven projects lack a report in this review.](./coverage.svg)](https://probing.you/PGE/v15.39/#accounts39)

### Which differences can the selected offer explain?

| Project | Offer | DGA and ACT | Printed amount | Service minus print |
| --- | ---: | ---: | ---: | ---: |
| Bua Yai | 10,136,000.00 | 9,881,330.00 | 9,795,403.17 | 85,926.83 |
| Ban Phue | 14,195,000.00 | 14,165,499.65 | 13,590,885.93 | 574,613.72 |

The two open records have three distinct amounts apiece. Elsewhere in the screen, the services disagree on three projects. In each, DGA matches the selected supplier’s offer and ACT matches a lower printed figure. The first comparison shown in the report is the Nong Bua Lam Phu office. Those three differences are 280,925.22, 246,855.47 and 151,402.22. The [summary comparisons](./v15.39/survey_reports39.csv) show why that explanation cannot be transferred to Bua Yai or Ban Phue. The original signed schedules, change orders and final settlement records would help distinguish revisions from differences in field meaning. The figures do not establish whether any loss occurred.

### What the missing reports could change

| Source of contract summary | Projects | DGA differs from print | ACT differs from print |
| --- | ---: | ---: | ---: |
| ACT document index | 7 | 3 | 0 |
| Separately retained e-GP reports | 3 | 2 | 2 |
| No comparable report in this review | 11 | Unknown | Unknown |

If all eleven unknowns had comparable summaries, from 5 to 16 of 21 DGA amounts could differ from print, and from 2 to 13 of 21 ACT amounts. The bounds move together. Both services agree in the eleven unchecked projects. Each additional common summary adds either one difference to both counts or none to either. The difference in counts is exactly three in all 2,048 binary outcomes. Neither service supplies independent ground truth. The selected documents and shared upstream sources preclude any ranking of service accuracy.

The [DGA search](https://govspending.data.go.th/) used the phrase “อาคารสำนักงานสรรพสามิต” for fiscal years 2561 through 2564. For each year the [page log](./v15.39/survey_pages39.csv) records descending results in steps of 20 through the first short page. The 291 rows contain 286 distinct year and project pairs. Department 0306, project type 3 and a project amount of at least five million yielded [21 projects](./v15.39/survey_prices39.csv). Search years can differ from report years. Repeated page entries, wording variants and changing results limit coverage.

The [source index](./v15.39/survey_sources39.csv) gives response hashes and one-based attachment positions. For the seven new summaries the contract reference, supplier key and local signing day agree across records. The supplier key links the offer to the corresponding line of the summary. The three [retained reports](./v15.39/report_check.csv) use the earlier project, date and award checks. [Counts by source](./v15.39/survey_checks39.csv) separate absent reports from matching ones.

### What a registration date can establish

The [filing sources](./v15.39/filing_sources39.csv) include four indexed business directory excerpts. They point from former to later entities and back. Registry numbers, names and dates align with the corresponding public registration records. Direct directory requests returned search pages. Each excerpt digest covers four extracted lines only. A directory link cannot authenticate a filing.

* **Sa Kaeo**. The later entity registered 55 days after signature and 38 before the recorded finish. Both records share an objective code and capital. The blank receipt and the 71,400 gap between the lowest visible offer and the award remain unexplained.
* **Toner**. The later registration fell on the scheduled sample day, two days after the electronic filing deadline and 41 before signature. Within-day order is unknown. The objective code and capital differ. The blank receipt and the corresponding 2,450 gap remain open.

The [dated observations](./v15.39/filing_evidence39.csv) and [tests](./v15.39/filing_tests39.csv) identify what is still needed. A shared reference must connect a confirmed filing, quotation and committee disposition. All [31 source rechecks](./v15.39/case_watch39.csv) matched earlier digests. All [four historical questions](./v15.39/followup.csv) remain open. These records establish neither coordination nor misconduct.

## What changed in v15.38 · 29 December 2026

The [previous report](https://probing.you/PGE/v15.38/) compared selected offers, contract amounts and printed summaries. It also examined how registry information could be provided at the time of filing.


## Scope and reproduction

In the [wider historical Excise sample](./v15.39/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 284 tables from v15.38 are unchanged. Fields ending in `_satang` use integer satang. Keep all 293 CSVs, the [verification script](./v15.39/check_snapshot.py) and the [hash list](./v15.39/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.39/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.39/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Contract sources and selection

[survey sources39](./v15.39/survey_sources39.csv) · [survey pages39](./v15.39/survey_pages39.csv) · [survey prices39](./v15.39/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.39/survey_reports39.csv) · [survey checks39](./v15.39/survey_checks39.csv) · [case watch39](./v15.39/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.39/filing_sources39.csv) · [filing evidence39](./v15.39/filing_evidence39.csv) · [filing tests39](./v15.39/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.39/contract_sources38.csv) · [contract prices38](./v15.39/contract_prices38.csv) · [offer check38](./v15.39/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.39/revised_checks38.csv) · [bridge checks38](./v15.39/bridge_checks38.csv) · [case watch38](./v15.39/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.39/filing_sources38.csv) · [filing evidence38](./v15.39/filing_evidence38.csv) · [filing tests38](./v15.39/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.39/book_sources37.csv) · [book lines37](./v15.39/book_lines37.csv) · [book checks37](./v15.39/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.39/budget_paths37.csv) · [price checks37](./v15.39/price_checks37.csv) · [case watch37](./v15.39/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.39/filing_sources37.csv) · [filing evidence37](./v15.39/filing_evidence37.csv) · [filing tests37](./v15.39/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.39/finance_sources36.csv) · [transfer items36](./v15.39/transfer_items36.csv) · [transfer checks36](./v15.39/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.39/deposits36.csv) · [funding tests36](./v15.39/funding_tests36.csv) · [case watch36](./v15.39/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.39/filing_sources36.csv) · [filing evidence36](./v15.39/filing_evidence36.csv) · [filing tests36](./v15.39/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.39/plan_sources35.csv) · [plan lines35](./v15.39/plan_lines35.csv) · [plan totals35](./v15.39/plan_totals35.csv) · [plan bridge35](./v15.39/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.39/filing_guides35.csv) · [filing events35](./v15.39/filing_events35.csv) · [filing tests35](./v15.39/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.39/price_fields35.csv) · [case watch35](./v15.39/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.39/korat_sources34.csv) · [korat assets34](./v15.39/korat_assets34.csv) · [korat months34](./v15.39/korat_months34.csv) · [korat transfer34](./v15.39/korat_transfer34.csv)

[korat splits34](./v15.39/korat_splits34.csv) · [korat timing34](./v15.39/korat_timing34.csv) · [korat delays34](./v15.39/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.39/amount_depreciation34.csv) · [amount sources34](./v15.39/amount_sources34.csv) · [amount timing34](./v15.39/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.39/filing_cases34.csv) · [filing examples34](./v15.39/filing_examples34.csv) · [filing counts34](./v15.39/filing_counts34.csv) · [filing sources34](./v15.39/filing_sources34.csv)

[case watch34](./v15.39/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.39/korat_services33.csv) · [service sets33](./v15.39/service_sets33.csv) · [joint sets33](./v15.39/joint_sets33.csv) · [korat groups33](./v15.39/korat_groups33.csv)

[korat contracts33](./v15.39/korat_contracts33.csv) · [korat sources33](./v15.39/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.39/amount_contracts33.csv) · [amount assets33](./v15.39/amount_assets33.csv) · [amount sources33](./v15.39/amount_sources33.csv) · [amount tests33](./v15.39/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.39/filing_sources33.csv) · [filing forms33](./v15.39/filing_forms33.csv) · [filing lookup33](./v15.39/filing_lookup33.csv) · [filing controls33](./v15.39/filing_controls33.csv)

[case sources33](./v15.39/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.39/amount_sources32.csv) · [amount contracts32](./v15.39/amount_contracts32.csv) · [amount ledger32](./v15.39/amount_ledger32.csv) · [amount tests32](./v15.39/amount_tests32.csv)

[equipment sets32](./v15.39/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.39/filing_panels32.csv) · [filing repeats32](./v15.39/filing_repeats32.csv) · [filing groups32](./v15.39/filing_groups32.csv) · [filing sources32](./v15.39/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.39/order_links32.csv) · [method counts32](./v15.39/method_counts32.csv) · [buyer sources32](./v15.39/buyer_sources32.csv) · [offer rows32](./v15.39/offer_rows32.csv)

[portal lines32](./v15.39/portal_lines32.csv) · [portal files32](./v15.39/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.39/calendar31.csv) · [sheets31](./v15.39/sheets31.csv) · [repeats31](./v15.39/repeats31.csv) · [april31](./v15.39/april31.csv)

[monthly sources31](./v15.39/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.39/filing_types31.csv) · [filing links31](./v15.39/filing_links31.csv) · [filing sources31](./v15.39/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.39/amount_sources31.csv) · [amount tests31](./v15.39/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.39/offer_checks30.csv) · [offer rows30](./v15.39/offer_rows30.csv) · [award notes30](./v15.39/award_notes30.csv) · [buyer files30](./v15.39/buyer_files30.csv)

[matched orders30](./v15.39/matched_orders30.csv) · [comparison tests30](./v15.39/comparison_tests30.csv) · [contract lines30](./v15.39/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.39/filing_tests30.csv) · [filing evidence30](./v15.39/filing_evidence30.csv) · [filing sources30](./v15.39/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.39/source_lines30.csv) · [posting tests30](./v15.39/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.39/security_sources29.csv) · [security bridge29](./v15.39/security_bridge29.csv) · [guarantee cohorts29](./v15.39/guarantee_cohorts29.csv) · [fine controls29](./v15.39/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.39/filing_tests29.csv) · [filing examples29](./v15.39/filing_examples29.csv) · [filing cells29](./v15.39/filing_cells29.csv) · [document views29](./v15.39/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.39/order_chain29.csv) · [reference totals29](./v15.39/reference_totals29.csv) · [prior orders29](./v15.39/prior_orders29.csv) · [ebid terms29](./v15.39/ebid_terms29.csv)

[tender objects29](./v15.39/tender_objects29.csv) · [buyer files29](./v15.39/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.39/buyer_files28.csv) · [buyer scope28](./v15.39/buyer_scope28.csv) · [service terms28](./v15.39/service_terms28.csv) · [price steps28](./v15.39/price_steps28.csv)

[reference tests28](./v15.39/reference_tests28.csv) · [order review28](./v15.39/order_review28.csv) · [offer rows28](./v15.39/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.39/filing_fields28.csv) · [filing shapes28](./v15.39/filing_shapes28.csv) · [filing tests28](./v15.39/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.39/carryover28.csv) · [fine limits28](./v15.39/fine_limits28.csv) · [later entries28](./v15.39/later_entries28.csv) · [release limits28](./v15.39/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.39/filing_files27.csv) · [filing groups27](./v15.39/filing_groups27.csv) · [filing pairs27](./v15.39/filing_pairs27.csv) · [filing matches27](./v15.39/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.39/price_intervals.csv) · [deduction tests](./v15.39/deduction_tests.csv) · [deduction windows](./v15.39/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.39/basis_sources.csv) · [service basis](./v15.39/service_basis.csv) · [selection months](./v15.39/selection_months.csv) · [selection rows](./v15.39/selection_rows.csv)

[selection checks](./v15.39/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.39/filing_controls26.csv) · [filing views](./v15.39/filing_views.csv) · [filing alignment](./v15.39/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.39/posting_limits.csv) · [posting offsets](./v15.39/posting_offsets.csv) · [posting windows](./v15.39/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.39/monthly_crosswalk.csv) · [monthly pool](./v15.39/monthly_pool.csv) · [order sources](./v15.39/order_sources.csv) · [project checks](./v15.39/project_checks.csv)

[candidate checks](./v15.39/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.39/filing_replay.csv) · [filing bounds](./v15.39/filing_bounds.csv) · [filing sources](./v15.39/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.39/clearing_inputs.csv) · [clearing flows](./v15.39/clearing_flows.csv) · [paired balances](./v15.39/paired_balances.csv) · [paired paths](./v15.39/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.39/award_rows.csv) · [document times](./v15.39/document_times.csv) · [link review](./v15.39/link_review.csv) · [archive checks](./v15.39/archive_checks.csv)

[date audit](./v15.39/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.39/opening_floor.csv) · [mask tests](./v15.39/mask_tests.csv) · [mask cases](./v15.39/mask_cases.csv) · [filing guides](./v15.39/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.39/line_tests.csv) · [line matches](./v15.39/line_matches.csv) · [opening tests](./v15.39/opening_tests.csv) · [opening matches](./v15.39/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.39/date_checks.csv) · [outage index](./v15.39/outage_index.csv) · [source clocks](./v15.39/source_clocks.csv) · [package clocks](./v15.39/package_clocks.csv)

[transition sources](./v15.39/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.39/instruments.csv) · [excise notices](./v15.39/excise_notices.csv) · [calendar windows](./v15.39/calendar_windows.csv) · [event routes](./v15.39/event_routes.csv)

[comparison sets](./v15.39/comparison_sets.csv) · [goods manual](./v15.39/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.39/benchmark.csv) · [verified](./v15.39/verified.csv) · [recovery](./v15.39/recovery.csv) · [bids](./v15.39/bids.csv)

[gaps](./v15.39/gaps.csv) · [conflicts](./v15.39/conflicts.csv) · [context](./v15.39/context.csv) · [registers](./v15.39/registers.csv)

[annual](./v15.39/annual.csv) · [agreements](./v15.39/agreements.csv) · [followup](./v15.39/followup.csv) · [field audit](./v15.39/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.39/overlap_inputs.csv) · [overlap checks](./v15.39/overlap_checks.csv) · [overlap stress](./v15.39/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.39/report_check.csv) · [row checks](./v15.39/row_checks.csv) · [row order](./v15.39/row_order.csv) · [collector checks](./v15.39/collector_checks.csv)

[position checks](./v15.39/position_checks.csv) · [hidden prices](./v15.39/hidden_prices.csv) · [filing controls](./v15.39/filing_controls.csv) · [archived roles](./v15.39/archived_roles.csv)

[archived slots](./v15.39/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.39/source_files.csv) · [source parts](./v15.39/source_parts.csv) · [archive coverage](./v15.39/archive_coverage.csv) · [source checks](./v15.39/source_checks.csv)

[document checks](./v15.39/document_checks.csv) · [attachment checks](./v15.39/attachment_checks.csv) · [search refresh](./v15.39/search_refresh.csv) · [case refresh](./v15.39/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.39/service_contracts.csv) · [service returns](./v15.39/service_returns.csv) · [service sample](./v15.39/service_sample.csv) · [annual lines](./v15.39/annual_lines.csv)

[annual parts](./v15.39/annual_parts.csv) · [agency scan](./v15.39/agency_scan.csv) · [agency parts](./v15.39/agency_parts.csv) · [fiscal review](./v15.39/fiscal_review.csv)

[construction files](./v15.39/construction_files.csv) · [cost bids](./v15.39/cost_bids.csv) · [contract fields](./v15.39/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.39/buyer_review.csv) · [buyer pairs](./v15.39/buyer_pairs.csv) · [buyer sources](./v15.39/buyer_sources.csv) · [selection log](./v15.39/selection_log.csv)

[selection controls](./v15.39/selection_controls.csv) · [pair candidates](./v15.39/pair_candidates.csv) · [key checks](./v15.39/key_checks.csv) · [year window](./v15.39/year_window.csv)

[window controls](./v15.39/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.39/date_fields.csv) · [date pairs](./v15.39/date_pairs.csv) · [date rules](./v15.39/date_rules.csv) · [form timing](./v15.39/form_timing.csv)

[legal forms](./v15.39/legal_forms.csv) · [display groups](./v15.39/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.39/monthly_reading.csv) · [schedule index](./v15.39/schedule_index.csv) · [progress](./v15.39/progress.csv) · [drafts](./v15.39/drafts.csv)

[stage check](./v15.39/stage_check.csv) · [stage inputs](./v15.39/stage_inputs.csv) · [stage blocks](./v15.39/stage_blocks.csv) · [stage order](./v15.39/stage_order.csv)

[direction checks](./v15.39/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.39/survey_lines.csv) · [price models](./v15.39/price_models.csv) · [estimate lines](./v15.39/estimate_lines.csv) · [quantity tests](./v15.39/quantity_tests.csv)

[whole fits](./v15.39/whole_fits.csv) · [nearby](./v15.39/nearby.csv) · [k rules](./v15.39/k_rules.csv) · [k months](./v15.39/k_months.csv)

[k ranges](./v15.39/k_ranges.csv) · [candidate prices](./v15.39/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.39/office_periods.csv) · [office refresh](./v15.39/office_refresh.csv) · [office trace](./v15.39/office_trace.csv) · [office choices](./v15.39/office_choices.csv)

[office stocks](./v15.39/office_stocks.csv) · [account checks](./v15.39/account_checks.csv) · [offset limits](./v15.39/offset_limits.csv) · [opening pairs](./v15.39/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.39/stock_paths.csv) · [credit share](./v15.39/credit_share.csv) · [boundary tests](./v15.39/boundary_tests.csv) · [boundary paths](./v15.39/boundary_paths.csv)

[timing checks](./v15.39/timing_checks.csv) · [amount stocks](./v15.39/amount_stocks.csv) · [amount timing](./v15.39/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.39/amount_replay.csv) · [amount bounds](./v15.39/amount_bounds.csv) · [amount relaxation](./v15.39/amount_relaxation.csv) · [amount omissions](./v15.39/amount_omissions.csv)

[amount subsets](./v15.39/amount_subsets.csv) · [amount choices](./v15.39/amount_choices.csv) · [amount witnesses](./v15.39/amount_witnesses.csv)
