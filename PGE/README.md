# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.40/) · [Compare amounts](https://probing.you/PGE/v15.40/#review40) · [Switch fields](https://probing.you/PGE/v15.40/#accounts40) · [Trace submissions](https://probing.you/PGE/v15.40/#records40)

## What changed in v15.40 · 29 December 2026

**Rounding accounts for a separate 35-satang difference at Ban Phue. Both large construction differences remain unexplained.** Four pairs of [ACT document](https://opendata.actai.co/dataset/ds_001_002) and [winner files](https://opendata.actai.co/dataset/ds_001_006) allow a comparison across 5,873 linked projects. Figures below are in baht.

[![Of 5,873 linked projects, 209 winner amounts and 310 project totals still differ from the contract detail after rounding.](./coverage.svg)](https://probing.you/PGE/v15.40/#accounts40)

### Which amounts can rounding reconcile?

| Project | ACT winner | ACT contract detail | DGA | Printed summary | DGA less print |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ban Phue | 14,165,500.00 | 14,165,499.65 | 14,165,499.65 | 13,590,885.93 | 574,613.72 |
| Bua Yai | 9,881,330.00 | 9,795,403.17 | 9,881,330.00 | 9,795,403.17 | 85,926.83 |
| Phimai | 6,332,481.00 | 6,332,481.00 | 6,332,481.00 | 6,332,481.00 | 0.00 |

At **Ban Phue**, rounding the detail to the nearest whole baht reproduces the winner field. The [capture date](./v15.40/timing40.csv) is 21 days before the listed end date. The record describes delivery as on schedule. The printed summary describes completion. The timestamps cannot date a change in contract value.

At **Bua Yai**, the detail matches print. Rounding it gives 9,795,403.00, still well below the winner field. Both construction cases need signed schedules, amendments and final settlement evidence to establish the reason. The [four comparisons](./v15.40/agreement40.csv) also include Sa Kaeo, where matching financial fields cannot identify a submission.

### A check that keeps the same denominator

| Archived field compared with I0 detail | Exact | Additional matches after rounding | Still different |
| --- | ---: | ---: | ---: |
| Winner amount | 5,159 | 505 | 209 |
| Project total | 5,061 | 502 | 310 |

All 5,873 amounts in each comparison field were whole baht. The contract detail had a fractional amount in 617 records. Of 43 details ending in .50, the winner amount was exactly half a baht higher in 41. The other two differed by more. Rounding half to even would miss 25 of the 41 upward ties. The calculation tests consistency with a rule and cannot establish the system’s implementation.

In the 103 projects where the two comparison fields differed, the winner field matched 98 details exactly and three more after rounding. The project total matched none. Among the 2,626 links sharing the two construction cases’ document type and method codes, 170 winner amounts and 228 project totals remained different. [Explore all 40 comparisons](./v15.40/precision40.csv).

The [eight source files](./v15.40/archive_files40.csv) were chosen because they contain the four reference projects. Their hashes matched earlier captures. We counted 7,557 document rows. The [exclusion table](./v15.40/archive_flow40.csv) separates 176 rows without a unique winner pairing, 277 with missing or multiple contract details, 284 with unusable fields and 947 that failed the exact linkage criteria. Missing fields can prevent matching. Use project, supplier, contract reference and signing day before testing price. The comparison covers selected archive files across agencies. It cannot measure the department’s overall error rate.

### Which records could link the two submissions?

* **Sa Kaeo**. Eight bidders and seven visible prices leave one link unresolved. Under [clause 55 of the 2017 regulation](https://thapput.moph.go.th/2024/attachments/article/504/MOIT2-1-5-2.pdf#page=19), a ranking of at most three leaves at least five outside it. The report covering all bidders and their prices is the relevant comparison. The lowest visible offer exceeds the award by 71,400.
* **Toner**. Two bidders and one visible price leave one link unresolved. Compare the electronic receipt with the sample assessment and committee disposition. The sample deadline fell two days after the filing deadline. The corresponding price difference is 2,450. A [separate agency audit](https://wp.ocsb.go.th/wp-content/uploads/2023/03/11210-8494.pdf#page=24) documents two electronic offers despite a download and printing problem. It supplies no evidence that such a failure occurred here.

The [filing evidence](./v15.40/filing_evidence40.csv), [record tests](./v15.40/filing_tests40.csv) and [source notes](./v15.40/filing_sources40.csv) distinguish procedural leads from case documents. All [31 public rechecks](./v15.40/case_watch40.csv) matched their earlier digests. The [four historical questions](./v15.40/followup.csv) remain open. These figures establish neither financial loss nor misconduct.

## What changed in v15.39 · 29 December 2026

The [preceding review](https://probing.you/PGE/v15.39/) compared 21 construction projects and ten summaries. It also checked reciprocal business directory links. These earlier exhibits remain available unchanged.


## Scope and reproduction

In the [wider historical Excise sample](./v15.40/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 293 tables from v15.39 are unchanged. Fields ending in `_satang` use integer satang. Keep all 302 CSVs, the [verification script](./v15.40/check_snapshot.py) and the [hash list](./v15.40/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.40/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.40/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Archive files and rounding

[archive files40](./v15.40/archive_files40.csv) · [archive flow40](./v15.40/archive_flow40.csv) · [precision40](./v15.40/precision40.csv)

### Contract amounts and dates

[agreement40](./v15.40/agreement40.csv) · [timing40](./v15.40/timing40.csv) · [case watch40](./v15.40/case_watch40.csv)

### Submission evidence and report requirements

[filing sources40](./v15.40/filing_sources40.csv) · [filing evidence40](./v15.40/filing_evidence40.csv) · [filing tests40](./v15.40/filing_tests40.csv)

### Contract sources and selection

[survey sources39](./v15.40/survey_sources39.csv) · [survey pages39](./v15.40/survey_pages39.csv) · [survey prices39](./v15.40/survey_prices39.csv)

### Summary comparisons and source checks

[survey reports39](./v15.40/survey_reports39.csv) · [survey checks39](./v15.40/survey_checks39.csv) · [case watch39](./v15.40/case_watch39.csv)

### Filing evidence and registration

[filing sources39](./v15.40/filing_sources39.csv) · [filing evidence39](./v15.40/filing_evidence39.csv) · [filing tests39](./v15.40/filing_tests39.csv)

### Agreement sources and price fields

[contract sources38](./v15.40/contract_sources38.csv) · [contract prices38](./v15.40/contract_prices38.csv) · [offer check38](./v15.40/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.40/revised_checks38.csv) · [bridge checks38](./v15.40/bridge_checks38.csv) · [case watch38](./v15.40/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.40/filing_sources38.csv) · [filing evidence38](./v15.40/filing_evidence38.csv) · [filing tests38](./v15.40/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.40/book_sources37.csv) · [book lines37](./v15.40/book_lines37.csv) · [book checks37](./v15.40/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.40/budget_paths37.csv) · [price checks37](./v15.40/price_checks37.csv) · [case watch37](./v15.40/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.40/filing_sources37.csv) · [filing evidence37](./v15.40/filing_evidence37.csv) · [filing tests37](./v15.40/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.40/finance_sources36.csv) · [transfer items36](./v15.40/transfer_items36.csv) · [transfer checks36](./v15.40/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.40/deposits36.csv) · [funding tests36](./v15.40/funding_tests36.csv) · [case watch36](./v15.40/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.40/filing_sources36.csv) · [filing evidence36](./v15.40/filing_evidence36.csv) · [filing tests36](./v15.40/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.40/plan_sources35.csv) · [plan lines35](./v15.40/plan_lines35.csv) · [plan totals35](./v15.40/plan_totals35.csv) · [plan bridge35](./v15.40/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.40/filing_guides35.csv) · [filing events35](./v15.40/filing_events35.csv) · [filing tests35](./v15.40/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.40/price_fields35.csv) · [case watch35](./v15.40/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.40/korat_sources34.csv) · [korat assets34](./v15.40/korat_assets34.csv) · [korat months34](./v15.40/korat_months34.csv) · [korat transfer34](./v15.40/korat_transfer34.csv)

[korat splits34](./v15.40/korat_splits34.csv) · [korat timing34](./v15.40/korat_timing34.csv) · [korat delays34](./v15.40/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.40/amount_depreciation34.csv) · [amount sources34](./v15.40/amount_sources34.csv) · [amount timing34](./v15.40/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.40/filing_cases34.csv) · [filing examples34](./v15.40/filing_examples34.csv) · [filing counts34](./v15.40/filing_counts34.csv) · [filing sources34](./v15.40/filing_sources34.csv)

[case watch34](./v15.40/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.40/korat_services33.csv) · [service sets33](./v15.40/service_sets33.csv) · [joint sets33](./v15.40/joint_sets33.csv) · [korat groups33](./v15.40/korat_groups33.csv)

[korat contracts33](./v15.40/korat_contracts33.csv) · [korat sources33](./v15.40/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.40/amount_contracts33.csv) · [amount assets33](./v15.40/amount_assets33.csv) · [amount sources33](./v15.40/amount_sources33.csv) · [amount tests33](./v15.40/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.40/filing_sources33.csv) · [filing forms33](./v15.40/filing_forms33.csv) · [filing lookup33](./v15.40/filing_lookup33.csv) · [filing controls33](./v15.40/filing_controls33.csv)

[case sources33](./v15.40/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.40/amount_sources32.csv) · [amount contracts32](./v15.40/amount_contracts32.csv) · [amount ledger32](./v15.40/amount_ledger32.csv) · [amount tests32](./v15.40/amount_tests32.csv)

[equipment sets32](./v15.40/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.40/filing_panels32.csv) · [filing repeats32](./v15.40/filing_repeats32.csv) · [filing groups32](./v15.40/filing_groups32.csv) · [filing sources32](./v15.40/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.40/order_links32.csv) · [method counts32](./v15.40/method_counts32.csv) · [buyer sources32](./v15.40/buyer_sources32.csv) · [offer rows32](./v15.40/offer_rows32.csv)

[portal lines32](./v15.40/portal_lines32.csv) · [portal files32](./v15.40/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.40/calendar31.csv) · [sheets31](./v15.40/sheets31.csv) · [repeats31](./v15.40/repeats31.csv) · [april31](./v15.40/april31.csv)

[monthly sources31](./v15.40/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.40/filing_types31.csv) · [filing links31](./v15.40/filing_links31.csv) · [filing sources31](./v15.40/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.40/amount_sources31.csv) · [amount tests31](./v15.40/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.40/offer_checks30.csv) · [offer rows30](./v15.40/offer_rows30.csv) · [award notes30](./v15.40/award_notes30.csv) · [buyer files30](./v15.40/buyer_files30.csv)

[matched orders30](./v15.40/matched_orders30.csv) · [comparison tests30](./v15.40/comparison_tests30.csv) · [contract lines30](./v15.40/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.40/filing_tests30.csv) · [filing evidence30](./v15.40/filing_evidence30.csv) · [filing sources30](./v15.40/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.40/source_lines30.csv) · [posting tests30](./v15.40/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.40/security_sources29.csv) · [security bridge29](./v15.40/security_bridge29.csv) · [guarantee cohorts29](./v15.40/guarantee_cohorts29.csv) · [fine controls29](./v15.40/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.40/filing_tests29.csv) · [filing examples29](./v15.40/filing_examples29.csv) · [filing cells29](./v15.40/filing_cells29.csv) · [document views29](./v15.40/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.40/order_chain29.csv) · [reference totals29](./v15.40/reference_totals29.csv) · [prior orders29](./v15.40/prior_orders29.csv) · [ebid terms29](./v15.40/ebid_terms29.csv)

[tender objects29](./v15.40/tender_objects29.csv) · [buyer files29](./v15.40/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.40/buyer_files28.csv) · [buyer scope28](./v15.40/buyer_scope28.csv) · [service terms28](./v15.40/service_terms28.csv) · [price steps28](./v15.40/price_steps28.csv)

[reference tests28](./v15.40/reference_tests28.csv) · [order review28](./v15.40/order_review28.csv) · [offer rows28](./v15.40/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.40/filing_fields28.csv) · [filing shapes28](./v15.40/filing_shapes28.csv) · [filing tests28](./v15.40/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.40/carryover28.csv) · [fine limits28](./v15.40/fine_limits28.csv) · [later entries28](./v15.40/later_entries28.csv) · [release limits28](./v15.40/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.40/filing_files27.csv) · [filing groups27](./v15.40/filing_groups27.csv) · [filing pairs27](./v15.40/filing_pairs27.csv) · [filing matches27](./v15.40/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.40/price_intervals.csv) · [deduction tests](./v15.40/deduction_tests.csv) · [deduction windows](./v15.40/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.40/basis_sources.csv) · [service basis](./v15.40/service_basis.csv) · [selection months](./v15.40/selection_months.csv) · [selection rows](./v15.40/selection_rows.csv)

[selection checks](./v15.40/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.40/filing_controls26.csv) · [filing views](./v15.40/filing_views.csv) · [filing alignment](./v15.40/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.40/posting_limits.csv) · [posting offsets](./v15.40/posting_offsets.csv) · [posting windows](./v15.40/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.40/monthly_crosswalk.csv) · [monthly pool](./v15.40/monthly_pool.csv) · [order sources](./v15.40/order_sources.csv) · [project checks](./v15.40/project_checks.csv)

[candidate checks](./v15.40/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.40/filing_replay.csv) · [filing bounds](./v15.40/filing_bounds.csv) · [filing sources](./v15.40/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.40/clearing_inputs.csv) · [clearing flows](./v15.40/clearing_flows.csv) · [paired balances](./v15.40/paired_balances.csv) · [paired paths](./v15.40/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.40/award_rows.csv) · [document times](./v15.40/document_times.csv) · [link review](./v15.40/link_review.csv) · [archive checks](./v15.40/archive_checks.csv)

[date audit](./v15.40/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.40/opening_floor.csv) · [mask tests](./v15.40/mask_tests.csv) · [mask cases](./v15.40/mask_cases.csv) · [filing guides](./v15.40/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.40/line_tests.csv) · [line matches](./v15.40/line_matches.csv) · [opening tests](./v15.40/opening_tests.csv) · [opening matches](./v15.40/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.40/date_checks.csv) · [outage index](./v15.40/outage_index.csv) · [source clocks](./v15.40/source_clocks.csv) · [package clocks](./v15.40/package_clocks.csv)

[transition sources](./v15.40/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.40/instruments.csv) · [excise notices](./v15.40/excise_notices.csv) · [calendar windows](./v15.40/calendar_windows.csv) · [event routes](./v15.40/event_routes.csv)

[comparison sets](./v15.40/comparison_sets.csv) · [goods manual](./v15.40/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.40/benchmark.csv) · [verified](./v15.40/verified.csv) · [recovery](./v15.40/recovery.csv) · [bids](./v15.40/bids.csv)

[gaps](./v15.40/gaps.csv) · [conflicts](./v15.40/conflicts.csv) · [context](./v15.40/context.csv) · [registers](./v15.40/registers.csv)

[annual](./v15.40/annual.csv) · [agreements](./v15.40/agreements.csv) · [followup](./v15.40/followup.csv) · [field audit](./v15.40/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.40/overlap_inputs.csv) · [overlap checks](./v15.40/overlap_checks.csv) · [overlap stress](./v15.40/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.40/report_check.csv) · [row checks](./v15.40/row_checks.csv) · [row order](./v15.40/row_order.csv) · [collector checks](./v15.40/collector_checks.csv)

[position checks](./v15.40/position_checks.csv) · [hidden prices](./v15.40/hidden_prices.csv) · [filing controls](./v15.40/filing_controls.csv) · [archived roles](./v15.40/archived_roles.csv)

[archived slots](./v15.40/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.40/source_files.csv) · [source parts](./v15.40/source_parts.csv) · [archive coverage](./v15.40/archive_coverage.csv) · [source checks](./v15.40/source_checks.csv)

[document checks](./v15.40/document_checks.csv) · [attachment checks](./v15.40/attachment_checks.csv) · [search refresh](./v15.40/search_refresh.csv) · [case refresh](./v15.40/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.40/service_contracts.csv) · [service returns](./v15.40/service_returns.csv) · [service sample](./v15.40/service_sample.csv) · [annual lines](./v15.40/annual_lines.csv)

[annual parts](./v15.40/annual_parts.csv) · [agency scan](./v15.40/agency_scan.csv) · [agency parts](./v15.40/agency_parts.csv) · [fiscal review](./v15.40/fiscal_review.csv)

[construction files](./v15.40/construction_files.csv) · [cost bids](./v15.40/cost_bids.csv) · [contract fields](./v15.40/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.40/buyer_review.csv) · [buyer pairs](./v15.40/buyer_pairs.csv) · [buyer sources](./v15.40/buyer_sources.csv) · [selection log](./v15.40/selection_log.csv)

[selection controls](./v15.40/selection_controls.csv) · [pair candidates](./v15.40/pair_candidates.csv) · [key checks](./v15.40/key_checks.csv) · [year window](./v15.40/year_window.csv)

[window controls](./v15.40/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.40/date_fields.csv) · [date pairs](./v15.40/date_pairs.csv) · [date rules](./v15.40/date_rules.csv) · [form timing](./v15.40/form_timing.csv)

[legal forms](./v15.40/legal_forms.csv) · [display groups](./v15.40/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.40/monthly_reading.csv) · [schedule index](./v15.40/schedule_index.csv) · [progress](./v15.40/progress.csv) · [drafts](./v15.40/drafts.csv)

[stage check](./v15.40/stage_check.csv) · [stage inputs](./v15.40/stage_inputs.csv) · [stage blocks](./v15.40/stage_blocks.csv) · [stage order](./v15.40/stage_order.csv)

[direction checks](./v15.40/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.40/survey_lines.csv) · [price models](./v15.40/price_models.csv) · [estimate lines](./v15.40/estimate_lines.csv) · [quantity tests](./v15.40/quantity_tests.csv)

[whole fits](./v15.40/whole_fits.csv) · [nearby](./v15.40/nearby.csv) · [k rules](./v15.40/k_rules.csv) · [k months](./v15.40/k_months.csv)

[k ranges](./v15.40/k_ranges.csv) · [candidate prices](./v15.40/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.40/office_periods.csv) · [office refresh](./v15.40/office_refresh.csv) · [office trace](./v15.40/office_trace.csv) · [office choices](./v15.40/office_choices.csv)

[office stocks](./v15.40/office_stocks.csv) · [account checks](./v15.40/account_checks.csv) · [offset limits](./v15.40/offset_limits.csv) · [opening pairs](./v15.40/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.40/stock_paths.csv) · [credit share](./v15.40/credit_share.csv) · [boundary tests](./v15.40/boundary_tests.csv) · [boundary paths](./v15.40/boundary_paths.csv)

[timing checks](./v15.40/timing_checks.csv) · [amount stocks](./v15.40/amount_stocks.csv) · [amount timing](./v15.40/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.40/amount_replay.csv) · [amount bounds](./v15.40/amount_bounds.csv) · [amount relaxation](./v15.40/amount_relaxation.csv) · [amount omissions](./v15.40/amount_omissions.csv)

[amount subsets](./v15.40/amount_subsets.csv) · [amount choices](./v15.40/amount_choices.csv) · [amount witnesses](./v15.40/amount_witnesses.csv)
