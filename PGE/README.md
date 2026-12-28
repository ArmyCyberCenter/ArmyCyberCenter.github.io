# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.27/) · [Compare tenders](https://probing.you/PGE/v15.27/#review27) · [Test deductions](https://probing.you/PGE/v15.27/#accounts27) · [Read service prices](https://probing.you/PGE/v15.27/#records27)

## What changed in v15.27 · 28 December 2026

**Two construction tenders repeat the blank positions seen in the toner purchase. None of the 1,012 comparable goods tenders does.** We also tested how office deductions constrain the two disputed contract amounts and compared the prices in two monthly service records with the buyer’s original pricing forms.

[Four cases](./v15.27/followup.csv) remain open. Each needs evidence that connects the records at the project level. Amounts below are in Thai baht. A discrepancy in public records does not establish collusion, intent or loss.

| Case | New check | Still needed |
| --- | --- | --- |
| Toner | Neither match has nine document recipients as the toner project does. | A common reference between the successful filing receipt, quotation and committee list. |
| Sa Kaeo repairs | None of the 178 comparisons with eight rows in both lists has a blank in both. | A receipt linked to the missing offer. The older register already names eight filers. |
| Bua Yai | The printed price reproduces the office fine if the amount is rounded each day. Rounding once gives ten satang more. | The project fine notice, signed changes, acceptance record and project journals. |
| Ban Phue | Even the smallest deduction under the annual price exceeds the paired entries by 57,461.33 under the ten-payment model. | Signed changes and project records for deductions, guarantees, reversals and payments. |

### How did the comparison change?

