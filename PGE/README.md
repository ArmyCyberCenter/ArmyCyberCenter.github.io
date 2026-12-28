# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.31/) · [Compare the two files](https://probing.you/PGE/v15.31/#review31) · [Read April’s form](https://probing.you/PGE/v15.31/#records31) · [Change the accounting assumptions](https://probing.you/PGE/v15.31/#accounts31)

## What changed in v15.31 · 28 December 2026

**The May 2025 and March 2026 links both lead to March 2026 records.** In the [Excise monthly index](https://excise.go.th/excise2017/NEWS/BID_NEWS/SKR1/index.htm), the [May workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653828.xlsx) and the [March workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653767.xlsx) have different addresses and file hashes. Yet every sheet in both files says March 2026. Among 317 populated cells at the same positions, 316 values match exactly. On the contract sheet, the March link’s H20 adds one space after the supplier name.

[![Of 317 populated cells, only H20 differs by a trailing space. Counting the workbook once removes 13 repeated electronic bidding rows.](./coverage.svg)](https://probing.you/PGE/v15.31/#review31)

This matters for orders **80** and **88**. Contract sheet rows 12 and 17 repeat in full. A second download cannot corroborate either row. Order 80 still lacks a verified project match. For order 88, neither copy explains the difference of 10,869,000 between the workbook and the [award notice](https://excise.go.th/cs/groups/public/documents/document/dwnt/njm3/~edisp/uatucm637103.pdf). Amounts below are in baht.

### Which month does a link represent?

The [calendar](./v15.31/calendar31.csv) covers January 2025 through September 2026. It contains 21 index slots and 20 workbooks with [58 sheets](./v15.31/sheets31.csv). The only link without a workbook is April 2026. Counting rows whose method column E reads e-bidding after trimming and case folding yields 60. Counting the repeated workbook once leaves **47 rows**. That is a count of published rows. The number of missing May contracts is unknown.

An independent check found one more instance of the text outside the method field. On the [June 2025 contract sheet](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653110.xlsx), E6 reads `e-biddinf` and the bidder field F6 reads `e-bidding`. The [June PDF, page 3](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653109.pdf#page=3) repeats both tokens. We leave this exception out. Including it provisionally would change the two counts to 61 and 48.

* We compared populated cell addresses and values sheet by sheet, first exactly and then after removing trailing ordinary spaces. We retained the original texts. The [comparison](./v15.31/repeats31.csv) concerns values, independent of workbook styling, metadata and formula history.
* Four sheet headings disagree with the index month. Besides the three under May, the [July 2025 workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653844.xlsx) has a purchases sheet headed May 2025. Its five purchase orders are dated May 6, 16, 19, 19 and 26. The other two sheets say July. Check the [May PDF](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653827.pdf) and [July PDF](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653843.pdf) as well. The publication history and cause are unknown.
* The 32 electronic bidding rows in the earlier fiscal 2026 workbook comparison are unchanged. That comparison starts in October 2025 and counts the March file once. A calendar error outside the window can still distort a longer comparison.

### What does the April PDF add?

[Page 3 of the April report](https://excise.go.th/cs/groups/public/documents/document/dwnt/njux/~edisp/uatucm651896.pdf#page=3) lists six contract rows. Five say electronic bidding. The combined supplier and agreed-price column contains names only. The two other amount columns are labelled budget and reference price. We leave agreement values from this form missing and keep the non-electronic row outside this comparison.

| Row | Order in FY 2569 | Check against the DGA contract with that reference |
| --- | --- | --- |
| 1 | Unverified | The [award](https://excise.go.th/excise2017/NEWS/BID_NEWS/AUCTION_NEWS/UATUCM633972) supports the subject and supplier. We leave the contract link open. |
| 2 | 87 | GC-MSD analyser and supplier agree. The PDF says April 1 and DGA says March 31. |
| 4 | 96 | Website access service, supplier and date agree. |
| 5 | 98 | April 23 agrees. The PDF describes a marker purchase. DGA describes publicity materials and names another supplier. |
| 6 | 99 | Laptops, supplier and date agree. |

For row 5, [May’s contract sheet, row 8](https://excise.go.th/cs/groups/public/documents/document/dwnt/njcz/~edisp/uatucm673963.xlsx) lists a marker purchase with the same supplier label under 100, signed on May 11. This is a lead only. We have no signed correction connecting the two entries. The [comparison file](./v15.31/april31.csv) preserves the conflicting candidate under 98. The [source list](./v15.31/monthly_sources31.csv) distinguishes retrievals. DGA returned HTTP 503 on recheck, so we used hash-verified copies from the preceding release.

### Can three files identify a missing filer?

An ACT qualification export can include an extra row marked as a filing. We looked for the contract seller key in the submission, qualification and auction exports, then required that its match in the qualification file be on a row recording qualification.

| Detailed lists | Projects | Key present in all three files | Still matched after the row check |
| --- | ---: | ---: | ---: |
| One name blank on both lists | 45 | 2 | 0 |
| Fully named | 5,545 | 316 | 316 |

The received [ACT files](./v15.31/filing_sources31.csv) share source records. In each of the two apparent matches, a filing row carried the seller key inside the qualification file. The two projects also share the same ordered lists of 21 recipients, four filings and four qualifications. Each has two auction keys quoting the contract amount. Neither price equality nor a repeated key on the wrong record type resolves the identity. The [group counts](./v15.31/filing_types31.csv) use 5,545 fully named projects for the key test and 5,542 with comparable prices. [Selected projects and source positions](./v15.31/filing_links31.csv)

* **Sa Kaeo.** The [submission exports](https://opendata.actai.co/dataset/ds_001_007) repeat the same eight records in files 42 and 437. In [qualification file 43](https://opendata.actai.co/dataset/ds_001_005), the eight keys link back to filing positions 1, 5, 8, 7, 4, 3, 2 and 6. Positions 1, 3 and 8 share the same collection and filing dates. The dates cannot distinguish them.
* **Toner.** The checked 2023 submission and qualification exports cover only four projects. None is this project. The two historical cases still need common references linking a successful filing receipt, quotation and committee record. The [opening minima](./v15.31/opening_floor.csv) remain 71,400 and 2,450 below the lowest printed offers.

### How much can office totals establish?

The [2012 accounting examples](https://audit.dmh.go.th/books/admin/gf27.2.pdf#page=6) on pages 6 and 25 of the second part and the [2016 remittance entries](https://finance.ops.moc.go.th/file/get/19.20210902c9a220f24ca77ebdf8130997a6de2823084705.pdf#page=31) on pages 31–32 motivate conditional tests. They do not show the actual posting route of a project. We checked [six office reports and three guides](./v15.31/amount_sources31.csv) and ran [17 scenarios](./v15.31/amount_tests31.csv).

**Udon, September 2022.** The office shows 2,925,000 of fine credits. Allowing investment funding of 2,892,148.59 and remittance clearing of 27,341 leaves **5,510.41** outside the two routes. The clearing account carries the same flow on both sides, counted once. Allowing all 5,180 of one closing bank balance to represent receipts awaiting remittance leaves **330.41**. Pooling four budget transfer lines, including personnel, brings the residual to zero. That broad test establishes sensitivity to the funding assumption. It cannot establish where the fine came from.

**Khorat, November 2019.** If all 323,248.20 of fines reduced purchase order claims, the 3,073,673.17 goods and invoice receipt debit would imply net claims of 2,750,424.97. Against external payable credits of 2,882,843.59 this leaves **132,418.62** under either candidate final group. Even granting that the whole debit passed through these claims, this test cannot choose between the two contract totals. Allowing a different posting month changes the bounds.

The [four historical questions](./v15.31/followup.csv) remain open. The differences of 574,613.72 for Ban Phue and 85,926.83 for Bua Yai still need executed adjustments and project-linked settlement, deduction or reversal records. They do not establish loss, collusion or fault.

## What changed in v15.30 · 28 December 2026

The [prior edition](https://probing.you/PGE/v15.30/) recovered the offer behind a malformed workbook entry, separated bid and agreement values and compared unnamed price rows with detailed filings.


## Scope and reproduction

In the [wider historical Excise sample](./v15.31/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain ten new tables. The 193 tables from v15.30 are unchanged. Fields ending in `_satang` use integer satang. Keep all 203 CSVs, the [verification script](./v15.31/check_snapshot.py) and the [hash list](./v15.31/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.31/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.31/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

## Table index

### Workbook months and the April form

[calendar31](./v15.31/calendar31.csv) · [sheets31](./v15.31/sheets31.csv) · [repeats31](./v15.31/repeats31.csv) · [april31](./v15.31/april31.csv)

[monthly sources31](./v15.31/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.31/filing_types31.csv) · [filing links31](./v15.31/filing_links31.csv) · [filing sources31](./v15.31/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.31/amount_sources31.csv) · [amount tests31](./v15.31/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.31/offer_checks30.csv) · [offer rows30](./v15.31/offer_rows30.csv) · [award notes30](./v15.31/award_notes30.csv) · [buyer files30](./v15.31/buyer_files30.csv)

[matched orders30](./v15.31/matched_orders30.csv) · [comparison tests30](./v15.31/comparison_tests30.csv) · [contract lines30](./v15.31/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.31/filing_tests30.csv) · [filing evidence30](./v15.31/filing_evidence30.csv) · [filing sources30](./v15.31/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.31/source_lines30.csv) · [posting tests30](./v15.31/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.31/security_sources29.csv) · [security bridge29](./v15.31/security_bridge29.csv) · [guarantee cohorts29](./v15.31/guarantee_cohorts29.csv) · [fine controls29](./v15.31/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.31/filing_tests29.csv) · [filing examples29](./v15.31/filing_examples29.csv) · [filing cells29](./v15.31/filing_cells29.csv) · [document views29](./v15.31/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.31/order_chain29.csv) · [reference totals29](./v15.31/reference_totals29.csv) · [prior orders29](./v15.31/prior_orders29.csv) · [ebid terms29](./v15.31/ebid_terms29.csv)

[tender objects29](./v15.31/tender_objects29.csv) · [buyer files29](./v15.31/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.31/buyer_files28.csv) · [buyer scope28](./v15.31/buyer_scope28.csv) · [service terms28](./v15.31/service_terms28.csv) · [price steps28](./v15.31/price_steps28.csv)

[reference tests28](./v15.31/reference_tests28.csv) · [order review28](./v15.31/order_review28.csv) · [offer rows28](./v15.31/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.31/filing_fields28.csv) · [filing shapes28](./v15.31/filing_shapes28.csv) · [filing tests28](./v15.31/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.31/carryover28.csv) · [fine limits28](./v15.31/fine_limits28.csv) · [later entries28](./v15.31/later_entries28.csv) · [release limits28](./v15.31/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.31/filing_files27.csv) · [filing groups27](./v15.31/filing_groups27.csv) · [filing pairs27](./v15.31/filing_pairs27.csv) · [filing matches27](./v15.31/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.31/price_intervals.csv) · [deduction tests](./v15.31/deduction_tests.csv) · [deduction windows](./v15.31/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.31/basis_sources.csv) · [service basis](./v15.31/service_basis.csv) · [selection months](./v15.31/selection_months.csv) · [selection rows](./v15.31/selection_rows.csv)

[selection checks](./v15.31/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.31/filing_controls26.csv) · [filing views](./v15.31/filing_views.csv) · [filing alignment](./v15.31/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.31/posting_limits.csv) · [posting offsets](./v15.31/posting_offsets.csv) · [posting windows](./v15.31/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.31/monthly_crosswalk.csv) · [monthly pool](./v15.31/monthly_pool.csv) · [order sources](./v15.31/order_sources.csv) · [project checks](./v15.31/project_checks.csv)

[candidate checks](./v15.31/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.31/filing_replay.csv) · [filing bounds](./v15.31/filing_bounds.csv) · [filing sources](./v15.31/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.31/clearing_inputs.csv) · [clearing flows](./v15.31/clearing_flows.csv) · [paired balances](./v15.31/paired_balances.csv) · [paired paths](./v15.31/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.31/award_rows.csv) · [document times](./v15.31/document_times.csv) · [link review](./v15.31/link_review.csv) · [archive checks](./v15.31/archive_checks.csv)

[date audit](./v15.31/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.31/opening_floor.csv) · [mask tests](./v15.31/mask_tests.csv) · [mask cases](./v15.31/mask_cases.csv) · [filing guides](./v15.31/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.31/line_tests.csv) · [line matches](./v15.31/line_matches.csv) · [opening tests](./v15.31/opening_tests.csv) · [opening matches](./v15.31/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.31/date_checks.csv) · [outage index](./v15.31/outage_index.csv) · [source clocks](./v15.31/source_clocks.csv) · [package clocks](./v15.31/package_clocks.csv)

[transition sources](./v15.31/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.31/instruments.csv) · [excise notices](./v15.31/excise_notices.csv) · [calendar windows](./v15.31/calendar_windows.csv) · [event routes](./v15.31/event_routes.csv)

[comparison sets](./v15.31/comparison_sets.csv) · [goods manual](./v15.31/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.31/benchmark.csv) · [verified](./v15.31/verified.csv) · [recovery](./v15.31/recovery.csv) · [bids](./v15.31/bids.csv)

[gaps](./v15.31/gaps.csv) · [conflicts](./v15.31/conflicts.csv) · [context](./v15.31/context.csv) · [registers](./v15.31/registers.csv)

[annual](./v15.31/annual.csv) · [agreements](./v15.31/agreements.csv) · [followup](./v15.31/followup.csv) · [field audit](./v15.31/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.31/overlap_inputs.csv) · [overlap checks](./v15.31/overlap_checks.csv) · [overlap stress](./v15.31/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.31/report_check.csv) · [row checks](./v15.31/row_checks.csv) · [row order](./v15.31/row_order.csv) · [collector checks](./v15.31/collector_checks.csv)

[position checks](./v15.31/position_checks.csv) · [hidden prices](./v15.31/hidden_prices.csv) · [filing controls](./v15.31/filing_controls.csv) · [archived roles](./v15.31/archived_roles.csv)

[archived slots](./v15.31/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.31/source_files.csv) · [source parts](./v15.31/source_parts.csv) · [archive coverage](./v15.31/archive_coverage.csv) · [source checks](./v15.31/source_checks.csv)

[document checks](./v15.31/document_checks.csv) · [attachment checks](./v15.31/attachment_checks.csv) · [search refresh](./v15.31/search_refresh.csv) · [case refresh](./v15.31/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.31/service_contracts.csv) · [service returns](./v15.31/service_returns.csv) · [service sample](./v15.31/service_sample.csv) · [annual lines](./v15.31/annual_lines.csv)

[annual parts](./v15.31/annual_parts.csv) · [agency scan](./v15.31/agency_scan.csv) · [agency parts](./v15.31/agency_parts.csv) · [fiscal review](./v15.31/fiscal_review.csv)

[construction files](./v15.31/construction_files.csv) · [cost bids](./v15.31/cost_bids.csv) · [contract fields](./v15.31/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.31/buyer_review.csv) · [buyer pairs](./v15.31/buyer_pairs.csv) · [buyer sources](./v15.31/buyer_sources.csv) · [selection log](./v15.31/selection_log.csv)

[selection controls](./v15.31/selection_controls.csv) · [pair candidates](./v15.31/pair_candidates.csv) · [key checks](./v15.31/key_checks.csv) · [year window](./v15.31/year_window.csv)

[window controls](./v15.31/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.31/date_fields.csv) · [date pairs](./v15.31/date_pairs.csv) · [date rules](./v15.31/date_rules.csv) · [form timing](./v15.31/form_timing.csv)

[legal forms](./v15.31/legal_forms.csv) · [display groups](./v15.31/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.31/monthly_reading.csv) · [schedule index](./v15.31/schedule_index.csv) · [progress](./v15.31/progress.csv) · [drafts](./v15.31/drafts.csv)

[stage check](./v15.31/stage_check.csv) · [stage inputs](./v15.31/stage_inputs.csv) · [stage blocks](./v15.31/stage_blocks.csv) · [stage order](./v15.31/stage_order.csv)

[direction checks](./v15.31/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.31/survey_lines.csv) · [price models](./v15.31/price_models.csv) · [estimate lines](./v15.31/estimate_lines.csv) · [quantity tests](./v15.31/quantity_tests.csv)

[whole fits](./v15.31/whole_fits.csv) · [nearby](./v15.31/nearby.csv) · [k rules](./v15.31/k_rules.csv) · [k months](./v15.31/k_months.csv)

[k ranges](./v15.31/k_ranges.csv) · [candidate prices](./v15.31/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.31/office_periods.csv) · [office refresh](./v15.31/office_refresh.csv) · [office trace](./v15.31/office_trace.csv) · [office choices](./v15.31/office_choices.csv)

[office stocks](./v15.31/office_stocks.csv) · [account checks](./v15.31/account_checks.csv) · [offset limits](./v15.31/offset_limits.csv) · [opening pairs](./v15.31/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.31/stock_paths.csv) · [credit share](./v15.31/credit_share.csv) · [boundary tests](./v15.31/boundary_tests.csv) · [boundary paths](./v15.31/boundary_paths.csv)

[timing checks](./v15.31/timing_checks.csv) · [amount stocks](./v15.31/amount_stocks.csv) · [amount timing](./v15.31/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.31/amount_replay.csv) · [amount bounds](./v15.31/amount_bounds.csv) · [amount relaxation](./v15.31/amount_relaxation.csv) · [amount omissions](./v15.31/amount_omissions.csv)

[amount subsets](./v15.31/amount_subsets.csv) · [amount choices](./v15.31/amount_choices.csv) · [amount witnesses](./v15.31/amount_witnesses.csv)
