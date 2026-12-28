# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.32/) · [Test the equipment total](https://probing.you/PGE/v15.32/#review32) · [Compare filing labels](https://probing.you/PGE/v15.32/#accounts32) · [Read the offer results](https://probing.you/PGE/v15.32/#records32)

## What changed in v15.32 · 28 December 2026

**Four purchases at Phimai add up to the Khorat office equipment debit of 913,783.50.** Among 15 contracts signed in September 2019 or scheduled to end that October, only one combination gives that total. The full fiscal-year file contains 47 matches. The difference matters when assessing the Bua Yai contract. All monetary figures below are in baht.

[![One match in the date window and 47 in the fiscal-year set. Eight of the 47 include the curtains purchase.](./coverage.svg)](https://probing.you/PGE/v15.32/#review32)

### Which purchases fit the debit?

The [FY 2562 CGD archive](https://data.go.th/dataset/cgd-contract-2562) contains 4,040,028 rows across nine files. We kept all 35 contracts with the exact Khorat area office label after trimming. These four list the same signature date, September 27, and the same end date, October 27. The calendar filters were chosen after inspection. Neither date proves an accounting entry.

| Phimai purchase | CGD part and data row | Contract amount |
| --- | --- | ---: |
| Air conditioning with installation | P1R273271 | 357,989.90 |
| CCTV with installation | P1R344651 | 272,293.60 |
| Equipment | P1R502295 | 164,700.00 |
| Curtains and blinds with installation | P2R97809 | 118,800.00 |
| **Total** | | **913,783.50** |

The [October trial balance, p. 2](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=2) shows that debit in office equipment. The same amount went through both sides of equipment clearing. We count the flow once. The [source list](./v15.32/amount_sources32.csv) includes ACT-hosted copies of e-GP awards and summaries for air conditioning, CCTV and curtains. The CGD snapshot shows the four in progress. The three summaries indicate delivery complete. No comparable summary was recovered for the equipment row.

The [matching sets](./v15.32/equipment_sets32.csv) use stable part and row references to the [contract list](./v15.32/amount_contracts32.csv). P1R273271 means data row 273271 after the header of part 1. Each subset takes a whole contract once or omits it. In the 35-contract universe, only air conditioning and CCTV occur in every matching set. Eight sets include curtains. One is the four-purchase set above.

| Contracts considered | Count | Sets totalling 913,783.50 | Sets totalling 118,800 | Sets totalling 32,873.17 |
| --- | ---: | ---: | ---: | ---: |
| Four purchases | 4 | 1 | 1 | 0 |
| September signatures | 11 | 1 | 1 | 0 |
| September signature or October end | 15 | 1 | 1 | 0 |
| Full year | 35 | 47 | 1 | 0 |

### Can that identify the Bua Yai amount?

Keep the [earlier assumption](./v15.32/clearing_flows.csv) of 6,840,530 through September. The e-GP figure of 9,795,403.17 then leaves a final group of 2,954,873.17. The DGA total of 9,881,330 gives 3,040,800. The first group equals the October construction-in-progress debit. Subtracting each group from the [October closing receipt and invoice credit of 3,073,673.17](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=4) gives 118,800 and 32,873.17 respectively.

The Phimai curtains order accounts for the only whole-contract combination giving 118,800. That does not prove the office carried it into November. If structures clearing of 5,995,673.17 and all equipment of 913,783.50 passed through October credit turnover of 7,423,656.67, another **514,200** would remain. Portions of that pool could accommodate either residual. The [November balance](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408424.pdf#page=4) cannot identify the projects behind the debit. [Source lines](./v15.32/amount_ledger32.csv) · [Scenarios](./v15.32/amount_tests32.csv)

**Ban Phue.** Between [August 2022](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndy5/~edisp/uatucm469099.pdf#page=3) closing and [September](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=3) opening, the construction balance falls by 933,919.96. Other equipment and construction clearing rise by 340,680 and 593,239.96. The September construction debit of 2,044,080 equals the equipment credit of 340,680 plus the clearing credit of 1,703,400. The numerical offsets do not identify a transfer or contract. A search of FY 2565 part 1 covered 516,569 rows only.

The **85,926.83** Bua Yai and **574,613.72** Ban Phue differences still require executed changes and project-specific settlement, deduction or reversal evidence. A balance difference alone does not establish loss.

### Why seven matching names yield five matching keys

For Sa Kaeo, the [eight filing rows](./v15.32/filing_panels32.csv) link to recipients and qualifications by exact archive keys. Seven qualification labels agree with the seven printed offer labels. Only five corresponding keys match. Printed offers 4 and 5 align by name to archive keys of 40 and 29 digits. In other projects the first label occurs seven times with its printed key, seven times with the different archive string and four times without a key. The second label occurs once under each string.

In the [comparison files](./v15.32/filing_sources32.csv), 29 of 5,575 labels associated with a 13-digit key occur with multiple such keys. For the sole printed toner offer, eight other records have the same label. Two show its key and six leave it empty. The [repeated labels](./v15.32/filing_repeats32.csv) concern other projects. In that table, S43R4297 means source split 43, data record 4297 after the header. These positions do not identify the blank receipt.

The Sa Kaeo contract key aligns with filing 1. The label differs between the filing and qualification extracts. Among 917 fully named 2019 comparison projects with agreeing seller keys, 469 exhibit this two-label pattern. In nine comparison projects with nine recipients, two filings and reversed qualification order, the seller appears first in five and second in four. Neither ordering rule determines an identity. [Group definitions and counts](./v15.32/filing_groups32.csv)

The [four original cases](./v15.32/followup.csv) remain open. Both filing cases need a common reference joining the successful receipt, quotation and committee record. The opening minima remain 71,400 and 2,450 below the lowest printed offers.

### What the spelling filter missed

We rechecked the [monthly archive](https://excise.go.th/excise2017/NEWS/BID_NEWS/SKR1/index.htm) for fiscal 2025. After excluding the May link to a later March workbook, 11 workbooks remained. The comparison uses 26 DGA e-bidding records for the main purchasing unit in the historical sample. We matched by unit, contract fiscal year and order number without using amounts. We normalized Thai digits in reference numbers and lowercased and trimmed the method field. The [five filter tests](./v15.32/method_counts32.csv) concern this sample only.

| Column E | Workbook rows | Linked by reference | Amounts agree | Dates agree |
| --- | ---: | ---: | ---: | ---: |
| e-bidding | 23 | 18 | 18 | 17 |
| e-biddinf and e-biding | 6 | 5 | 3 | 5 |
| Combined | 29 | 23 | 21 | 22 |

The apparent perfect amount agreement in the first row depends on a spelling filter. [June order 102](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653110.xlsx) repeats the 49,850,200 budget as its agreement. DGA and the [earlier e-GP register](./v15.32/registers.csv) give 49,590,000. The difference is 260,200. [July order 103](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653844.xlsx) has a different explanation. The e-GP contract shows 35,122,890 as the total and 3,716,001.77 and 31,406,888.23 as joint-venture components. DGA shows the first component only. Adding the portal total to the two parts would double the amount. Six workbook references and three service references remain unpaired in the [comparison](./v15.32/order_links32.csv).

### What the original offer results establish

The [e-GP search page](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) accepts project numbers. Use the procurement year in the [record index](./v15.32/portal_files32.csv), which can differ from the contract year. The five usable tables are a targeted selection. [14 offer rows](./v15.32/offer_rows32.csv) · [Four portal contract lines](./v15.32/portal_lines32.csv) · [Buyer and DGA files](./v15.32/buyer_sources32.csv)

* **FY 2569 order 88.** The selected offer is 28,639,000. A second offer of 28,749,000 passed and the 28,700,000 offer did not. Neither of the March workbook’s two prices, 17,770,000 and 17,800,000, appears in this table. Both also appear under order 81. The selected price agrees with the [award](https://excise.go.th/cs/groups/public/documents/document/dwnt/njm3/~edisp/uatucm637103.pdf) and DGA. The reason for the repeated prices remains unknown.
* **FY 2569 order 98.** The portal contract confirms publicity materials, April 23 and 3,850,000. The [April form, p. 3](https://excise.go.th/cs/groups/public/documents/document/dwnt/njux/~edisp/uatucm651896.pdf#page=3) lists a marker purchase under the same number and date. The result reports price and quality criteria. The lowest offer, 2,999,252.80, did not win. We did not recover the scores or a correction to the monthly form.
* **Scope.** The seven public DGA records temporarily unavailable in the last review now match the saved copies byte for byte. Other result or contract views were unavailable or incomplete. We have no new project link for the unclear first April reference or March order 80. The reporting differences do not establish collusion or responsibility.

## What changed in v15.31 · 28 December 2026

The [prior edition](https://probing.you/PGE/v15.31/) identified a repeated workbook, distinguished filing rows from qualification rows and compared alternative posting routes with office totals.


## Scope and reproduction

In the [wider historical Excise sample](./v15.32/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain fifteen new tables. The 203 tables from v15.31 are unchanged. Fields ending in `_satang` use integer satang. Keep all 218 CSVs, the [verification script](./v15.32/check_snapshot.py) and the [hash list](./v15.32/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.32/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.32/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

## Table index

### Office accounts and contract combinations

[amount sources32](./v15.32/amount_sources32.csv) · [amount contracts32](./v15.32/amount_contracts32.csv) · [amount ledger32](./v15.32/amount_ledger32.csv) · [amount tests32](./v15.32/amount_tests32.csv)

[equipment sets32](./v15.32/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.32/filing_panels32.csv) · [filing repeats32](./v15.32/filing_repeats32.csv) · [filing groups32](./v15.32/filing_groups32.csv) · [filing sources32](./v15.32/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.32/order_links32.csv) · [method counts32](./v15.32/method_counts32.csv) · [buyer sources32](./v15.32/buyer_sources32.csv) · [offer rows32](./v15.32/offer_rows32.csv)

[portal lines32](./v15.32/portal_lines32.csv) · [portal files32](./v15.32/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.32/calendar31.csv) · [sheets31](./v15.32/sheets31.csv) · [repeats31](./v15.32/repeats31.csv) · [april31](./v15.32/april31.csv)

[monthly sources31](./v15.32/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.32/filing_types31.csv) · [filing links31](./v15.32/filing_links31.csv) · [filing sources31](./v15.32/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.32/amount_sources31.csv) · [amount tests31](./v15.32/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.32/offer_checks30.csv) · [offer rows30](./v15.32/offer_rows30.csv) · [award notes30](./v15.32/award_notes30.csv) · [buyer files30](./v15.32/buyer_files30.csv)

[matched orders30](./v15.32/matched_orders30.csv) · [comparison tests30](./v15.32/comparison_tests30.csv) · [contract lines30](./v15.32/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.32/filing_tests30.csv) · [filing evidence30](./v15.32/filing_evidence30.csv) · [filing sources30](./v15.32/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.32/source_lines30.csv) · [posting tests30](./v15.32/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.32/security_sources29.csv) · [security bridge29](./v15.32/security_bridge29.csv) · [guarantee cohorts29](./v15.32/guarantee_cohorts29.csv) · [fine controls29](./v15.32/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.32/filing_tests29.csv) · [filing examples29](./v15.32/filing_examples29.csv) · [filing cells29](./v15.32/filing_cells29.csv) · [document views29](./v15.32/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.32/order_chain29.csv) · [reference totals29](./v15.32/reference_totals29.csv) · [prior orders29](./v15.32/prior_orders29.csv) · [ebid terms29](./v15.32/ebid_terms29.csv)

[tender objects29](./v15.32/tender_objects29.csv) · [buyer files29](./v15.32/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.32/buyer_files28.csv) · [buyer scope28](./v15.32/buyer_scope28.csv) · [service terms28](./v15.32/service_terms28.csv) · [price steps28](./v15.32/price_steps28.csv)

[reference tests28](./v15.32/reference_tests28.csv) · [order review28](./v15.32/order_review28.csv) · [offer rows28](./v15.32/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.32/filing_fields28.csv) · [filing shapes28](./v15.32/filing_shapes28.csv) · [filing tests28](./v15.32/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.32/carryover28.csv) · [fine limits28](./v15.32/fine_limits28.csv) · [later entries28](./v15.32/later_entries28.csv) · [release limits28](./v15.32/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.32/filing_files27.csv) · [filing groups27](./v15.32/filing_groups27.csv) · [filing pairs27](./v15.32/filing_pairs27.csv) · [filing matches27](./v15.32/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.32/price_intervals.csv) · [deduction tests](./v15.32/deduction_tests.csv) · [deduction windows](./v15.32/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.32/basis_sources.csv) · [service basis](./v15.32/service_basis.csv) · [selection months](./v15.32/selection_months.csv) · [selection rows](./v15.32/selection_rows.csv)

[selection checks](./v15.32/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.32/filing_controls26.csv) · [filing views](./v15.32/filing_views.csv) · [filing alignment](./v15.32/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.32/posting_limits.csv) · [posting offsets](./v15.32/posting_offsets.csv) · [posting windows](./v15.32/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.32/monthly_crosswalk.csv) · [monthly pool](./v15.32/monthly_pool.csv) · [order sources](./v15.32/order_sources.csv) · [project checks](./v15.32/project_checks.csv)

[candidate checks](./v15.32/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.32/filing_replay.csv) · [filing bounds](./v15.32/filing_bounds.csv) · [filing sources](./v15.32/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.32/clearing_inputs.csv) · [clearing flows](./v15.32/clearing_flows.csv) · [paired balances](./v15.32/paired_balances.csv) · [paired paths](./v15.32/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.32/award_rows.csv) · [document times](./v15.32/document_times.csv) · [link review](./v15.32/link_review.csv) · [archive checks](./v15.32/archive_checks.csv)

[date audit](./v15.32/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.32/opening_floor.csv) · [mask tests](./v15.32/mask_tests.csv) · [mask cases](./v15.32/mask_cases.csv) · [filing guides](./v15.32/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.32/line_tests.csv) · [line matches](./v15.32/line_matches.csv) · [opening tests](./v15.32/opening_tests.csv) · [opening matches](./v15.32/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.32/date_checks.csv) · [outage index](./v15.32/outage_index.csv) · [source clocks](./v15.32/source_clocks.csv) · [package clocks](./v15.32/package_clocks.csv)

[transition sources](./v15.32/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.32/instruments.csv) · [excise notices](./v15.32/excise_notices.csv) · [calendar windows](./v15.32/calendar_windows.csv) · [event routes](./v15.32/event_routes.csv)

[comparison sets](./v15.32/comparison_sets.csv) · [goods manual](./v15.32/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.32/benchmark.csv) · [verified](./v15.32/verified.csv) · [recovery](./v15.32/recovery.csv) · [bids](./v15.32/bids.csv)

[gaps](./v15.32/gaps.csv) · [conflicts](./v15.32/conflicts.csv) · [context](./v15.32/context.csv) · [registers](./v15.32/registers.csv)

[annual](./v15.32/annual.csv) · [agreements](./v15.32/agreements.csv) · [followup](./v15.32/followup.csv) · [field audit](./v15.32/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.32/overlap_inputs.csv) · [overlap checks](./v15.32/overlap_checks.csv) · [overlap stress](./v15.32/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.32/report_check.csv) · [row checks](./v15.32/row_checks.csv) · [row order](./v15.32/row_order.csv) · [collector checks](./v15.32/collector_checks.csv)

[position checks](./v15.32/position_checks.csv) · [hidden prices](./v15.32/hidden_prices.csv) · [filing controls](./v15.32/filing_controls.csv) · [archived roles](./v15.32/archived_roles.csv)

[archived slots](./v15.32/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.32/source_files.csv) · [source parts](./v15.32/source_parts.csv) · [archive coverage](./v15.32/archive_coverage.csv) · [source checks](./v15.32/source_checks.csv)

[document checks](./v15.32/document_checks.csv) · [attachment checks](./v15.32/attachment_checks.csv) · [search refresh](./v15.32/search_refresh.csv) · [case refresh](./v15.32/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.32/service_contracts.csv) · [service returns](./v15.32/service_returns.csv) · [service sample](./v15.32/service_sample.csv) · [annual lines](./v15.32/annual_lines.csv)

[annual parts](./v15.32/annual_parts.csv) · [agency scan](./v15.32/agency_scan.csv) · [agency parts](./v15.32/agency_parts.csv) · [fiscal review](./v15.32/fiscal_review.csv)

[construction files](./v15.32/construction_files.csv) · [cost bids](./v15.32/cost_bids.csv) · [contract fields](./v15.32/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.32/buyer_review.csv) · [buyer pairs](./v15.32/buyer_pairs.csv) · [buyer sources](./v15.32/buyer_sources.csv) · [selection log](./v15.32/selection_log.csv)

[selection controls](./v15.32/selection_controls.csv) · [pair candidates](./v15.32/pair_candidates.csv) · [key checks](./v15.32/key_checks.csv) · [year window](./v15.32/year_window.csv)

[window controls](./v15.32/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.32/date_fields.csv) · [date pairs](./v15.32/date_pairs.csv) · [date rules](./v15.32/date_rules.csv) · [form timing](./v15.32/form_timing.csv)

[legal forms](./v15.32/legal_forms.csv) · [display groups](./v15.32/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.32/monthly_reading.csv) · [schedule index](./v15.32/schedule_index.csv) · [progress](./v15.32/progress.csv) · [drafts](./v15.32/drafts.csv)

[stage check](./v15.32/stage_check.csv) · [stage inputs](./v15.32/stage_inputs.csv) · [stage blocks](./v15.32/stage_blocks.csv) · [stage order](./v15.32/stage_order.csv)

[direction checks](./v15.32/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.32/survey_lines.csv) · [price models](./v15.32/price_models.csv) · [estimate lines](./v15.32/estimate_lines.csv) · [quantity tests](./v15.32/quantity_tests.csv)

[whole fits](./v15.32/whole_fits.csv) · [nearby](./v15.32/nearby.csv) · [k rules](./v15.32/k_rules.csv) · [k months](./v15.32/k_months.csv)

[k ranges](./v15.32/k_ranges.csv) · [candidate prices](./v15.32/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.32/office_periods.csv) · [office refresh](./v15.32/office_refresh.csv) · [office trace](./v15.32/office_trace.csv) · [office choices](./v15.32/office_choices.csv)

[office stocks](./v15.32/office_stocks.csv) · [account checks](./v15.32/account_checks.csv) · [offset limits](./v15.32/offset_limits.csv) · [opening pairs](./v15.32/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.32/stock_paths.csv) · [credit share](./v15.32/credit_share.csv) · [boundary tests](./v15.32/boundary_tests.csv) · [boundary paths](./v15.32/boundary_paths.csv)

[timing checks](./v15.32/timing_checks.csv) · [amount stocks](./v15.32/amount_stocks.csv) · [amount timing](./v15.32/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.32/amount_replay.csv) · [amount bounds](./v15.32/amount_bounds.csv) · [amount relaxation](./v15.32/amount_relaxation.csv) · [amount omissions](./v15.32/amount_omissions.csv)

[amount subsets](./v15.32/amount_subsets.csv) · [amount choices](./v15.32/amount_choices.csv) · [amount witnesses](./v15.32/amount_witnesses.csv)