[![Two of ten tenders with paired blanks repeat the toner order. No match remains among the three goods tenders with paired blanks.](./coverage.svg)](https://probing.you/PGE/v15.27/#review27)

The [ACT archive](https://opendata.actai.co/dataset/ds_001_002) supplies recipient, filing, qualification and contract lists. We added the immediately preceding and following numbered files in the same year for each of four previously checked files. The [twelve files](./v15.27/filing_files27.csv) contain 26,380 distinct projects. We kept method code 16, a single populated list of each type, at least two filings and one contract naming a seller. We excluded the old Sa Kaeo record.

| Files | Comparison projects | One blank on each list | Same position | Different positions |
| --- | ---: | ---: | ---: | ---: |
| Original four | 3,911 | 25 | 10 | 15 |
| Additional eight | 6,194 | 30 | 9 | 21 |
| Combined | 10,105 | 55 | 19 | 36 |

For the [55 paired blanks](./v15.27/filing_pairs27.csv), both blank entries carry the same filing date. Each seller appears once among recipients and is absent from the visible names on both lists. Even when list lengths agree, 16 of 25 pairs have blanks at different positions. The date and row number cannot supply a receipt key.

* **Toner.** The filing list starts with a blank. The qualification list shows the second filer followed by a blank. Of 2,978 two-row comparisons, ten have paired blanks. Two repeat this ordering. They had three and four document recipients. Of the 1,012 goods comparisons, just three have paired blanks and none repeats the order. [Matched groups](./v15.27/filing_matches27.csv) · [Toner notice](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndk3/~edisp/uatucm497367.pdf#page=1)
* **Sa Kaeo.** Both later lists start with a blank. The [older register](./v15.27/archived_roles.csv) puts the seller first on both. The eight-row comparisons include 153 construction tenders. The absence of paired blanks among these offers no rule for filling the gap. [Sa Kaeo notice](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyx/~edisp/uatucm361057.pdf#page=1)

**Why the sample matters.** Of 61 contract labels beginning with กิจการร่วมค้า, 35 occur in projects with paired blanks. The corresponding count for other prefixes is 20 of 10,044. These are [literal label groups](./v15.27/filing_groups27.csv). Legal status was not checked. Three 2021 files account for 45 of the 55 pairs, including 32 of the 35 with that prefix. File selection, procurement type and year can all matter. The files are adjacent, may share upstream records and cannot estimate a national rate.

### Can an office entry identify a contract price?

The tests use [draft rates](./v15.27/drafts.csv) and [monthly office entries](./v15.27/office_trace.csv). Assume full attribution for the inverse calculation. Round halves up to the nearest satang. Test every price in the resulting [intervals](./v15.27/price_intervals.csv) against the printed, annual and award amounts. A fit alone cannot establish attribution. The Digital Government Development Agency is abbreviated DGA.

**Bua Yai.** The printed price is 9,795,403.17. DGA reports 9,881,330.00. At 0.1% a day for an assumed 33 days, rounding the printed price’s daily amount gives 9,795.40. Multiplying by 33 gives the full 323,248.20 in the [November 2019 office report](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408424.pdf#page=5). Rounding only the final amount gives 323,248.30.

| Rounding assumption | Lowest compatible price | Highest compatible price | Prices at one-satang steps |
| --- | ---: | ---: | ---: |
| Each day | 9,795,395.00 | 9,795,404.99 | 1,000 |
| Once for 33 days | 9,795,399.85 | 9,795,400.15 | 31 |

The DGA price gives 326,083.89 in either test, exceeding the November credit by 2,835.69. Adding the [October credit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=5) of 3,984 covers that amount. Subtracting the October debit of 2,656 first leaves a shortfall of 1,507.69. With whole daily charges, October cannot hold one day at the DGA rate. Including December permits more possibilities. [Time windows](./v15.27/deduction_windows.csv). The office report does not give a project-specific rounding rule.

**Ban Phue.** The printed total is 13,590,885.93. DGA reports 14,165,499.65. The [September 2022 accounts](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=5) show paired amounts of 1,359,088.59. Under a 10% deduction, dividing a total into ten positive payments allows more than one rounding result. Rounding either the deduction or the 90% net payment separately gives a combined compatible price range of 13,590,885.40 to 13,590,886.40. The [minimum deduction](./v15.27/deduction_tests.csv) for the DGA total is 1,416,549.92. Assigning every guarantee debit in that fiscal year still leaves 55,661.33 uncovered. These are bounds for the stated models. The actual payment schedule is unverified.

### How much of a price difference predates the award?

The [Excise pricing index](https://excise.go.th/excise2017/NEWS/BID_NEWS/SPECIAL/index.htm) provides two ten-month estimates. Each lists three market sources. A market quotation is a different record from a submitted offer. The [November report, p. 3](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653277.pdf#page=3) and [workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653276.xlsx) show the same budgets and reference amounts on the third sheet, rows 14 and 15.

| Pricing record | Months | Budget | Reference | Agreed | Reference less agreed |
| --- | ---: | ---: | ---: | ---: | ---: |
| [DC/DR, October 2025](https://excise.go.th/excise2017/NEWS/BID_NEWS/SPECIAL/UATUCM616559) | 10 | 30,803,200 | 25,669,300 | 25,660,000 | 9,300 |
| [Backup and VPN, October 2025](https://excise.go.th/cs/groups/public/documents/document/dwnt/nje2/~edisp/uatucm616659.pdf) | 10 | 1,777,800 | 1,481,500 | 1,479,000 | 2,500 |
| [DC/DR, September 2026](https://excise.go.th/cs/groups/public/documents/document/dwnt/njy4/~edisp/uatucm668263.pdf) | 12 | 30,792,000 | 30,792,000 | 30,780,000 | 12,000 |

The [DC/DR award notice](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM618029) gives the award value. The monthly report dates contracts 46 and 50 to 28 November 2025. The index entries dated 12 November can describe an earlier stage. Rows 210 and 211 may refer to one DC/DR purchase. Count the value once. The pricing forms do not restore the missing award attachments for rows 211 or 212, the two other unlinked rows, or the drive notice behind row 515. [Earlier comparison](./v15.27/monthly_crosswalk.csv)

The [later DC/DR award](https://excise.go.th/cs/groups/public/documents/document/dwnt/njy5/~edisp/uatucm669354.pdf) averages 2,565,000 per month against 2,566,000 for the earlier award. That comparison uses the stated durations. It assumes neither equal service specifications nor equal monthly payments. [Price calculations](./v15.27/service_basis.csv)

### What does a quoted price cell show?

Eleven [monthly workbooks](https://excise.go.th/excise2017/NEWS/BID_NEWS/SKR1/index.htm) for fiscal 2569 contain 196 numbered entries. The [coverage table](./v15.27/selection_months.csv) leaves April blank because only a PDF was linked. Of 48 rows labelled คัดเลือก, eight have a single readable amount and 38 show multiple prices. The third January sheet has two excluded price cells. G8 has irregular digit grouping and G34 is empty. We preserved both as unresolved. Thai digits were read numerically. The public table omits supplier identities.

In 36 of the 38 [multiple-price rows](./v15.27/selection_rows.csv), the agreed amount equals the lowest displayed price. Fifteen have a listed price equal to the reference. Removing both November services leaves 34 of 36 at the minimum and 13 of 36 with a reference match. [Other subsets](./v15.27/selection_checks.csv) · [Source hashes](./v15.27/basis_sources.csv)

The December third sheet reports a reference of 159,750 and an agreement of 1,566,480 at row 23. We retained those values without guessing a correction. A workbook can record fewer prices than names or reflect a later negotiation. These figures describe displayed cells. They cannot establish a complete bidding sequence or misconduct.

## What changed in v15.26 · 28 December 2026

The [earlier comparison](https://probing.you/PGE/v15.26/) checked the original four files, tested the office accounts and traced incomplete links to monthly reports.

## Scope and reproduction

In the [wider historical Excise sample](./v15.27/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain twelve new tables. The 141 tables from v15.26 are unchanged. Fields ending in `_satang` use integer satang. Keep all 153 CSVs, the [verification script](./v15.27/check_snapshot.py) and the [hash list](./v15.27/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.27/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.27/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

## Table index

### Archive placement and comparison groups

[filing files27](./v15.27/filing_files27.csv) · [filing groups27](./v15.27/filing_groups27.csv) · [filing pairs27](./v15.27/filing_pairs27.csv) · [filing matches27](./v15.27/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.27/price_intervals.csv) · [deduction tests](./v15.27/deduction_tests.csv) · [deduction windows](./v15.27/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.27/basis_sources.csv) · [service basis](./v15.27/service_basis.csv) · [selection months](./v15.27/selection_months.csv) · [selection rows](./v15.27/selection_rows.csv)

[selection checks](./v15.27/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.27/filing_controls26.csv) · [filing views](./v15.27/filing_views.csv) · [filing alignment](./v15.27/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.27/posting_limits.csv) · [posting offsets](./v15.27/posting_offsets.csv) · [posting windows](./v15.27/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.27/monthly_crosswalk.csv) · [monthly pool](./v15.27/monthly_pool.csv) · [order sources](./v15.27/order_sources.csv) · [project checks](./v15.27/project_checks.csv)

[candidate checks](./v15.27/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.27/filing_replay.csv) · [filing bounds](./v15.27/filing_bounds.csv) · [filing sources](./v15.27/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.27/clearing_inputs.csv) · [clearing flows](./v15.27/clearing_flows.csv) · [paired balances](./v15.27/paired_balances.csv) · [paired paths](./v15.27/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.27/award_rows.csv) · [document times](./v15.27/document_times.csv) · [link review](./v15.27/link_review.csv) · [archive checks](./v15.27/archive_checks.csv)

[date audit](./v15.27/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.27/opening_floor.csv) · [mask tests](./v15.27/mask_tests.csv) · [mask cases](./v15.27/mask_cases.csv) · [filing guides](./v15.27/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.27/line_tests.csv) · [line matches](./v15.27/line_matches.csv) · [opening tests](./v15.27/opening_tests.csv) · [opening matches](./v15.27/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.27/date_checks.csv) · [outage index](./v15.27/outage_index.csv) · [source clocks](./v15.27/source_clocks.csv) · [package clocks](./v15.27/package_clocks.csv)

[transition sources](./v15.27/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.27/instruments.csv) · [excise notices](./v15.27/excise_notices.csv) · [calendar windows](./v15.27/calendar_windows.csv) · [event routes](./v15.27/event_routes.csv)

[comparison sets](./v15.27/comparison_sets.csv) · [goods manual](./v15.27/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.27/benchmark.csv) · [verified](./v15.27/verified.csv) · [recovery](./v15.27/recovery.csv) · [bids](./v15.27/bids.csv)

[gaps](./v15.27/gaps.csv) · [conflicts](./v15.27/conflicts.csv) · [context](./v15.27/context.csv) · [registers](./v15.27/registers.csv)

[annual](./v15.27/annual.csv) · [agreements](./v15.27/agreements.csv) · [followup](./v15.27/followup.csv) · [field audit](./v15.27/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.27/overlap_inputs.csv) · [overlap checks](./v15.27/overlap_checks.csv) · [overlap stress](./v15.27/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.27/report_check.csv) · [row checks](./v15.27/row_checks.csv) · [row order](./v15.27/row_order.csv) · [collector checks](./v15.27/collector_checks.csv)

[position checks](./v15.27/position_checks.csv) · [hidden prices](./v15.27/hidden_prices.csv) · [filing controls](./v15.27/filing_controls.csv) · [archived roles](./v15.27/archived_roles.csv)

[archived slots](./v15.27/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.27/source_files.csv) · [source parts](./v15.27/source_parts.csv) · [archive coverage](./v15.27/archive_coverage.csv) · [source checks](./v15.27/source_checks.csv)

[document checks](./v15.27/document_checks.csv) · [attachment checks](./v15.27/attachment_checks.csv) · [search refresh](./v15.27/search_refresh.csv) · [case refresh](./v15.27/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.27/service_contracts.csv) · [service returns](./v15.27/service_returns.csv) · [service sample](./v15.27/service_sample.csv) · [annual lines](./v15.27/annual_lines.csv)

[annual parts](./v15.27/annual_parts.csv) · [agency scan](./v15.27/agency_scan.csv) · [agency parts](./v15.27/agency_parts.csv) · [fiscal review](./v15.27/fiscal_review.csv)

[construction files](./v15.27/construction_files.csv) · [cost bids](./v15.27/cost_bids.csv) · [contract fields](./v15.27/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.27/buyer_review.csv) · [buyer pairs](./v15.27/buyer_pairs.csv) · [buyer sources](./v15.27/buyer_sources.csv) · [selection log](./v15.27/selection_log.csv)

[selection controls](./v15.27/selection_controls.csv) · [pair candidates](./v15.27/pair_candidates.csv) · [key checks](./v15.27/key_checks.csv) · [year window](./v15.27/year_window.csv)

[window controls](./v15.27/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.27/date_fields.csv) · [date pairs](./v15.27/date_pairs.csv) · [date rules](./v15.27/date_rules.csv) · [form timing](./v15.27/form_timing.csv)

[legal forms](./v15.27/legal_forms.csv) · [display groups](./v15.27/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.27/monthly_reading.csv) · [schedule index](./v15.27/schedule_index.csv) · [progress](./v15.27/progress.csv) · [drafts](./v15.27/drafts.csv)

[stage check](./v15.27/stage_check.csv) · [stage inputs](./v15.27/stage_inputs.csv) · [stage blocks](./v15.27/stage_blocks.csv) · [stage order](./v15.27/stage_order.csv)

[direction checks](./v15.27/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.27/survey_lines.csv) · [price models](./v15.27/price_models.csv) · [estimate lines](./v15.27/estimate_lines.csv) · [quantity tests](./v15.27/quantity_tests.csv)

[whole fits](./v15.27/whole_fits.csv) · [nearby](./v15.27/nearby.csv) · [k rules](./v15.27/k_rules.csv) · [k months](./v15.27/k_months.csv)

[k ranges](./v15.27/k_ranges.csv) · [candidate prices](./v15.27/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.27/office_periods.csv) · [office refresh](./v15.27/office_refresh.csv) · [office trace](./v15.27/office_trace.csv) · [office choices](./v15.27/office_choices.csv)

[office stocks](./v15.27/office_stocks.csv) · [account checks](./v15.27/account_checks.csv) · [offset limits](./v15.27/offset_limits.csv) · [opening pairs](./v15.27/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.27/stock_paths.csv) · [credit share](./v15.27/credit_share.csv) · [boundary tests](./v15.27/boundary_tests.csv) · [boundary paths](./v15.27/boundary_paths.csv)

[timing checks](./v15.27/timing_checks.csv) · [amount stocks](./v15.27/amount_stocks.csv) · [amount timing](./v15.27/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.27/amount_replay.csv) · [amount bounds](./v15.27/amount_bounds.csv) · [amount relaxation](./v15.27/amount_relaxation.csv) · [amount omissions](./v15.27/amount_omissions.csv)

[amount subsets](./v15.27/amount_subsets.csv) · [amount choices](./v15.27/amount_choices.csv) · [amount witnesses](./v15.27/amount_witnesses.csv)
