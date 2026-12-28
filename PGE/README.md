# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.30/) · [Check the offers](https://probing.you/PGE/v15.30/#review30) · [Compare contracts and filings](https://probing.you/PGE/v15.30/#records30) · [Test the office totals](https://probing.you/PGE/v15.30/#accounts30)

## What changed in v15.30 · 28 December 2026

**The e-GP result for order 118 shows a winning offer of 76,600,000.** The [September workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njc0/~edisp/uatucm674197.xlsx) and [monthly PDF, p. 4](https://excise.go.th/cs/groups/public/documents/document/dwnt/njc0/~edisp/uatucm674198.pdf#page=4) both show `76,6000,000` for the first offer. We preserve that malformed entry. The portal lists the bidders in reverse order. Its second row shows 76,600,000 as both the submitted and the agreed price.

[![Order 118. The first workbook offer reads 76,6000,000. The portal lists the other offer first at 76,730,000 and the winning offer second at 76,600,000.](./coverage.svg)](https://probing.you/PGE/v15.30/#review30)

Amounts in this guide are in baht. Order numbers refer to the buyer’s contracts for fiscal year 2569. To check a portal result, find the order in the [seven project records](./v15.30/offer_checks30.csv), then search the [e-GP portal](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) by project number. The link opens the search page. We checked that the project number appeared in both the project record and the result.

### What changes when the rows move?

In the workbook, column F lists bidders, G lists their offers and I gives the agreement amount. For the [22 portal rows](./v15.30/offer_rows30.csv), we removed list numbers and trailing numeric identifiers from bidder labels. We then normalized Unicode and removed whitespace before matching labels. This comparison cannot certify legal identity. We chose seven available results for specific checks. They form a convenience sample.

| Order | Workbook offer position | Offer in workbook | Row in e-GP | Offer in e-GP | Selected |
| --- | ---: | ---: | ---: | ---: | --- |
| 118 | 1 | `76,6000,000` | 2 | 76,600,000 | Yes |
| 118 | 2 | 76,730,000 | 1 | 76,730,000 | No |
| 114 | 1 | 85,500,000 | 2 | 85,500,000 | Yes |
| 114 | 2 | 85,603,100 | 1 | 85,603,100 | No |

For **118**, cell I9, the [award notice](https://excise.go.th/cs/groups/public/documents/document/dwnt/njy2/~edisp/uatucm666342.pdf), e-GP and the Digital Government Development Agency (DGA) all give 76,600,000. For **114**, [August row 11](https://excise.go.th/cs/groups/public/documents/document/dwnt/njcz/~edisp/uatucm673961.xlsx) and the [notice](https://excise.go.th/cs/groups/public/documents/document/dwnt/njyx/~edisp/uatucm661567.pdf) agree with the portal at 85,500,000. The reference price on the [pricing form](./v15.30/order_chain29.csv) is 85,803,100.

Across the seven tables, 20 rows have a matching label and the same readable offer. One has the malformed entry above. The remaining row, the first portal offer for order 81, has no matching workbook label under this rule. We leave it unlinked. A shared price alone cannot resolve the label.

**Order 76 shows why the two price fields matter.** The selected bidder submitted 14,659,000. The [March workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653767.xlsx) repeats that offer in I8. The portal gives an agreement of 14,650,000, matching DGA. The records leave the reason for the 9,000 difference open.

### Why does order 115 show a quarter of the award?

All nine portal offers match the offers in [August’s workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njcz/~edisp/uatucm673961.xlsx) by label and price. The selected offer appears first in the workbook and fourth on the portal. The [award notice](https://excise.go.th/cs/groups/public/documents/document/dwnt/nju4/~edisp/uatucm658870.pdf#page=1) says the offer of **469,944** earned the highest combined score. It was also the lowest offer. The portal shows 469,944 for both submission and agreement.

The [monthly PDF, p. 3](https://excise.go.th/cs/groups/public/documents/document/dwnt/njcz/~edisp/uatucm673962.pdf#page=3), workbook I12 and DGA give **117,486** for the agreement. Multiplying by four reproduces the award exactly. The difference is 352,458. Could 117,486 represent one scheduled payment?

* The [draft scope, pp. 3–4](https://excise.go.th/cs/groups/public/documents/document/dwnt/njq2/~edisp/uatucm646542.pdf#page=3) allows four months from signature and divides payment equally between work in months 1–2 and 3–4. The scoring weights are 80% technical quality and 20% price.
* The [bid documents, pp. 7–11](https://excise.go.th/excise2017/NEWS/BID_NEWS/AUCTION_NEWS/UATUCM649650#page=7) specify up to 120 days, the same scoring weights and two 50% payments. The first stage covers work within 60 days. The second depends on completion and acceptance.
* At the award price, either half would be **234,972**. Neither stage explains the smaller figure. The signed scope remains unverified. Establishing the actual obligation and payments requires the executed agreement, amendments, acceptance records and disbursements.

### How often do the workbook and DGA agree?

For fiscal year 2569, the [buyer’s monthly index](https://excise.go.th/excise2017/NEWS/BID_NEWS/SKR1/index.htm) provides eleven workbooks. [April has a PDF only](https://excise.go.th/cs/groups/public/documents/document/dwnt/njux/~edisp/uatucm651896.pdf). We found 32 electronic bidding orders in the workbooks and matched **31 of 32** to DGA using the main purchasing unit, contract number and fiscal year. We did not use prices to select matches. [Order 80](./v15.30/matched_orders30.csv) remains unmatched in this comparison.

| Fields compared | Matches among 31 |
| --- | ---: |
| Budget | 31 |
| Agreement date | 28 |
| Agreement amount | 27 |
| Reference price | 21 |
| All four together | 16 |

Four agreement amounts differ. The [nine award notices](./v15.30/award_notes30.csv) include three of those orders. All three notices agree with DGA. The portal comparison above covers the fourth, order 76. The [source index](./v15.30/buyer_files30.csv) lists the workbooks, monthly reports, DGA records and buyer publications with their hashes.

| Order | Workbook agreement | DGA agreement | DGA less workbook |
| --- | ---: | ---: | ---: |
| 76 | 14,659,000 | 14,650,000 | −9,000 |
| [88](https://excise.go.th/cs/groups/public/documents/document/dwnt/njm3/~edisp/uatucm637103.pdf) | 17,770,000 | 28,639,000 | +10,869,000 |
| [94](https://excise.go.th/cs/groups/public/documents/document/dwnt/njm3/~edisp/uatucm637839.pdf) | 9,555,100 | 9,550,000 | −5,100 |
| [103](https://excise.go.th/cs/groups/public/documents/document/dwnt/njq4/~edisp/uatucm648438.pdf) | 2,495,000 | 2,484,000 | −11,000 |

Orders 81 and 88 have different project titles. Yet [March workbook rows 13 and 17](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653767.xlsx) show the same two bidder labels in the same order, the same prices of 17,770,000 and 17,800,000 and the same selected label. The [March PDF, p. 3](https://excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653740.pdf#page=3) repeats these entries. The award notice for the same subject as order 88 names a different seller. The cause of the repetition and the complete offer list for 88 remain unknown.

For order 103 the [June workbook](https://excise.go.th/cs/groups/public/documents/document/dwnt/njcz/~edisp/uatucm673966.xlsx) lists the selected label third. Its offer agrees with the notice. The agreement cell contains the fifth listed price. For order 115 the two agreement fields match each other even though both differ from the notice.

The [net difference](./v15.30/comparison_tests30.csv) is +10,843,900 across the 31 projects and −25,100 without order 88. Neither figure measures loss or savings. We use the DGA project total once. Adding its [contract lines](./v15.30/contract_lines30.csv) would double the amount for 78 and 88. For 88, two lines of 24,343,150 and 4,295,850 together repeat the first line of 28,639,000.

### Does an extra price row mean one more bidder?

We joined [three ACT auction files](./v15.30/filing_sources30.csv) to [document files 347–349](./v15.30/filing_files27.csv) by project number to compare prices with detailed filing and qualification lists. The 2021 archive can include events from other years.

Among 5,542 comparable projects with fully named lists, 1,496 have one more price row than filings. In 1,450 of those, the last price equals the contract and the row has neither a name nor a company key. The seller key occurs exactly once earlier in 1,445 of these cases.

In **268** of those 1,445 cases, the last price falls below every earlier price. For example, auction file 392, records 465–467, gives 16,808,000 and 16,810,000 with distinct keys, then 16,805,874.73 without a key. The first key matches the seller. The last amount matches the contract. The filing and qualification lists each contain two names.

We also checked 45 projects with a blank name on each list. Six have one extra price row with no name or key on the last row. Only three of the six show the seller key once earlier, and none of those three has a last price below all earlier prices. File order supplies no timestamp. Counting price rows alone cannot establish the number of bidders. [Selection and tests](./v15.30/filing_tests30.csv) · [268 examples and 45 paired blanks](./v15.30/filing_evidence30.csv)

For Sa Kaeo and toner, the [opening summaries](./v15.30/opening_floor.csv) give eight and two filings. The [printed offer tables](./v15.30/report_check.csv) show seven prices and one price respectively. The opening minima fall below the printed minima by 71,400 and 2,450. Both cases still need a common reference linking the successful filing receipt, quotation and committee offer record.

### Could the office totals explain the contract differences?

**Udon.** In [August 2026, pp. 1, 5 and 8](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/njcw/~edisp/uatucm670656.pdf#page=1), subtracting the credit for excess draws pending return of 4,500 and net other income of 3,748 from the remittance clearing debit of 1,424,548 leaves **1,416,300**. That equals the [housing bid security](https://www.excise.go.th/cs/groups/พื้นที่อุดรธานี/documents/tendernews/dwnt/nju4/~edisp/uatucm658508.pdf#page=9) and the [September guarantee debit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/njc0/~edisp/uatucm674810.pdf#page=5). The August cash-in-hand debit was only 189.64.

This calculation assumes both subtracted items passed through clearing that month. We chose the test after inspecting the accounts. Of [47 complete Udon comparisons](./v15.30/source_lines30.csv), 35 give zero, four are negative and eight positive. Only August matches the security. The monthly reports cannot identify the instrument or transaction. The housing tender came years after Ban Phue’s reported delivery in September 2022.

**Khorat.** In [November 2019, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408424.pdf#page=5), the office reported an other-fines credit of **323,248.20**. [Page 1](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408424.pdf#page=1) shows debits of 0.02 for cash in hand and 0.03 for remittance clearing. A whole cash receipt of that size could not fit through both accounts that month without netting or corrections.

Suppose every debit from November onward counted toward that single credit. The cumulative clearing debits first reach the amount in August 2020 and cash debits in October 2020. The [50 overlapping periods](./v15.30/posting_tests30.csv) test each credit separately and reuse the same debits. They cannot date collection or establish a deduction.

The [four original questions](./v15.30/followup.csv) remain open. In addition to the two receipt links, contract amounts still differ by 574,613.72 for Ban Phue and 85,926.83 for Bua Yai. Resolving those amounts requires signed changes and project records linking guarantees, fines, settlements and reversals.

## What changed in v15.29 · 28 December 2026

The [previous report](https://probing.you/PGE/v15.29/) tested possible explanations for the Udon guarantee entries and the Bua Yai fine, checked filing order against historical records and compared seven awards with their reference prices.

## Scope and reproduction

In the [wider historical Excise sample](./v15.30/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain twelve new tables. The 181 tables from v15.29 are unchanged. Fields ending in `_satang` use integer satang. Keep all 193 CSVs, the [verification script](./v15.30/check_snapshot.py) and the [hash list](./v15.30/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.30/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.30/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

## Table index

### Portal results and monthly contracts

[offer checks30](./v15.30/offer_checks30.csv) · [offer rows30](./v15.30/offer_rows30.csv) · [award notes30](./v15.30/award_notes30.csv) · [buyer files30](./v15.30/buyer_files30.csv)

[matched orders30](./v15.30/matched_orders30.csv) · [comparison tests30](./v15.30/comparison_tests30.csv) · [contract lines30](./v15.30/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.30/filing_tests30.csv) · [filing evidence30](./v15.30/filing_evidence30.csv) · [filing sources30](./v15.30/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.30/source_lines30.csv) · [posting tests30](./v15.30/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.30/security_sources29.csv) · [security bridge29](./v15.30/security_bridge29.csv) · [guarantee cohorts29](./v15.30/guarantee_cohorts29.csv) · [fine controls29](./v15.30/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.30/filing_tests29.csv) · [filing examples29](./v15.30/filing_examples29.csv) · [filing cells29](./v15.30/filing_cells29.csv) · [document views29](./v15.30/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.30/order_chain29.csv) · [reference totals29](./v15.30/reference_totals29.csv) · [prior orders29](./v15.30/prior_orders29.csv) · [ebid terms29](./v15.30/ebid_terms29.csv)

[tender objects29](./v15.30/tender_objects29.csv) · [buyer files29](./v15.30/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.30/buyer_files28.csv) · [buyer scope28](./v15.30/buyer_scope28.csv) · [service terms28](./v15.30/service_terms28.csv) · [price steps28](./v15.30/price_steps28.csv)

[reference tests28](./v15.30/reference_tests28.csv) · [order review28](./v15.30/order_review28.csv) · [offer rows28](./v15.30/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.30/filing_fields28.csv) · [filing shapes28](./v15.30/filing_shapes28.csv) · [filing tests28](./v15.30/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.30/carryover28.csv) · [fine limits28](./v15.30/fine_limits28.csv) · [later entries28](./v15.30/later_entries28.csv) · [release limits28](./v15.30/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.30/filing_files27.csv) · [filing groups27](./v15.30/filing_groups27.csv) · [filing pairs27](./v15.30/filing_pairs27.csv) · [filing matches27](./v15.30/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.30/price_intervals.csv) · [deduction tests](./v15.30/deduction_tests.csv) · [deduction windows](./v15.30/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.30/basis_sources.csv) · [service basis](./v15.30/service_basis.csv) · [selection months](./v15.30/selection_months.csv) · [selection rows](./v15.30/selection_rows.csv)

[selection checks](./v15.30/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.30/filing_controls26.csv) · [filing views](./v15.30/filing_views.csv) · [filing alignment](./v15.30/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.30/posting_limits.csv) · [posting offsets](./v15.30/posting_offsets.csv) · [posting windows](./v15.30/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.30/monthly_crosswalk.csv) · [monthly pool](./v15.30/monthly_pool.csv) · [order sources](./v15.30/order_sources.csv) · [project checks](./v15.30/project_checks.csv)

[candidate checks](./v15.30/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.30/filing_replay.csv) · [filing bounds](./v15.30/filing_bounds.csv) · [filing sources](./v15.30/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.30/clearing_inputs.csv) · [clearing flows](./v15.30/clearing_flows.csv) · [paired balances](./v15.30/paired_balances.csv) · [paired paths](./v15.30/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.30/award_rows.csv) · [document times](./v15.30/document_times.csv) · [link review](./v15.30/link_review.csv) · [archive checks](./v15.30/archive_checks.csv)

[date audit](./v15.30/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.30/opening_floor.csv) · [mask tests](./v15.30/mask_tests.csv) · [mask cases](./v15.30/mask_cases.csv) · [filing guides](./v15.30/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.30/line_tests.csv) · [line matches](./v15.30/line_matches.csv) · [opening tests](./v15.30/opening_tests.csv) · [opening matches](./v15.30/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.30/date_checks.csv) · [outage index](./v15.30/outage_index.csv) · [source clocks](./v15.30/source_clocks.csv) · [package clocks](./v15.30/package_clocks.csv)

[transition sources](./v15.30/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.30/instruments.csv) · [excise notices](./v15.30/excise_notices.csv) · [calendar windows](./v15.30/calendar_windows.csv) · [event routes](./v15.30/event_routes.csv)

[comparison sets](./v15.30/comparison_sets.csv) · [goods manual](./v15.30/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.30/benchmark.csv) · [verified](./v15.30/verified.csv) · [recovery](./v15.30/recovery.csv) · [bids](./v15.30/bids.csv)

[gaps](./v15.30/gaps.csv) · [conflicts](./v15.30/conflicts.csv) · [context](./v15.30/context.csv) · [registers](./v15.30/registers.csv)

[annual](./v15.30/annual.csv) · [agreements](./v15.30/agreements.csv) · [followup](./v15.30/followup.csv) · [field audit](./v15.30/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.30/overlap_inputs.csv) · [overlap checks](./v15.30/overlap_checks.csv) · [overlap stress](./v15.30/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.30/report_check.csv) · [row checks](./v15.30/row_checks.csv) · [row order](./v15.30/row_order.csv) · [collector checks](./v15.30/collector_checks.csv)

[position checks](./v15.30/position_checks.csv) · [hidden prices](./v15.30/hidden_prices.csv) · [filing controls](./v15.30/filing_controls.csv) · [archived roles](./v15.30/archived_roles.csv)

[archived slots](./v15.30/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.30/source_files.csv) · [source parts](./v15.30/source_parts.csv) · [archive coverage](./v15.30/archive_coverage.csv) · [source checks](./v15.30/source_checks.csv)

[document checks](./v15.30/document_checks.csv) · [attachment checks](./v15.30/attachment_checks.csv) · [search refresh](./v15.30/search_refresh.csv) · [case refresh](./v15.30/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.30/service_contracts.csv) · [service returns](./v15.30/service_returns.csv) · [service sample](./v15.30/service_sample.csv) · [annual lines](./v15.30/annual_lines.csv)

[annual parts](./v15.30/annual_parts.csv) · [agency scan](./v15.30/agency_scan.csv) · [agency parts](./v15.30/agency_parts.csv) · [fiscal review](./v15.30/fiscal_review.csv)

[construction files](./v15.30/construction_files.csv) · [cost bids](./v15.30/cost_bids.csv) · [contract fields](./v15.30/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.30/buyer_review.csv) · [buyer pairs](./v15.30/buyer_pairs.csv) · [buyer sources](./v15.30/buyer_sources.csv) · [selection log](./v15.30/selection_log.csv)

[selection controls](./v15.30/selection_controls.csv) · [pair candidates](./v15.30/pair_candidates.csv) · [key checks](./v15.30/key_checks.csv) · [year window](./v15.30/year_window.csv)

[window controls](./v15.30/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.30/date_fields.csv) · [date pairs](./v15.30/date_pairs.csv) · [date rules](./v15.30/date_rules.csv) · [form timing](./v15.30/form_timing.csv)

[legal forms](./v15.30/legal_forms.csv) · [display groups](./v15.30/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.30/monthly_reading.csv) · [schedule index](./v15.30/schedule_index.csv) · [progress](./v15.30/progress.csv) · [drafts](./v15.30/drafts.csv)

[stage check](./v15.30/stage_check.csv) · [stage inputs](./v15.30/stage_inputs.csv) · [stage blocks](./v15.30/stage_blocks.csv) · [stage order](./v15.30/stage_order.csv)

[direction checks](./v15.30/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.30/survey_lines.csv) · [price models](./v15.30/price_models.csv) · [estimate lines](./v15.30/estimate_lines.csv) · [quantity tests](./v15.30/quantity_tests.csv)

[whole fits](./v15.30/whole_fits.csv) · [nearby](./v15.30/nearby.csv) · [k rules](./v15.30/k_rules.csv) · [k months](./v15.30/k_months.csv)

[k ranges](./v15.30/k_ranges.csv) · [candidate prices](./v15.30/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.30/office_periods.csv) · [office refresh](./v15.30/office_refresh.csv) · [office trace](./v15.30/office_trace.csv) · [office choices](./v15.30/office_choices.csv)

[office stocks](./v15.30/office_stocks.csv) · [account checks](./v15.30/account_checks.csv) · [offset limits](./v15.30/offset_limits.csv) · [opening pairs](./v15.30/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.30/stock_paths.csv) · [credit share](./v15.30/credit_share.csv) · [boundary tests](./v15.30/boundary_tests.csv) · [boundary paths](./v15.30/boundary_paths.csv)

[timing checks](./v15.30/timing_checks.csv) · [amount stocks](./v15.30/amount_stocks.csv) · [amount timing](./v15.30/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.30/amount_replay.csv) · [amount bounds](./v15.30/amount_bounds.csv) · [amount relaxation](./v15.30/amount_relaxation.csv) · [amount omissions](./v15.30/amount_omissions.csv)

[amount subsets](./v15.30/amount_subsets.csv) · [amount choices](./v15.30/amount_choices.csv) · [amount witnesses](./v15.30/amount_witnesses.csv)
