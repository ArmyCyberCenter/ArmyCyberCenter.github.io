# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.26/) · [Compare bidder lists](https://probing.you/PGE/v15.26/#review26) · [Test the accounts](https://probing.you/PGE/v15.26/#accounts26) · [Trace award notices](https://probing.you/PGE/v15.26/#records26)

## What changed in v15.26 · 28 December 2026

**Four questions remain open in the Thai Excise Department records.** Two tenders have a filing with no name and an offer missing from the printed list. In two construction projects, the printed contract total falls below the annual figure. The [four records](./v15.26/followup.csv) show where the sources agree and what still needs checking.

| Purchase | Original gap | New evidence |
| --- | --- | --- |
| Sa Kaeo repairs | Eight filings and seven visible offers. The lowest visible offer exceeds the opening minimum by 71,400. | The archive places the seller first on both lists. No comparison with paired blanks has eight rows on each list. |
| Toner | Two filings and one visible offer, 2,450 above the opening minimum. | Another tender shows the same pattern, with the first filing name and the second qualification name blank. |
| Bua Yai | The printed total is 85,926.83 lower. | If a fine reduces only the payable, the final work implied by the annual total exceeds the November limit by 7,853.44. Changing the assumed withholding base removes that excess. |
| Ban Phue | The printed total is 574,613.72 lower. | Under four different accounting assumptions, the final three months have room for only 161,182 of the difference. |

Amounts are in Thai baht. The [opening summaries](./v15.26/opening_floor.csv) and [printed reports](./v15.26/report_check.csv) come from Thailand’s electronic procurement system (e-GP). The Digital Government Development Agency (DGA) supplies the annual figures.

### Do blanks appear in the same position on both lists?

**The blanks line up in 10 tenders and fall in different positions in 15.** Nine tenders have lists of equal length with the same visible names. The blanks line up in four of those nine and differ in five. A row number alone cannot identify the unnamed bidder.

