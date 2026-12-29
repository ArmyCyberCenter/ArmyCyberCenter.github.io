# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.41/) · [Contract gaps](https://probing.you/PGE/v15.41/#review41) · [Compare changes](https://probing.you/PGE/v15.41/#accounts41) · [Filing evidence](https://probing.you/PGE/v15.41/#records41)

## What changed in v15.41 · Evidence through 29 December 2026

**A blank change field cannot rule out an amendment.** Thirteen projects with an empty field in the procurement records have a change entry in the construction transparency records. Seven show different old and new amounts. These examples concern other projects. The [four historical questions](./v15.41/followup.csv) remain open.

[![Of 113 shared project IDs, 13 have change records in CoST while the other source leaves the field empty. Seven have different prices.](./coverage.svg)](https://probing.you/PGE/v15.41/#review41)

### What evidence distinguishes old and new prices?

The [ACT catalogue](https://opendata.actai.co/dataset/ds_001_001) distinguishes its procurement and construction transparency sources with the is_cost flag. We reviewed all rows in four procurement files chosen for the reference cases and the last numbered file in each year from 2015 through 2022. The last eight files contained CoST records. This is a file-based comparison across agencies.

| Source | Rows | Projects with change lists | Change entries |
| --- | ---: | ---: | ---: |
| Procurement files | 107,259 | 0 | 0 |
| CoST files | 1,402 | 276 | 285 |

The 108,661 rows contain 108,548 distinct project IDs. All 113 common IDs had the same signing day. Supplier text matched in 107 after removing whitespace, including every one of the 13 with a change list. The six other labels cannot be adjudicated from text alone. Of 285 change entries, prices differed in 93, were equal in 183 and lacked a comparable pair in nine. [Selection and counts](./v15.41/archive_scope41.csv) · [Source hashes and locators](./v15.41/archive_files41.csv)

Two of the 13 also appear in the previous 5,873-project comparison. The [change table](./v15.41/changes41.csv) gives positions in the 2021 CoST file numbered 191. Amounts are in baht.

| Example | Earlier | Updated | Difference | DGA matches | ACT detail matches |
| --- | ---: | ---: | ---: | --- | --- |
| A · row 391 | 8,999,000.00 | 8,997,830.40 | 1,169.60 | Updated | Updated |
| B · row 418 | 74,389,966.00 | 72,361,485.34 | 2,028,480.66 | Earlier | Updated |

The indexed e-GP summary in B confirms the updated amount. The index in A returned no summary. Each comparison has one contract and one change entry under the same project. The original and revised start and end dates agree. The price-reason field contains a dash in both. The data support no universal rule that DGA always supplies one stage.

### The four remaining gaps

* **Bua Yai**. The ACT detail matches the printed summary. DGA is higher by 85,926.83.
* **Ban Phue**. The ACT detail matches DGA, which is higher than print by 574,613.72.
* **Sa Kaeo**. Eight filings and seven visible prices leave one unresolved link. The lowest visible offer exceeds the award by 71,400.
* **Toner**. Two filings and one visible price leave one unresolved link. The corresponding difference is 2,450.

Neither construction target appeared in the eight CoST files. Check the signed terms, dated changes, acceptance and settlement records before assigning a cause. [Contract evidence](./v15.41/agreement41.csv) · [31 unchanged source checks](./v15.41/case_watch41.csv)

A storage reference can appear before final confirmation. Receipt, matching contents and the committee decision therefore require separate evidence. The [electronic transactions text](https://www.etda.or.th/getattachment/f2c20e25-bcd4-4920-a7b0-b6c350833c43/Electronic-Transactions-Act-B-E-2544-%28Amendment%29.aspx#page=12) and bidder guides inform these tests. Application depends on the relevant terms and system version. [Source notes](./v15.41/filing_sources41.csv) · [Observations](./v15.41/filing_evidence41.csv) · [Checks](./v15.41/filing_tests41.csv)

### What can be published safely?

[DGA 8-2569 version 2.0](https://standard.dga.or.th/std_8-2569_v2/) recommends reassessing sensitivity when data are combined. The notice replaces the earlier edition for DGA and offers guidance to other agencies. The signed document and page body agree on the notice number. A download label differs. Both official routes returned the same signed PDF.

Our [handling review](./v15.41/framework41.csv) separates public comparisons from the supplier keys used to test them. Source locators support audit and may allow records to be found again. The review does not assign official classifications or apply a new standard retroactively. A future join needs a fresh disclosure review. These records cannot establish loss, collusion or misconduct.

## What changed in v15.40 · 29 December 2026

The [preceding review](https://probing.you/PGE/v15.40/) distinguished nearest-baht rounding from larger contract differences and separated the all-bidder report from the ranking. The earlier tables remain available unchanged.


## Scope and reproduction

In the [wider historical Excise sample](./v15.41/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 302 tables from v15.40 are unchanged. Fields ending in `_satang` use integer satang. Keep all 311 CSVs, the [verification script](./v15.41/check_snapshot.py) and the [hash list](./v15.41/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.41/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.41/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Archive coverage and recorded changes

[archive files41](./v15.41/archive_files41.csv) · [archive scope41](./v15.41/archive_scope41.csv) · [changes41](./v15.41/changes41.csv)

### Contract checks and release decisions

[agreement41](./v15.41/agreement41.csv) · [framework41](./v15.41/framework41.csv) · [case watch41](./v15.41/case_watch41.csv)

### Receipt and content tests

[filing sources41](./v15.41/filing_sources41.csv) · [filing evidence41](./v15.41/filing_evidence41.csv) · [filing tests41](./v15.41/filing_tests41.csv)

### Archive files and rounding

[archive files40](./v15.41/archive_files40.csv) · [archive flow40](./v15.41/archive_flow40.csv) · [precision40](./v15.41/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.41/agreement40.csv) · [timing40](./v15.41/timing40.csv) · [case watch40](./v15.41/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.41/filing_sources40.csv) · [filing evidence40](./v15.41/filing_evidence40.csv) · [filing tests40](./v15.41/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.41/survey_sources39.csv) · [survey pages39](./v15.41/survey_pages39.csv) · [survey prices39](./v15.41/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.41/survey_reports39.csv) · [survey checks39](./v15.41/survey_checks39.csv) · [case watch39](./v15.41/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.41/filing_sources39.csv) · [filing evidence39](./v15.41/filing_evidence39.csv) · [filing tests39](./v15.41/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.41/contract_sources38.csv) · [contract prices38](./v15.41/contract_prices38.csv) · [offer check38](./v15.41/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.41/revised_checks38.csv) · [bridge checks38](./v15.41/bridge_checks38.csv) · [case watch38](./v15.41/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.41/filing_sources38.csv) · [filing evidence38](./v15.41/filing_evidence38.csv) · [filing tests38](./v15.41/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.41/book_sources37.csv) · [book lines37](./v15.41/book_lines37.csv) · [book checks37](./v15.41/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.41/budget_paths37.csv) · [price checks37](./v15.41/price_checks37.csv) · [case watch37](./v15.41/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.41/filing_sources37.csv) · [filing evidence37](./v15.41/filing_evidence37.csv) · [filing tests37](./v15.41/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.41/finance_sources36.csv) · [transfer items36](./v15.41/transfer_items36.csv) · [transfer checks36](./v15.41/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.41/deposits36.csv) · [funding tests36](./v15.41/funding_tests36.csv) · [case watch36](./v15.41/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.41/filing_sources36.csv) · [filing evidence36](./v15.41/filing_evidence36.csv) · [filing tests36](./v15.41/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.41/plan_sources35.csv) · [plan lines35](./v15.41/plan_lines35.csv) · [plan totals35](./v15.41/plan_totals35.csv) · [plan bridge35](./v15.41/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.41/filing_guides35.csv) · [filing events35](./v15.41/filing_events35.csv) · [filing tests35](./v15.41/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.41/price_fields35.csv) · [case watch35](./v15.41/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.41/korat_sources34.csv) · [korat assets34](./v15.41/korat_assets34.csv) · [korat months34](./v15.41/korat_months34.csv) · [korat transfer34](./v15.41/korat_transfer34.csv)

[korat splits34](./v15.41/korat_splits34.csv) · [korat timing34](./v15.41/korat_timing34.csv) · [korat delays34](./v15.41/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.41/amount_depreciation34.csv) · [amount sources34](./v15.41/amount_sources34.csv) · [amount timing34](./v15.41/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.41/filing_cases34.csv) · [filing examples34](./v15.41/filing_examples34.csv) · [filing counts34](./v15.41/filing_counts34.csv) · [filing sources34](./v15.41/filing_sources34.csv)

[case watch34](./v15.41/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.41/korat_services33.csv) · [service sets33](./v15.41/service_sets33.csv) · [joint sets33](./v15.41/joint_sets33.csv) · [korat groups33](./v15.41/korat_groups33.csv)

[korat contracts33](./v15.41/korat_contracts33.csv) · [korat sources33](./v15.41/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.41/amount_contracts33.csv) · [amount assets33](./v15.41/amount_assets33.csv) · [amount sources33](./v15.41/amount_sources33.csv) · [amount tests33](./v15.41/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.41/filing_sources33.csv) · [filing forms33](./v15.41/filing_forms33.csv) · [filing lookup33](./v15.41/filing_lookup33.csv) · [filing controls33](./v15.41/filing_controls33.csv)

[case sources33](./v15.41/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.41/amount_sources32.csv) · [amount contracts32](./v15.41/amount_contracts32.csv) · [amount ledger32](./v15.41/amount_ledger32.csv) · [amount tests32](./v15.41/amount_tests32.csv)

[equipment sets32](./v15.41/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.41/filing_panels32.csv) · [filing repeats32](./v15.41/filing_repeats32.csv) · [filing groups32](./v15.41/filing_groups32.csv) · [filing sources32](./v15.41/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.41/order_links32.csv) · [method counts32](./v15.41/method_counts32.csv) · [buyer sources32](./v15.41/buyer_sources32.csv) · [offer rows32](./v15.41/offer_rows32.csv)

[portal lines32](./v15.41/portal_lines32.csv) · [portal files32](./v15.41/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.41/calendar31.csv) · [sheets31](./v15.41/sheets31.csv) · [repeats31](./v15.41/repeats31.csv) · [april31](./v15.41/april31.csv)

[monthly sources31](./v15.41/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.41/filing_types31.csv) · [filing links31](./v15.41/filing_links31.csv) · [filing sources31](./v15.41/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.41/amount_sources31.csv) · [amount tests31](./v15.41/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.41/offer_checks30.csv) · [offer rows30](./v15.41/offer_rows30.csv) · [award notes30](./v15.41/award_notes30.csv) · [buyer files30](./v15.41/buyer_files30.csv)

[matched orders30](./v15.41/matched_orders30.csv) · [comparison tests30](./v15.41/comparison_tests30.csv) · [contract lines30](./v15.41/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.41/filing_tests30.csv) · [filing evidence30](./v15.41/filing_evidence30.csv) · [filing sources30](./v15.41/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.41/source_lines30.csv) · [posting tests30](./v15.41/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.41/security_sources29.csv) · [security bridge29](./v15.41/security_bridge29.csv) · [guarantee cohorts29](./v15.41/guarantee_cohorts29.csv) · [fine controls29](./v15.41/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.41/filing_tests29.csv) · [filing examples29](./v15.41/filing_examples29.csv) · [filing cells29](./v15.41/filing_cells29.csv) · [document views29](./v15.41/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.41/order_chain29.csv) · [reference totals29](./v15.41/reference_totals29.csv) · [prior orders29](./v15.41/prior_orders29.csv) · [ebid terms29](./v15.41/ebid_terms29.csv)

[tender objects29](./v15.41/tender_objects29.csv) · [buyer files29](./v15.41/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.41/buyer_files28.csv) · [buyer scope28](./v15.41/buyer_scope28.csv) · [service terms28](./v15.41/service_terms28.csv) · [price steps28](./v15.41/price_steps28.csv)

[reference tests28](./v15.41/reference_tests28.csv) · [order review28](./v15.41/order_review28.csv) · [offer rows28](./v15.41/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.41/filing_fields28.csv) · [filing shapes28](./v15.41/filing_shapes28.csv) · [filing tests28](./v15.41/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.41/carryover28.csv) · [fine limits28](./v15.41/fine_limits28.csv) · [later entries28](./v15.41/later_entries28.csv) · [release limits28](./v15.41/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.41/filing_files27.csv) · [filing groups27](./v15.41/filing_groups27.csv) · [filing pairs27](./v15.41/filing_pairs27.csv) · [filing matches27](./v15.41/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.41/price_intervals.csv) · [deduction tests](./v15.41/deduction_tests.csv) · [deduction windows](./v15.41/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.41/basis_sources.csv) · [service basis](./v15.41/service_basis.csv) · [selection months](./v15.41/selection_months.csv) · [selection rows](./v15.41/selection_rows.csv)

[selection checks](./v15.41/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.41/filing_controls26.csv) · [filing views](./v15.41/filing_views.csv) · [filing alignment](./v15.41/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.41/posting_limits.csv) · [posting offsets](./v15.41/posting_offsets.csv) · [posting windows](./v15.41/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.41/monthly_crosswalk.csv) · [monthly pool](./v15.41/monthly_pool.csv) · [order sources](./v15.41/order_sources.csv) · [project checks](./v15.41/project_checks.csv)

[candidate checks](./v15.41/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.41/filing_replay.csv) · [filing bounds](./v15.41/filing_bounds.csv) · [filing sources](./v15.41/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.41/clearing_inputs.csv) · [clearing flows](./v15.41/clearing_flows.csv) · [paired balances](./v15.41/paired_balances.csv) · [paired paths](./v15.41/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.41/award_rows.csv) · [document times](./v15.41/document_times.csv) · [link review](./v15.41/link_review.csv) · [archive checks](./v15.41/archive_checks.csv)

[date audit](./v15.41/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.41/opening_floor.csv) · [mask tests](./v15.41/mask_tests.csv) · [mask cases](./v15.41/mask_cases.csv) · [filing guides](./v15.41/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.41/line_tests.csv) · [line matches](./v15.41/line_matches.csv) · [opening tests](./v15.41/opening_tests.csv) · [opening matches](./v15.41/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.41/date_checks.csv) · [outage index](./v15.41/outage_index.csv) · [source clocks](./v15.41/source_clocks.csv) · [package clocks](./v15.41/package_clocks.csv)

[transition sources](./v15.41/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.41/instruments.csv) · [excise notices](./v15.41/excise_notices.csv) · [calendar windows](./v15.41/calendar_windows.csv) · [event routes](./v15.41/event_routes.csv)

[comparison sets](./v15.41/comparison_sets.csv) · [goods manual](./v15.41/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.41/benchmark.csv) · [verified](./v15.41/verified.csv) · [recovery](./v15.41/recovery.csv) · [bids](./v15.41/bids.csv)

[gaps](./v15.41/gaps.csv) · [conflicts](./v15.41/conflicts.csv) · [context](./v15.41/context.csv) · [registers](./v15.41/registers.csv)

[annual](./v15.41/annual.csv) · [agreements](./v15.41/agreements.csv) · [followup](./v15.41/followup.csv) · [field audit](./v15.41/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.41/overlap_inputs.csv) · [overlap checks](./v15.41/overlap_checks.csv) · [overlap stress](./v15.41/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.41/report_check.csv) · [row checks](./v15.41/row_checks.csv) · [row order](./v15.41/row_order.csv) · [collector checks](./v15.41/collector_checks.csv)

[position checks](./v15.41/position_checks.csv) · [hidden prices](./v15.41/hidden_prices.csv) · [filing controls](./v15.41/filing_controls.csv) · [archived roles](./v15.41/archived_roles.csv)

[archived slots](./v15.41/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.41/source_files.csv) · [source parts](./v15.41/source_parts.csv) · [archive coverage](./v15.41/archive_coverage.csv) · [source checks](./v15.41/source_checks.csv)

[document checks](./v15.41/document_checks.csv) · [attachment checks](./v15.41/attachment_checks.csv) · [search refresh](./v15.41/search_refresh.csv) · [case refresh](./v15.41/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.41/service_contracts.csv) · [service returns](./v15.41/service_returns.csv) · [service sample](./v15.41/service_sample.csv) · [annual lines](./v15.41/annual_lines.csv)

[annual parts](./v15.41/annual_parts.csv) · [agency scan](./v15.41/agency_scan.csv) · [agency parts](./v15.41/agency_parts.csv) · [fiscal review](./v15.41/fiscal_review.csv)

[construction files](./v15.41/construction_files.csv) · [cost bids](./v15.41/cost_bids.csv) · [contract fields](./v15.41/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.41/buyer_review.csv) · [buyer pairs](./v15.41/buyer_pairs.csv) · [buyer sources](./v15.41/buyer_sources.csv) · [selection log](./v15.41/selection_log.csv)

[selection controls](./v15.41/selection_controls.csv) · [pair candidates](./v15.41/pair_candidates.csv) · [key checks](./v15.41/key_checks.csv) · [year window](./v15.41/year_window.csv)

[window controls](./v15.41/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.41/date_fields.csv) · [date pairs](./v15.41/date_pairs.csv) · [date rules](./v15.41/date_rules.csv) · [form timing](./v15.41/form_timing.csv)

[legal forms](./v15.41/legal_forms.csv) · [display groups](./v15.41/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.41/monthly_reading.csv) · [schedule index](./v15.41/schedule_index.csv) · [progress](./v15.41/progress.csv) · [drafts](./v15.41/drafts.csv)

[stage check](./v15.41/stage_check.csv) · [stage inputs](./v15.41/stage_inputs.csv) · [stage blocks](./v15.41/stage_blocks.csv) · [stage order](./v15.41/stage_order.csv)

[direction checks](./v15.41/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.41/survey_lines.csv) · [price models](./v15.41/price_models.csv) · [estimate lines](./v15.41/estimate_lines.csv) · [quantity tests](./v15.41/quantity_tests.csv)

[whole fits](./v15.41/whole_fits.csv) · [nearby](./v15.41/nearby.csv) · [k rules](./v15.41/k_rules.csv) · [k months](./v15.41/k_months.csv)

[k ranges](./v15.41/k_ranges.csv) · [candidate prices](./v15.41/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.41/office_periods.csv) · [office refresh](./v15.41/office_refresh.csv) · [office trace](./v15.41/office_trace.csv) · [office choices](./v15.41/office_choices.csv)

[office stocks](./v15.41/office_stocks.csv) · [account checks](./v15.41/account_checks.csv) · [offset limits](./v15.41/offset_limits.csv) · [opening pairs](./v15.41/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.41/stock_paths.csv) · [credit share](./v15.41/credit_share.csv) · [boundary tests](./v15.41/boundary_tests.csv) · [boundary paths](./v15.41/boundary_paths.csv)

[timing checks](./v15.41/timing_checks.csv) · [amount stocks](./v15.41/amount_stocks.csv) · [amount timing](./v15.41/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.41/amount_replay.csv) · [amount bounds](./v15.41/amount_bounds.csv) · [amount relaxation](./v15.41/amount_relaxation.csv) · [amount omissions](./v15.41/amount_omissions.csv)

[amount subsets](./v15.41/amount_subsets.csv) · [amount choices](./v15.41/amount_choices.csv) · [amount witnesses](./v15.41/amount_witnesses.csv)
