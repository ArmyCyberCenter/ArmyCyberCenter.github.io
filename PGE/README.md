# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.35/) · [Budget plans](https://probing.you/PGE/v15.35/#review35) · [Contract comparison](https://probing.you/PGE/v15.35/#accounts35) · [Award notices](https://probing.you/PGE/v15.35/#records35)

## What changed in v15.35 · 29 December 2026

Amounts are in baht. **The planned amounts for Ban Phue add to 17,033,400.** That agrees with the project budget. The two contract amounts still differ by 574,613.72. The distinction matters when looking for the documents that could resolve the difference.

[![Ban Phue. Two annual allocations match a project budget. The agreement amounts still differ.](./coverage.svg)](https://probing.you/PGE/v15.35/#review35)

### Finding the right amount in a provincial budget

The Budget Bureau publishes its [provincial plan items](./v15.35/plan_sources35.csv) by fiscal year. In the [Budget Bureau directory](https://www.bb.go.th/budgeting-map1.php?mid=620), open งบประมาณลงพื้นที่จังหวัด (Area), select the fiscal year, then the province and the item report (รายการ). Each of the four entries is on PDF page 3. Use Nakhon Ratchasima for Phimai and Udon Thani for Ban Phue. The source table records the PDF length and digest. The same amount appears at several levels in these reports. Count the branch construction item once. The budget reports identify branch and scope but give no project number for this linkage.

| Branch | First plan | Next plan | Project budget | Printed contract |
| --- | ---: | ---: | ---: | ---: |
| Ban Phue | 3,406,700 · FY 2563 | 13,626,700 · FY 2564 | 17,033,400 | 13,590,885.93 |
| Phimai | 1,737,600 · FY 2561 | 6,951,900 · FY 2562 | 8,689,500 | 6,332,481 |

**Ban Phue.** The two-year sum matches DGA’s project money. The [Excise annual report, p. 163](https://webdev.excise.go.th/annual-reports/2023/files/extfile/DownloadURL.pdf#page=163) names a 35,814.07 reduction. Subtracting it from the later allocation reproduces the print. The [comparison table](./v15.35/plan_bridge35.csv) explains the arithmetic in both directions.

* The DGA agreement amount of 14,165,499.65 is 538,799.65 above the later plan.
* The print is 35,814.07 below that plan. Together the distances equal 574,613.72.
* Only the smaller amount is documented as a reduction in that report. The 538,799.65 is a calculated distance. No project ledger establishes another amendment of that value. A signed original, changes and year-specific commitments would distinguish competing explanations.

**Bua Yai.** Both Khorat items in the table name Phimai. They cannot be assigned to Bua Yai. Phimai also tests the shortcut of using only the later allocation. It exceeds the printed agreement by 619,419 even where DGA and the print agree. The [May construction credit](./v15.35/korat_transfer34.csv) less Phimai equals 9,795,403.17 only under the two-project assumption. The Bua Yai service figure is 9,881,330. A voucher with project and asset references would test that assumption. The 85,926.83 difference remains open.

### What the earlier name on each notice means

The [four dates for each filing](./v15.35/filing_events35.csv) distinguish a submission, registration in the later form, award notice and signing. The dates on the notices take precedence over PDF metadata. Neither notice identifies an unlinked receipt.

* **Sa Kaeo.** The [notice dated September 10, 2019](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyx/~edisp/uatucm361057.pdf) and the September 20 signature predate registration on November 14. A later printed name could reflect a subsequent update. Eight submissions and seven displayed offers leave a 71,400 difference between minima.
* **Toner.** The [notice dated May 31, 2023](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndk3/~edisp/uatucm497367.pdf) uses the earlier name. Registration on May 12 followed filing by two days and preceded the notice by 19. Winner status on May 12 is unverified. Two submissions and one displayed offer leave a 2,450 difference between minima.

The [2022 guide, p. 10](https://www.gfmis.go.th/wp-content/uploads/2022/09/2_20220909.pdf#page=10) and [2023 guide, p. 12](https://www.gfmis.go.th/wp-content/uploads/2023/09/3_แนวทางการจัดซื้อจัดจ้างในระบบ-e-GP-สิ้นปีงบประมาณ.pdf#page=12) identify a possible source of change records. The latter distinguishes changes before and after signing. It postdates both signatures. The earlier guide also postdates Sa Kaeo. In a [separate example, pp. 1 and 6](https://archive.saraburipao.go.th/2023/12/105152.pdf#page=6), a form dated November 28, 2023 precedes an amendment dated December 14. The form date alone cannot establish system processing time.

No verified Form 002, correction history or link from the missing receipt to an offer and disposition has been found for either filing. The [tests](./v15.35/filing_tests35.csv) distinguish a possible administrative process from evidence that it occurred.

All [31 earlier inputs](./v15.35/case_watch35.csv) matched their stored digests. [All four historical questions](./v15.35/followup.csv) remain open. The amounts compare different stages and should not be added together as a loss estimate. The records do not establish coordination or wrongdoing.

## What changed in v15.34 · 29 December 2026

The [previous edition](https://probing.you/PGE/v15.34/) reconciled five Khorat debits with one construction credit, tested depreciation timing in two offices and compared registration dates in three annual files.

## Scope and reproduction

In the [wider historical Excise sample](./v15.35/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 248 tables from v15.34 are unchanged. Fields ending in `_satang` use integer satang. Keep all 257 CSVs, the [verification script](./v15.35/check_snapshot.py) and the [hash list](./v15.35/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.35/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.35/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Provincial plans and agreement amounts

[plan sources35](./v15.35/plan_sources35.csv) · [plan lines35](./v15.35/plan_lines35.csv) · [plan totals35](./v15.35/plan_totals35.csv) · [plan bridge35](./v15.35/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.35/filing_guides35.csv) · [filing events35](./v15.35/filing_events35.csv) · [filing tests35](./v15.35/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.35/price_fields35.csv) · [case watch35](./v15.35/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.35/korat_sources34.csv) · [korat assets34](./v15.35/korat_assets34.csv) · [korat months34](./v15.35/korat_months34.csv) · [korat transfer34](./v15.35/korat_transfer34.csv)

[korat splits34](./v15.35/korat_splits34.csv) · [korat timing34](./v15.35/korat_timing34.csv) · [korat delays34](./v15.35/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.35/amount_depreciation34.csv) · [amount sources34](./v15.35/amount_sources34.csv) · [amount timing34](./v15.35/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.35/filing_cases34.csv) · [filing examples34](./v15.35/filing_examples34.csv) · [filing counts34](./v15.35/filing_counts34.csv) · [filing sources34](./v15.35/filing_sources34.csv)

[case watch34](./v15.35/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.35/korat_services33.csv) · [service sets33](./v15.35/service_sets33.csv) · [joint sets33](./v15.35/joint_sets33.csv) · [korat groups33](./v15.35/korat_groups33.csv)

[korat contracts33](./v15.35/korat_contracts33.csv) · [korat sources33](./v15.35/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.35/amount_contracts33.csv) · [amount assets33](./v15.35/amount_assets33.csv) · [amount sources33](./v15.35/amount_sources33.csv) · [amount tests33](./v15.35/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.35/filing_sources33.csv) · [filing forms33](./v15.35/filing_forms33.csv) · [filing lookup33](./v15.35/filing_lookup33.csv) · [filing controls33](./v15.35/filing_controls33.csv)

[case sources33](./v15.35/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.35/amount_sources32.csv) · [amount contracts32](./v15.35/amount_contracts32.csv) · [amount ledger32](./v15.35/amount_ledger32.csv) · [amount tests32](./v15.35/amount_tests32.csv)

[equipment sets32](./v15.35/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.35/filing_panels32.csv) · [filing repeats32](./v15.35/filing_repeats32.csv) · [filing groups32](./v15.35/filing_groups32.csv) · [filing sources32](./v15.35/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.35/order_links32.csv) · [method counts32](./v15.35/method_counts32.csv) · [buyer sources32](./v15.35/buyer_sources32.csv) · [offer rows32](./v15.35/offer_rows32.csv)

[portal lines32](./v15.35/portal_lines32.csv) · [portal files32](./v15.35/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.35/calendar31.csv) · [sheets31](./v15.35/sheets31.csv) · [repeats31](./v15.35/repeats31.csv) · [april31](./v15.35/april31.csv)

[monthly sources31](./v15.35/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.35/filing_types31.csv) · [filing links31](./v15.35/filing_links31.csv) · [filing sources31](./v15.35/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.35/amount_sources31.csv) · [amount tests31](./v15.35/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.35/offer_checks30.csv) · [offer rows30](./v15.35/offer_rows30.csv) · [award notes30](./v15.35/award_notes30.csv) · [buyer files30](./v15.35/buyer_files30.csv)

[matched orders30](./v15.35/matched_orders30.csv) · [comparison tests30](./v15.35/comparison_tests30.csv) · [contract lines30](./v15.35/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.35/filing_tests30.csv) · [filing evidence30](./v15.35/filing_evidence30.csv) · [filing sources30](./v15.35/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.35/source_lines30.csv) · [posting tests30](./v15.35/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.35/security_sources29.csv) · [security bridge29](./v15.35/security_bridge29.csv) · [guarantee cohorts29](./v15.35/guarantee_cohorts29.csv) · [fine controls29](./v15.35/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.35/filing_tests29.csv) · [filing examples29](./v15.35/filing_examples29.csv) · [filing cells29](./v15.35/filing_cells29.csv) · [document views29](./v15.35/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.35/order_chain29.csv) · [reference totals29](./v15.35/reference_totals29.csv) · [prior orders29](./v15.35/prior_orders29.csv) · [ebid terms29](./v15.35/ebid_terms29.csv)

[tender objects29](./v15.35/tender_objects29.csv) · [buyer files29](./v15.35/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.35/buyer_files28.csv) · [buyer scope28](./v15.35/buyer_scope28.csv) · [service terms28](./v15.35/service_terms28.csv) · [price steps28](./v15.35/price_steps28.csv)

[reference tests28](./v15.35/reference_tests28.csv) · [order review28](./v15.35/order_review28.csv) · [offer rows28](./v15.35/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.35/filing_fields28.csv) · [filing shapes28](./v15.35/filing_shapes28.csv) · [filing tests28](./v15.35/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.35/carryover28.csv) · [fine limits28](./v15.35/fine_limits28.csv) · [later entries28](./v15.35/later_entries28.csv) · [release limits28](./v15.35/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.35/filing_files27.csv) · [filing groups27](./v15.35/filing_groups27.csv) · [filing pairs27](./v15.35/filing_pairs27.csv) · [filing matches27](./v15.35/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.35/price_intervals.csv) · [deduction tests](./v15.35/deduction_tests.csv) · [deduction windows](./v15.35/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.35/basis_sources.csv) · [service basis](./v15.35/service_basis.csv) · [selection months](./v15.35/selection_months.csv) · [selection rows](./v15.35/selection_rows.csv)

[selection checks](./v15.35/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.35/filing_controls26.csv) · [filing views](./v15.35/filing_views.csv) · [filing alignment](./v15.35/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.35/posting_limits.csv) · [posting offsets](./v15.35/posting_offsets.csv) · [posting windows](./v15.35/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.35/monthly_crosswalk.csv) · [monthly pool](./v15.35/monthly_pool.csv) · [order sources](./v15.35/order_sources.csv) · [project checks](./v15.35/project_checks.csv)

[candidate checks](./v15.35/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.35/filing_replay.csv) · [filing bounds](./v15.35/filing_bounds.csv) · [filing sources](./v15.35/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.35/clearing_inputs.csv) · [clearing flows](./v15.35/clearing_flows.csv) · [paired balances](./v15.35/paired_balances.csv) · [paired paths](./v15.35/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.35/award_rows.csv) · [document times](./v15.35/document_times.csv) · [link review](./v15.35/link_review.csv) · [archive checks](./v15.35/archive_checks.csv)

[date audit](./v15.35/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.35/opening_floor.csv) · [mask tests](./v15.35/mask_tests.csv) · [mask cases](./v15.35/mask_cases.csv) · [filing guides](./v15.35/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.35/line_tests.csv) · [line matches](./v15.35/line_matches.csv) · [opening tests](./v15.35/opening_tests.csv) · [opening matches](./v15.35/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.35/date_checks.csv) · [outage index](./v15.35/outage_index.csv) · [source clocks](./v15.35/source_clocks.csv) · [package clocks](./v15.35/package_clocks.csv)

[transition sources](./v15.35/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.35/instruments.csv) · [excise notices](./v15.35/excise_notices.csv) · [calendar windows](./v15.35/calendar_windows.csv) · [event routes](./v15.35/event_routes.csv)

[comparison sets](./v15.35/comparison_sets.csv) · [goods manual](./v15.35/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.35/benchmark.csv) · [verified](./v15.35/verified.csv) · [recovery](./v15.35/recovery.csv) · [bids](./v15.35/bids.csv)

[gaps](./v15.35/gaps.csv) · [conflicts](./v15.35/conflicts.csv) · [context](./v15.35/context.csv) · [registers](./v15.35/registers.csv)

[annual](./v15.35/annual.csv) · [agreements](./v15.35/agreements.csv) · [followup](./v15.35/followup.csv) · [field audit](./v15.35/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.35/overlap_inputs.csv) · [overlap checks](./v15.35/overlap_checks.csv) · [overlap stress](./v15.35/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.35/report_check.csv) · [row checks](./v15.35/row_checks.csv) · [row order](./v15.35/row_order.csv) · [collector checks](./v15.35/collector_checks.csv)

[position checks](./v15.35/position_checks.csv) · [hidden prices](./v15.35/hidden_prices.csv) · [filing controls](./v15.35/filing_controls.csv) · [archived roles](./v15.35/archived_roles.csv)

[archived slots](./v15.35/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.35/source_files.csv) · [source parts](./v15.35/source_parts.csv) · [archive coverage](./v15.35/archive_coverage.csv) · [source checks](./v15.35/source_checks.csv)

[document checks](./v15.35/document_checks.csv) · [attachment checks](./v15.35/attachment_checks.csv) · [search refresh](./v15.35/search_refresh.csv) · [case refresh](./v15.35/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.35/service_contracts.csv) · [service returns](./v15.35/service_returns.csv) · [service sample](./v15.35/service_sample.csv) · [annual lines](./v15.35/annual_lines.csv)

[annual parts](./v15.35/annual_parts.csv) · [agency scan](./v15.35/agency_scan.csv) · [agency parts](./v15.35/agency_parts.csv) · [fiscal review](./v15.35/fiscal_review.csv)

[construction files](./v15.35/construction_files.csv) · [cost bids](./v15.35/cost_bids.csv) · [contract fields](./v15.35/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.35/buyer_review.csv) · [buyer pairs](./v15.35/buyer_pairs.csv) · [buyer sources](./v15.35/buyer_sources.csv) · [selection log](./v15.35/selection_log.csv)

[selection controls](./v15.35/selection_controls.csv) · [pair candidates](./v15.35/pair_candidates.csv) · [key checks](./v15.35/key_checks.csv) · [year window](./v15.35/year_window.csv)

[window controls](./v15.35/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.35/date_fields.csv) · [date pairs](./v15.35/date_pairs.csv) · [date rules](./v15.35/date_rules.csv) · [form timing](./v15.35/form_timing.csv)

[legal forms](./v15.35/legal_forms.csv) · [display groups](./v15.35/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.35/monthly_reading.csv) · [schedule index](./v15.35/schedule_index.csv) · [progress](./v15.35/progress.csv) · [drafts](./v15.35/drafts.csv)

[stage check](./v15.35/stage_check.csv) · [stage inputs](./v15.35/stage_inputs.csv) · [stage blocks](./v15.35/stage_blocks.csv) · [stage order](./v15.35/stage_order.csv)

[direction checks](./v15.35/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.35/survey_lines.csv) · [price models](./v15.35/price_models.csv) · [estimate lines](./v15.35/estimate_lines.csv) · [quantity tests](./v15.35/quantity_tests.csv)

[whole fits](./v15.35/whole_fits.csv) · [nearby](./v15.35/nearby.csv) · [k rules](./v15.35/k_rules.csv) · [k months](./v15.35/k_months.csv)

[k ranges](./v15.35/k_ranges.csv) · [candidate prices](./v15.35/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.35/office_periods.csv) · [office refresh](./v15.35/office_refresh.csv) · [office trace](./v15.35/office_trace.csv) · [office choices](./v15.35/office_choices.csv)

[office stocks](./v15.35/office_stocks.csv) · [account checks](./v15.35/account_checks.csv) · [offset limits](./v15.35/offset_limits.csv) · [opening pairs](./v15.35/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.35/stock_paths.csv) · [credit share](./v15.35/credit_share.csv) · [boundary tests](./v15.35/boundary_tests.csv) · [boundary paths](./v15.35/boundary_paths.csv)

[timing checks](./v15.35/timing_checks.csv) · [amount stocks](./v15.35/amount_stocks.csv) · [amount timing](./v15.35/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.35/amount_replay.csv) · [amount bounds](./v15.35/amount_bounds.csv) · [amount relaxation](./v15.35/amount_relaxation.csv) · [amount omissions](./v15.35/amount_omissions.csv)

[amount subsets](./v15.35/amount_subsets.csv) · [amount choices](./v15.35/amount_choices.csv) · [amount witnesses](./v15.35/amount_witnesses.csv)