[![Of 25 tenders with a blank in both lists, 10 have blanks in the same position and 15 in different positions. Among nine equal-length pairs, four positions agree and five differ.](./coverage.svg)](https://probing.you/PGE/v15.26/#review26)

The [comparison](./v15.26/filing_controls26.csv) starts with 7,557 projects from four [ACT procurement files](https://opendata.actai.co/dataset/ds_001_002). It keeps electronic tenders under method code 16 with one list each for recipients, filings, qualifications and contracts, at least two filings, and one contract row naming a seller. Excluding the historical Sa Kaeo record leaves 3,911 tenders. Toner is absent from these files.

[25 of the 3,911 tenders](./v15.26/filing_views.csv) have one empty name on each list and the same filing date in both blank rows. The contract seller’s name appears once among recipients and nowhere among the visible filers or qualified bidders. In one other tender all rows have names, yet none matches the seller’s exact wording. A missing text match alone cannot establish a blank. The four files cover selected projects and may share upstream records. These counts cannot estimate how often such blanks occur elsewhere.

* **Sa Kaeo.** The [earlier register](./v15.26/archived_roles.csv) names all eight filers. After the seller, the qualification order agrees with the seven [printed offers](./v15.26/archived_slots.csv). Both [later lists](./v15.26/row_order.csv) start with a blank.
* **Toner.** Of four [comparisons](./v15.26/filing_alignment.csv) with two rows in each list and paired blanks, one repeats the toner order exactly. The qualification list shows the second filer followed by a blank. That tender had three recipients. Toner had nine.

The [Sa Kaeo award](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyx/~edisp/uatucm361057.pdf#page=1) and [toner award](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndk3/~edisp/uatucm497367.pdf#page=1) name the sellers. Verifying either blank still requires a common reference linking a successful submission receipt, its quotation and the committee’s offer list.

### Bua Yai · Could a fine explain the November entries?

Keep the [earlier work](./v15.26/clearing_flows.csv) through September 2019 at 6,840,530.00. The printed total of 9,795,403.17 then leaves 2,954,873.17 for the final work. DGA’s total of 9,881,330.00 leaves 3,040,800.00. A [government accounting example, pages 25–26](https://www.fpo.go.th/main/getattachment/Department/Internal-Audit-Group/แนวทางการปฏิบัติ/9345/การบันทึกรายการบัญชี.pdf.aspx#page=25) shows how a fine can reduce a payable. The [November office report, pages 4–5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408424.pdf#page=4) lists 323,248.20 in other fines without a project reference.

The [three tests](./v15.26/posting_offsets.csv) give this project the full available amounts in three office accounts. They use debits for goods and invoice receipts, credits for external trade payables and credits for corporate withholding. The last two tests assign the full fine to this project as a hypothetical offset.

| How the fine enters the test | Largest final group | Printed group | DGA group |
| --- | ---: | ---: | ---: |
| No offset | 2,882,843.59 | 72,029.58 over | 157,956.41 over |
| Reduce the payable only | 3,032,946.56 | Fits | 7,853.44 over |
| Reduce both payable and withholding base | 3,073,673.17 | Fits | Fits |

The [monthly limits](./v15.26/posting_limits.csv) assume one amount including 7% VAT and 1% withholding on the amount excluding VAT, rounded once to the nearest satang with halves rounded up. The middle row’s excess is in gross work units. It corresponds to 73.40 in withholding. Moving 85,926.83 from Phimai to Bua Yai in [December 2018](./v15.26/line_tests.csv) would make the DGA group fit that test too, but would break the match with Phimai’s published price. The [October construction debit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=3) remains a separate constraint.

### Ban Phue · How far back would the difference have to reach?

An estimated opening amount of 2,273,039.69 and twelve months of investment credits give the printed total of 13,590,885.93. DGA reports 14,165,499.65. Reserve the monthly transfers against the same three accounts. Then allow extra work from a hypothetical separate funding source. Receipt debits leave room for just 48,828 in [July](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndyz/~edisp/uatucm463601.pdf#page=4), 42,000 in [August](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndy5/~edisp/uatucm469099.pdf#page=4) and 70,354 in [September 2022](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=4). **That leaves 413,431.72 outside those months.**

Extend the [comparison period](./v15.26/posting_windows.csv) back one month at a time, always ending in September 2022. The first period with enough room depends on the assumption.

| Requirements | Latest start that works | Room for extra work |
| --- | --- | ---: |
| All three limits in each month | December 2021 | 600,399.30 |
| Receipts and payables only in each month | March 2022 | 763,493.50 |
| Pool each account across the period | April 2022 | 639,537.17 |
| All three limits, only in months with investment credits | None | 242,019.00 over the full year |

The office totals cover many projects. These assumptions cannot establish a payment or date an amendment. Resolving either construction total requires signed changes and acceptance records linked to project journals, deductions, reversals and payments.

### What did the four-drive purchase link to?

[Row 515](./v15.26/award_rows.csv) of the [Excise award index](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/index.htm) lists four drives on 21 May 2024. Its link opens the [laboratory repair notice](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM544192) also linked from row 514. The [May procurement report, pages 3–5](https://excise.go.th/cs/groups/public/documents/document/dwnt/ntuw/~edisp/uatucm550934.pdf#page=3) separates three orders from fiscal year 2567.

| Index row | Monthly entry | Date in May 2024 | Order | Agreed amount |
| --- | --- | --- | ---: | ---: |
| 517 | [HPLC repair](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM543585), page 4 | 20 May | 25 | 10,058 |
| 515 | Four drives, page 3 | 21 May | 40 | 10,486 |
| 514 | HPLC repair, page 5 | 23 May | 27 | 240,108 |

The index says “1 TH” and the monthly report says “1 TB”. The [DGA record](./v15.26/project_checks.csv) agrees with the monthly report on the drive order number, date and amount. This corroborates the purchase. The original notice for row 515 remains unverified.

### Are the four missing links recoverable from monthly reports?

The [nine-row table](./v15.26/monthly_crosswalk.csv) covers the four unlinked rows, row 515 and four linked rows for comparison. All four unlinked rows have possible matches in fiscal year 2569. **No original attachment was restored.** The [November report](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653277.pdf#page=2) and [December report](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653284.pdf#page=1) give order or contract dates, which can differ from the index dates.

| Unlinked row | Index date in 2025 | Candidate in the monthly report | Amount |
| --- | --- | --- | ---: |
| 214 | 10 November | Paper counter repair, 10 November | 41,195 |
| 212 | 12 November | Backup and VPN maintenance, 28 November | 1,479,000 |
| 211 | 12 November | DC/DR facilities maintenance, 28 November | 25,660,000 |
| 195 | 18 December | Two 50-seat coaches, 18 December | 66,000 |

Two checks show why a candidate needs more evidence. [Row 210](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM618029) and row 211 use different spellings for the same DC/DR subject on 12 November and point to one possible contract. [Row 197](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM621944) concerns three coaches on 11 December. Each coach order totals 66,000. For rows 197 and 517, the DGA records also agree with the monthly reports on the date, order sequence and amount.

The [November](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653276.xlsx) and [December](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653285.xlsx) spreadsheets contain [45 entries](./v15.26/monthly_pool.csv) in all. A [within-month check](./v15.26/candidate_checks.csv) finds 25 rows sharing a printed item number and 19 sharing an order sequence. Combining date and amount distinguishes all 42 rows with valid dates. Three print the year as 25688. Those entries keep the original text and an empty date, so only tests requiring a date exclude them. Month, worksheet and physical row locate all 45 entries in the [original files](./v15.26/order_sources.csv). A unique location cannot authenticate a missing link.

These checks establish neither coordinated conduct nor financial loss.

## What changed in v15.25 · 28 December 2026

The [archived v15.25 report](https://probing.you/PGE/v15.25/) hid names and offers in 93 complete tenders. Of 341 same-position tests, 84 passed the price test. In 64 of those 84, the hidden name and offer belonged to different filings. The [earlier account tests](./v15.26/paired_paths.csv) examined construction balances and rounding. The [award review](./v15.26/link_review.csv) found five documents each serving two index rows, including two pairs with different subjects.

## Scope and reproduction

In the [wider historical Excise sample](./v15.26/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain eleven new tables. The 130 tables from v15.25 are unchanged. Fields ending in `_satang` use integer satang. Keep all 141 CSVs, the [verification script](./v15.26/check_snapshot.py) and the [hash list](./v15.26/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.26/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.26/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

## Table index

### Blank names in filing and qualification lists

[filing controls26](./v15.26/filing_controls26.csv) · [filing views](./v15.26/filing_views.csv) · [filing alignment](./v15.26/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.26/posting_limits.csv) · [posting offsets](./v15.26/posting_offsets.csv) · [posting windows](./v15.26/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.26/monthly_crosswalk.csv) · [monthly pool](./v15.26/monthly_pool.csv) · [order sources](./v15.26/order_sources.csv) · [project checks](./v15.26/project_checks.csv)

[candidate checks](./v15.26/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.26/filing_replay.csv) · [filing bounds](./v15.26/filing_bounds.csv) · [filing sources](./v15.26/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.26/clearing_inputs.csv) · [clearing flows](./v15.26/clearing_flows.csv) · [paired balances](./v15.26/paired_balances.csv) · [paired paths](./v15.26/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.26/award_rows.csv) · [document times](./v15.26/document_times.csv) · [link review](./v15.26/link_review.csv) · [archive checks](./v15.26/archive_checks.csv)

[date audit](./v15.26/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.26/opening_floor.csv) · [mask tests](./v15.26/mask_tests.csv) · [mask cases](./v15.26/mask_cases.csv) · [filing guides](./v15.26/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.26/line_tests.csv) · [line matches](./v15.26/line_matches.csv) · [opening tests](./v15.26/opening_tests.csv) · [opening matches](./v15.26/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.26/date_checks.csv) · [outage index](./v15.26/outage_index.csv) · [source clocks](./v15.26/source_clocks.csv) · [package clocks](./v15.26/package_clocks.csv)

[transition sources](./v15.26/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.26/instruments.csv) · [excise notices](./v15.26/excise_notices.csv) · [calendar windows](./v15.26/calendar_windows.csv) · [event routes](./v15.26/event_routes.csv)

[comparison sets](./v15.26/comparison_sets.csv) · [goods manual](./v15.26/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.26/benchmark.csv) · [verified](./v15.26/verified.csv) · [recovery](./v15.26/recovery.csv) · [bids](./v15.26/bids.csv)

[gaps](./v15.26/gaps.csv) · [conflicts](./v15.26/conflicts.csv) · [context](./v15.26/context.csv) · [registers](./v15.26/registers.csv)

[annual](./v15.26/annual.csv) · [agreements](./v15.26/agreements.csv) · [followup](./v15.26/followup.csv) · [field audit](./v15.26/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.26/overlap_inputs.csv) · [overlap checks](./v15.26/overlap_checks.csv) · [overlap stress](./v15.26/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.26/report_check.csv) · [row checks](./v15.26/row_checks.csv) · [row order](./v15.26/row_order.csv) · [collector checks](./v15.26/collector_checks.csv)

[position checks](./v15.26/position_checks.csv) · [hidden prices](./v15.26/hidden_prices.csv) · [filing controls](./v15.26/filing_controls.csv) · [archived roles](./v15.26/archived_roles.csv)

[archived slots](./v15.26/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.26/source_files.csv) · [source parts](./v15.26/source_parts.csv) · [archive coverage](./v15.26/archive_coverage.csv) · [source checks](./v15.26/source_checks.csv)

[document checks](./v15.26/document_checks.csv) · [attachment checks](./v15.26/attachment_checks.csv) · [search refresh](./v15.26/search_refresh.csv) · [case refresh](./v15.26/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.26/service_contracts.csv) · [service returns](./v15.26/service_returns.csv) · [service sample](./v15.26/service_sample.csv) · [annual lines](./v15.26/annual_lines.csv)

[annual parts](./v15.26/annual_parts.csv) · [agency scan](./v15.26/agency_scan.csv) · [agency parts](./v15.26/agency_parts.csv) · [fiscal review](./v15.26/fiscal_review.csv)

[construction files](./v15.26/construction_files.csv) · [cost bids](./v15.26/cost_bids.csv) · [contract fields](./v15.26/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.26/buyer_review.csv) · [buyer pairs](./v15.26/buyer_pairs.csv) · [buyer sources](./v15.26/buyer_sources.csv) · [selection log](./v15.26/selection_log.csv)

[selection controls](./v15.26/selection_controls.csv) · [pair candidates](./v15.26/pair_candidates.csv) · [key checks](./v15.26/key_checks.csv) · [year window](./v15.26/year_window.csv)

[window controls](./v15.26/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.26/date_fields.csv) · [date pairs](./v15.26/date_pairs.csv) · [date rules](./v15.26/date_rules.csv) · [form timing](./v15.26/form_timing.csv)

[legal forms](./v15.26/legal_forms.csv) · [display groups](./v15.26/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.26/monthly_reading.csv) · [schedule index](./v15.26/schedule_index.csv) · [progress](./v15.26/progress.csv) · [drafts](./v15.26/drafts.csv)

[stage check](./v15.26/stage_check.csv) · [stage inputs](./v15.26/stage_inputs.csv) · [stage blocks](./v15.26/stage_blocks.csv) · [stage order](./v15.26/stage_order.csv)

[direction checks](./v15.26/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.26/survey_lines.csv) · [price models](./v15.26/price_models.csv) · [estimate lines](./v15.26/estimate_lines.csv) · [quantity tests](./v15.26/quantity_tests.csv)

[whole fits](./v15.26/whole_fits.csv) · [nearby](./v15.26/nearby.csv) · [k rules](./v15.26/k_rules.csv) · [k months](./v15.26/k_months.csv)

[k ranges](./v15.26/k_ranges.csv) · [candidate prices](./v15.26/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.26/office_periods.csv) · [office refresh](./v15.26/office_refresh.csv) · [office trace](./v15.26/office_trace.csv) · [office choices](./v15.26/office_choices.csv)

[office stocks](./v15.26/office_stocks.csv) · [account checks](./v15.26/account_checks.csv) · [offset limits](./v15.26/offset_limits.csv) · [opening pairs](./v15.26/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.26/stock_paths.csv) · [credit share](./v15.26/credit_share.csv) · [boundary tests](./v15.26/boundary_tests.csv) · [boundary paths](./v15.26/boundary_paths.csv)

[timing checks](./v15.26/timing_checks.csv) · [amount stocks](./v15.26/amount_stocks.csv) · [amount timing](./v15.26/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.26/amount_replay.csv) · [amount bounds](./v15.26/amount_bounds.csv) · [amount relaxation](./v15.26/amount_relaxation.csv) · [amount omissions](./v15.26/amount_omissions.csv)

[amount subsets](./v15.26/amount_subsets.csv) · [amount choices](./v15.26/amount_choices.csv) · [amount witnesses](./v15.26/amount_witnesses.csv)
