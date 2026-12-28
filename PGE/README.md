# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.29/) · [Test the office totals](https://probing.you/PGE/v15.29/#review29) · [Compare filing records](https://probing.you/PGE/v15.29/#records29) · [Trace seven awards](https://probing.you/PGE/v15.29/#accounts29)

## What changed in v15.29 · 28 December 2026

**A housing tender could explain both Udon guarantee entries.** One bid security plus one contract security would account for the August 2026 credit of 2,735,800. Returning the bid security would account for the September debit of 1,416,300. The office reports give no contract reference for either entry.

[![Udon housing scenario. The August credit of 2,735,800 would cover both securities. The September debit of 1,416,300 would return the bid security.](./coverage.svg)](https://probing.you/PGE/v15.29/#review29)

All monetary amounts below are in baht unless stated otherwise. The [four questions](./v15.29/followup.csv) remain open. The Ban Phue and Bua Yai contract amounts differ across sources by 574,613.72 and 85,926.83 respectively. The Sa Kaeo and toner records still lack a link from the successful filing receipt to the offer.

### Which entries could the housing tender explain?

The [invitation](https://www.excise.go.th/cs/groups/พื้นที่อุดรธานี/documents/tendernews/dwnt/nju4/~edisp/uatucm658507.pdf#page=1) for a 24-unit building set bids for 4 August 2026. The [award notice](https://www.excise.go.th/cs/groups/พื้นที่อุดรธานี/documents/tendernews/dwnt/njy0/~edisp/uatucm664406.pdf#page=1) dated 10 August gives 26,390,000. The Digital Government Development Agency (DGA) [reports signing on 28 August](./v15.29/service_contracts.csv).

* [Clause 5, p. 9](https://www.excise.go.th/cs/groups/พื้นที่อุดรธานี/documents/tendernews/dwnt/nju4/~edisp/uatucm658508.pdf#page=9) sets bid security at 1,416,300. That equals 5% of the [budget](./v15.29/overlap_inputs.csv) of 28,326,000. Using the invitation’s reference of 28,422,000 instead would give 1,421,100, or 4,800 too much.
* [Clause 7, p. 12](https://www.excise.go.th/cs/groups/พื้นที่อุดรธานี/documents/tendernews/dwnt/nju4/~edisp/uatucm658508.pdf#page=12) sets contract security at 5%. Applying that rate to the award gives 1,319,500.
* Under the [return conditions on p. 10](https://www.excise.go.th/cs/groups/พื้นที่อุดรธานี/documents/tendernews/dwnt/nju4/~edisp/uatucm658508.pdf#page=10), the buyer may retain security for up to three offers until contract signing or the end of the obligation. Both clauses allow noncash instruments. The actual instruments and transaction dates are unknown.

| Udon office · other guarantees | Opening balance | Credits | Debits | Closing balance |
| --- | ---: | ---: | ---: | ---: |
| [August 2026, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/njcw/~edisp/uatucm670656.pdf#page=5) | 77,300 | 2,735,800 | 0 | 2,813,100 |
| [September 2026, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/njc0/~edisp/uatucm674810.pdf#page=5) | 2,813,100 | 0 | 1,416,300 | 1,396,800 |

Suppose the only August credits were up to three whole bid securities, one per [listed offer](./v15.29/benchmark.csv), and at most one whole contract security. Allow September to return any of those bid securities. Only one combination fits [both months](./v15.29/security_bridge29.csv). It adds one of each and returns one bid security. The September close follows directly from the two entries, so it supplies no further evidence. Partial entries, adjustments or other contracts could change the result. [Source pages and hashes](./v15.29/security_sources29.csv)

**How much of the debit could come from older funds?** Assume a consistent reporting unit, nonnegative balances for each component and no transfers out and back. Even if the entire August opening went toward September’s debit, at least 1,339,000 would have to come from August credits.

Ban Phue’s [reported delivery](./v15.29/progress.csv) was in September 2022. Of the 88,250 carried into October, at most 54,800 could have remained continuously through September 2024. That puts a [lower bound of 1,361,500](./v15.29/guarantee_cohorts29.csv) on the portion of the September 2026 debit from credits since October 2022. The longer test allows complete turnover in October 2025 because the available reports cover different units. The shorter test avoids that gap. Neither test dates the underlying contracts.

### How distinctive is the Bua Yai fine calculation?

Five of 24 monthly reports from October 2019 through September 2021 show positive credits for other fines. Only [November 2019](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408424.pdf#page=5) shows 323,248.20. Applying the [draft daily rate](./v15.29/drafts.csv) of 0.1% to the printed price of 9,795,403.17 and rounding to the nearest satang gives 9,795.40 per day. At 33 days the total matches exactly. The number of chargeable days and the allocation of the credit remain unknown.

We applied the same hypothetical rate to [694 other amounts](./v15.29/fine_controls29.csv). The nearest 33-day result missed by 178.20. Varying the duration from one to 33 days gave 22,902 comparisons and no exact match for November. The closest came within 30 satang, but that agreement dates to 2023. Restricting the comparison to the 57 works projects with the relevant price reported in an agreement by the end of November 2019 leaves a minimum difference of 343.20.

An exact match can occur across offices. At the same rate, eight days on a service price of 498,000 reproduce the [October 2019 credit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=5) of 3,984, even though the service carries a different office label. Resolving either contract difference requires signed changes, acceptance records and project journals linking fines or guarantees to payments and reversals.

### Can filing order identify the seller?

For Sa Kaeo and toner the [opening minimum](./v15.29/opening_floor.csv) equals the contract amount and falls below every offer in the [printed report](./v15.29/report_check.csv). Sa Kaeo shows eight filings and seven printed offers. Toner shows two filings and one printed offer. Neither printed offer table contains the seller key.

We took 3,146 fully named comparisons from [twelve archive files](./v15.29/filing_files27.csv). We hid the first filing label and its match on the qualification list, then used the original labels to check where the seller appeared. This isolates the information in row order. A seller listed elsewhere would still be visible. We set that information aside. This test cannot estimate how often names disappear.

| Comparison | Projects | Seller in first filing | Seller elsewhere |
| --- | ---: | ---: | ---: |
| Toner pattern · two goods filings, reversed qualification order, nine recipients | 32 | 20 | 12 |
| Same group with equal award and contract totals | 24 | 14 | 10 |
| Sa Kaeo pattern · eight works filings, first filing first in qualifications | 22 | 3 | 19 |
| Same group with equal award and contract totals | 16 | 3 | 13 |

Only 25 of the 32 goods records and 19 of the 22 works records had readable amounts in both fields. This comparison uses award and contract totals from the same archive. It tells us nothing about the opening minimum or individual bids. None of the 22 works projects had 32 recipients or reproduced the full Sa Kaeo order. The [historical Sa Kaeo record](./v15.29/archived_roles.csv) places the seller first on both lists. Position alone cannot establish that result. Both cases need a shared reference linking the receipt, quotation and committee offer record. [Tests](./v15.29/filing_tests29.csv) · [54 examples](./v15.29/filing_examples29.csv) · [133 groups](./v15.29/filing_cells29.csv)

**Do four links provide four records?** For each of orders 45, 70, 73 and 77 the index has links for acceptance, delivery, payment and the contract summary. Within each order the four files have different bytes but identical displayed text and table cells. All show the same contract summary. These [sixteen files](./v15.29/document_views29.csv) provide no separate confirmation of delivery, acceptance or payment.

### How far below the reference were the seven awards?

The [monthly workbooks](https://excise.go.th/excise2017/NEWS/BID_NEWS/SKR1/index.htm) show the same seller label in [seven rows](./v15.29/buyer_scope28.csv) among 196 numbered entries. They cover eleven months of fiscal 2569. April has [PDF coverage only](./v15.29/selection_months.csv). The seven awards total **262,389,996** under every comparison.

| Basis | Total | Excess over awards | Exact matches |
| --- | ---: | ---: | ---: |
| Workbook reference | 262,619,996 | 230,000 | 5 |
| Pricing form reference | 262,973,096 | 583,100 | 3 |
| Budget | 275,860,000 | 13,470,004 | 3 |

The workbooks repeat the award as the reference for orders 86 and 114. Substituting the form adds 50,000 and 303,100 respectively to the gap. Budgets can cover different periods. None of the differences measures savings or loss. [Totals by method](./v15.29/reference_totals29.csv) · [Dates and amounts](./v15.29/order_chain29.csv) · [Sources and hashes](./v15.29/buyer_files29.csv)

| Order and pricing form | Method | Form reference | Award notice | Difference |
| --- | --- | ---: | ---: | ---: |
| [40](https://excise.go.th/excise2017/NEWS/BID_NEWS/SPECIAL/UATUCM610094) | Specific | 16,400,000 | [16,400,000](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM610768) | 0 |
| [41](https://excise.go.th/excise2017/NEWS/BID_NEWS/SPECIAL/UATUCM610081) | Specific | 28,100,000 | [28,100,000](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM610774) | 0 |
| [45](https://excise.go.th/excise2017/NEWS/BID_NEWS/SPECIAL/UATUCM611510) | Selection | 28,500,000 | [28,450,000](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM610780) | 50,000 |
| [61](https://excise.go.th/excise2017/NEWS/BID_NEWS/SPECIAL/UATUCM610086) | Specific | 18,500,000 | [18,500,000](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM610784) | 0 |
| [86](https://excise.go.th/cs/groups/public/documents/document/dwnt/njmz/~edisp/uatucm633939.pdf) | Selection | 8,889,996 | [8,839,996](https://excise.go.th/cs/groups/public/documents/document/dwnt/njm2/~edisp/uatucm636147.pdf) | 50,000 |
| [114](https://excise.go.th/cs/groups/public/documents/document/dwnt/njyx/~edisp/uatucm661284.pdf) | Electronic bidding | 85,803,100 | [85,500,000](https://excise.go.th/cs/groups/public/documents/document/dwnt/njyx/~edisp/uatucm661567.pdf) | 303,100 |
| [118](https://excise.go.th/cs/groups/public/documents/document/dwnt/njq5/~edisp/uatucm649885.pdf) | Electronic bidding | 76,780,000 | [76,600,000](https://excise.go.th/cs/groups/public/documents/document/dwnt/njy2/~edisp/uatucm666342.pdf) | 180,000 |

**Orders 40, 41 and 61.** Each form cites an [earlier contract](./v15.29/prior_orders29.csv). The [December 2024](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653056.xlsx) and [January 2025](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653052.xlsx) workbooks confirm all three references, dates, seller labels and amounts. Multiplying the displayed monthly prices of 1,366,666, 2,341,666 and 1,541,666 by twelve leaves a shortfall of 800 satang in each case. The documents give no reason.

**Orders 45 and 86.** The first form covers twelve months, the second six. The workbook gives 10 January 2026 for order 45 and DGA gives 20 January. Of six orders with DGA comparisons, this is the only contract date difference. Order 86 has no DGA comparison here. Its workbook shows the six-month reference in C16 and the award in D16 and I16.

**Order 114.** Hardware of 30,694,000, software of 1,171,000, development of 48,820,000 and other costs of 5,118,100 total 85,803,100 against a budget of 89,800,000. The [August workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njcz/~edisp/uatucm673961.xlsx) lists offers of 85,500,000 and 85,603,100 in G11.

**Order 118.** In the [September workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njc0/~edisp/uatucm674197.xlsx), G9 shows `76,6000,000` for the first offer and 76,730,000 for the second. We leave the first offer unresolved. I9, the award notice and DGA agree on the contract amount of 76,600,000.

**What did the tenders require?** In each tender the [draft and issued scope PDFs](./v15.29/tender_objects29.csv) are byte-for-byte identical. The bid documents specify at least 120 days of offer validity from submission. For 114 and 118, bids were due on 15 June and 6 August 2026. The [terms](./v15.29/ebid_terms29.csv) specify bid security of 4,490,000 and 3,839,000 respectively. At the award prices, 5% contract security would be 4,275,000 under §7 on p. 13 for 114 and 3,830,000 under §7.2 on p. 14 for 118. For 118 that clause applies if the buyer declines the §7.1 alternative or full delivery within five working days is impossible. These calculations establish no deposit. The seven-day signing periods start the day after receipt of notice. Publication dates alone cannot establish when those periods began.

## What changed in v15.28 · 28 December 2026

The [previous report](https://probing.you/PGE/v15.28/) compared service quotations with offers, checked the flat filing fields against detailed lists and tested how rounding and monthly totals affect the two contract comparisons.

## Scope and reproduction

In the [wider historical Excise sample](./v15.29/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain fourteen new tables. The 167 tables from v15.28 are unchanged. Fields ending in `_satang` use integer satang. Keep all 181 CSVs, the [verification script](./v15.29/check_snapshot.py) and the [hash list](./v15.29/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.29/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.29/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

## Table index

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.29/security_sources29.csv) · [security bridge29](./v15.29/security_bridge29.csv) · [guarantee cohorts29](./v15.29/guarantee_cohorts29.csv) · [fine controls29](./v15.29/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.29/filing_tests29.csv) · [filing examples29](./v15.29/filing_examples29.csv) · [filing cells29](./v15.29/filing_cells29.csv) · [document views29](./v15.29/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.29/order_chain29.csv) · [reference totals29](./v15.29/reference_totals29.csv) · [prior orders29](./v15.29/prior_orders29.csv) · [ebid terms29](./v15.29/ebid_terms29.csv)

[tender objects29](./v15.29/tender_objects29.csv) · [buyer files29](./v15.29/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.29/buyer_files28.csv) · [buyer scope28](./v15.29/buyer_scope28.csv) · [service terms28](./v15.29/service_terms28.csv) · [price steps28](./v15.29/price_steps28.csv)

[reference tests28](./v15.29/reference_tests28.csv) · [order review28](./v15.29/order_review28.csv) · [offer rows28](./v15.29/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.29/filing_fields28.csv) · [filing shapes28](./v15.29/filing_shapes28.csv) · [filing tests28](./v15.29/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.29/carryover28.csv) · [fine limits28](./v15.29/fine_limits28.csv) · [later entries28](./v15.29/later_entries28.csv) · [release limits28](./v15.29/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.29/filing_files27.csv) · [filing groups27](./v15.29/filing_groups27.csv) · [filing pairs27](./v15.29/filing_pairs27.csv) · [filing matches27](./v15.29/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.29/price_intervals.csv) · [deduction tests](./v15.29/deduction_tests.csv) · [deduction windows](./v15.29/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.29/basis_sources.csv) · [service basis](./v15.29/service_basis.csv) · [selection months](./v15.29/selection_months.csv) · [selection rows](./v15.29/selection_rows.csv)

[selection checks](./v15.29/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.29/filing_controls26.csv) · [filing views](./v15.29/filing_views.csv) · [filing alignment](./v15.29/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.29/posting_limits.csv) · [posting offsets](./v15.29/posting_offsets.csv) · [posting windows](./v15.29/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.29/monthly_crosswalk.csv) · [monthly pool](./v15.29/monthly_pool.csv) · [order sources](./v15.29/order_sources.csv) · [project checks](./v15.29/project_checks.csv)

[candidate checks](./v15.29/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.29/filing_replay.csv) · [filing bounds](./v15.29/filing_bounds.csv) · [filing sources](./v15.29/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.29/clearing_inputs.csv) · [clearing flows](./v15.29/clearing_flows.csv) · [paired balances](./v15.29/paired_balances.csv) · [paired paths](./v15.29/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.29/award_rows.csv) · [document times](./v15.29/document_times.csv) · [link review](./v15.29/link_review.csv) · [archive checks](./v15.29/archive_checks.csv)

[date audit](./v15.29/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.29/opening_floor.csv) · [mask tests](./v15.29/mask_tests.csv) · [mask cases](./v15.29/mask_cases.csv) · [filing guides](./v15.29/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.29/line_tests.csv) · [line matches](./v15.29/line_matches.csv) · [opening tests](./v15.29/opening_tests.csv) · [opening matches](./v15.29/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.29/date_checks.csv) · [outage index](./v15.29/outage_index.csv) · [source clocks](./v15.29/source_clocks.csv) · [package clocks](./v15.29/package_clocks.csv)

[transition sources](./v15.29/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.29/instruments.csv) · [excise notices](./v15.29/excise_notices.csv) · [calendar windows](./v15.29/calendar_windows.csv) · [event routes](./v15.29/event_routes.csv)

[comparison sets](./v15.29/comparison_sets.csv) · [goods manual](./v15.29/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.29/benchmark.csv) · [verified](./v15.29/verified.csv) · [recovery](./v15.29/recovery.csv) · [bids](./v15.29/bids.csv)

[gaps](./v15.29/gaps.csv) · [conflicts](./v15.29/conflicts.csv) · [context](./v15.29/context.csv) · [registers](./v15.29/registers.csv)

[annual](./v15.29/annual.csv) · [agreements](./v15.29/agreements.csv) · [followup](./v15.29/followup.csv) · [field audit](./v15.29/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.29/overlap_inputs.csv) · [overlap checks](./v15.29/overlap_checks.csv) · [overlap stress](./v15.29/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.29/report_check.csv) · [row checks](./v15.29/row_checks.csv) · [row order](./v15.29/row_order.csv) · [collector checks](./v15.29/collector_checks.csv)

[position checks](./v15.29/position_checks.csv) · [hidden prices](./v15.29/hidden_prices.csv) · [filing controls](./v15.29/filing_controls.csv) · [archived roles](./v15.29/archived_roles.csv)

[archived slots](./v15.29/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.29/source_files.csv) · [source parts](./v15.29/source_parts.csv) · [archive coverage](./v15.29/archive_coverage.csv) · [source checks](./v15.29/source_checks.csv)

[document checks](./v15.29/document_checks.csv) · [attachment checks](./v15.29/attachment_checks.csv) · [search refresh](./v15.29/search_refresh.csv) · [case refresh](./v15.29/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.29/service_contracts.csv) · [service returns](./v15.29/service_returns.csv) · [service sample](./v15.29/service_sample.csv) · [annual lines](./v15.29/annual_lines.csv)

[annual parts](./v15.29/annual_parts.csv) · [agency scan](./v15.29/agency_scan.csv) · [agency parts](./v15.29/agency_parts.csv) · [fiscal review](./v15.29/fiscal_review.csv)

[construction files](./v15.29/construction_files.csv) · [cost bids](./v15.29/cost_bids.csv) · [contract fields](./v15.29/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.29/buyer_review.csv) · [buyer pairs](./v15.29/buyer_pairs.csv) · [buyer sources](./v15.29/buyer_sources.csv) · [selection log](./v15.29/selection_log.csv)

[selection controls](./v15.29/selection_controls.csv) · [pair candidates](./v15.29/pair_candidates.csv) · [key checks](./v15.29/key_checks.csv) · [year window](./v15.29/year_window.csv)

[window controls](./v15.29/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.29/date_fields.csv) · [date pairs](./v15.29/date_pairs.csv) · [date rules](./v15.29/date_rules.csv) · [form timing](./v15.29/form_timing.csv)

[legal forms](./v15.29/legal_forms.csv) · [display groups](./v15.29/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.29/monthly_reading.csv) · [schedule index](./v15.29/schedule_index.csv) · [progress](./v15.29/progress.csv) · [drafts](./v15.29/drafts.csv)

[stage check](./v15.29/stage_check.csv) · [stage inputs](./v15.29/stage_inputs.csv) · [stage blocks](./v15.29/stage_blocks.csv) · [stage order](./v15.29/stage_order.csv)

[direction checks](./v15.29/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.29/survey_lines.csv) · [price models](./v15.29/price_models.csv) · [estimate lines](./v15.29/estimate_lines.csv) · [quantity tests](./v15.29/quantity_tests.csv)

[whole fits](./v15.29/whole_fits.csv) · [nearby](./v15.29/nearby.csv) · [k rules](./v15.29/k_rules.csv) · [k months](./v15.29/k_months.csv)

[k ranges](./v15.29/k_ranges.csv) · [candidate prices](./v15.29/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.29/office_periods.csv) · [office refresh](./v15.29/office_refresh.csv) · [office trace](./v15.29/office_trace.csv) · [office choices](./v15.29/office_choices.csv)

[office stocks](./v15.29/office_stocks.csv) · [account checks](./v15.29/account_checks.csv) · [offset limits](./v15.29/offset_limits.csv) · [opening pairs](./v15.29/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.29/stock_paths.csv) · [credit share](./v15.29/credit_share.csv) · [boundary tests](./v15.29/boundary_tests.csv) · [boundary paths](./v15.29/boundary_paths.csv)

[timing checks](./v15.29/timing_checks.csv) · [amount stocks](./v15.29/amount_stocks.csv) · [amount timing](./v15.29/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.29/amount_replay.csv) · [amount bounds](./v15.29/amount_bounds.csv) · [amount relaxation](./v15.29/amount_relaxation.csv) · [amount omissions](./v15.29/amount_omissions.csv)

[amount subsets](./v15.29/amount_subsets.csv) · [amount choices](./v15.29/amount_choices.csv) · [amount witnesses](./v15.29/amount_witnesses.csv)
