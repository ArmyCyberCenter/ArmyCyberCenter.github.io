# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.38/) · [Compare price fields](https://probing.you/PGE/v15.38/#review38) · [Switch agreement source](https://probing.you/PGE/v15.38/#accounts38) · [Trace the submission](https://probing.you/PGE/v15.38/#records38)

## What changed in v15.38 · 29 December 2026

**A comparison in Prachin Buri separates the selected supplier’s offer from the printed agreement amount.** That distinction does not resolve Bua Yai or Ban Phue. In both projects the DGA amount falls between the other two fields. All amounts here are in baht.

[![Three comparisons between the selected offer, the DGA agreement and the printed summary. Only one matches the offer.](./coverage.svg)](https://probing.you/PGE/v15.38/#review38)

### Which price is which?

| Project | Selected offer | DGA agreement | ACT agreement | Printed summary | DGA less print |
| --- | ---: | ---: | ---: | ---: | ---: |
| Bua Yai | 10,136,000 | 9,881,330 | 9,881,330 | 9,795,403.17 | 85,926.83 |
| Ban Phue | 14,195,000 | 14,165,499.65 | 14,165,499.65 | 13,590,885.93 | 574,613.72 |
| Prachin Buri, comparison | 15,950,000 | 15,950,000 | 14,648,873.75 | 14,648,873.75 | 1,301,126.25 |

For the Prachin Buri comparison the DGA project detail agrees with the selected party’s quotation. The ACT contract entry agrees with the archived contract field. Both fields are visible in the twelfth attachment of the ACT document index. Count from one. Filter the source table by the identifier for Prachin Buri shown in the price table. The project identifier is in the index link. The attachment digest in the [source table](./v15.38/contract_sources38.csv) identifies the linked file separately.

The record check used the supplier key, contract reference, control number where available and signing date. The ACT timestamp is March 25 at 17:00 UTC, corresponding to March 26, 2018 in Bangkok. The printed date is March 26. All five quotation lines were aligned before comparing the contract party’s key. The [first position](./v15.38/offer_check38.csv) is a document position, not a price rank. Private identifiers are omitted. A public locator may lead back to the source record.

DGA reports work in progress while ACT and the archived summary indicate delivery complete. The snapshots cannot date a price change, establish payment or show which source was updated first. Related publications may share underlying data.

* **Bua Yai** has a difference of 254,670 between the selected offer and DGA. The separate 85,926.83 difference between DGA and the print still needs the signed instruments, deposit voucher and asset reference.
* **Ban Phue** has a difference of 29,500.35 between the selected offer and DGA. The 574,613.72 gap to the print remains open. Compare original and amended agreements, dated commitments and actual transfer postings.
* **Scope.** The Prachin Buri comparison is a separate observation outside the two target contracts. It is reported independently. In the [eight-record table](./v15.38/contract_prices38.csv), quotation and print comparisons cover five records only. Blank cells identify rows outside that comparison. They do not establish that an offer never existed.

### How much do the five comparisons depend on the source?

The seven and five underlying lines in the [earlier](https://www.bb.go.th/download.php?id=9851#page=92) and [later](https://www.bb.go.th/download.php?id=15738#page=113) revised office sections were checked again. For each of the five locations in the later section, add its two annual allocations once. Exact agreement occurs in **four of five** DGA records and **three of five** ACT records. Prachin Buri accounts for the difference. Phimai differs from the planned total in both.

The budget pages do not give an e-GP project number. The Pong Nam Ron subdistrict changes between volumes. For Prachin Buri the books identify Mai Khet and DGA identifies Ban Phra. Setting both locations aside gives **two of three** in each service. These [descriptive checks](./v15.38/revised_checks38.csv) test the effect of retaining uncertain location matches. They do not select the correct contract source. Bua Yai and Ban Phue are outside that five-item comparison.

### Which documents could establish a filing?

**Sa Kaeo.** The [tender, pp. 3–5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=3) separates registration evidence from quantities and prices. The system generates the two document lists. The buyer guide’s page 104 shows three document entries sharing one filename. Two positive checks accompany entries reporting no data. This is a training example. Neither a checkmark nor a filename establishes who submitted the unmatched offer. The September 2019 filing predates the later linked-data option. Eight submissions and seven visible prices leave a 71,400 difference between minima.

**Toner.** The [terms, pp. 3–5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492335.pdf#page=3) mention company documents. [Committee circular 114](https://www.dgr.go.th/law/th/newsAll/368/8699) allowed use of linked registry data starting February 14, 2022. The May 10, 2023 filing followed that change. The example distinguishes the registration date, a name-change note and the lookup timestamp. Access to a route cannot show whether a bidder or reviewer used it. Two submissions and one displayed price leave a 2,450 difference between minima.

For each filing, the decisive evidence is a confirmed receipt, its quotation and the related committee disposition. Check both document parts and any registry snapshot used at that time. The [source index](./v15.38/filing_sources38.csv) gives document locators and digests. Two portal links are directories. The circular digest covers the PDF after the leading response bytes. The [fourteen tests](./v15.38/filing_tests38.csv) state the limits.

All [31 earlier source records](./v15.38/case_watch38.csv) matched previously stored digests. All [four historical questions](./v15.38/followup.csv) remain open. These comparisons do not establish loss, coordination or misconduct.

## What changed in v15.37 · 29 December 2026

The [previous report](https://probing.you/PGE/v15.37/) compared revised budget volumes with proposed transfers. It separated shareholder approval, registration and award dates. The new evidence extends these comparisons without replacing the earlier tables.

## Scope and reproduction

In the [wider historical Excise sample](./v15.38/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain nine new tables. The 275 tables from v15.37 are unchanged. Fields ending in `_satang` use integer satang. Keep all 284 CSVs, the [verification script](./v15.38/check_snapshot.py) and the [hash list](./v15.38/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.38/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.38/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Agreement sources and price fields

[contract sources38](./v15.38/contract_sources38.csv) · [contract prices38](./v15.38/contract_prices38.csv) · [offer check38](./v15.38/offer_check38.csv)

### Annual comparisons and disclosure limits

[revised checks38](./v15.38/revised_checks38.csv) · [bridge checks38](./v15.38/bridge_checks38.csv) · [case watch38](./v15.38/case_watch38.csv)

### Documents and linked data

[filing sources38](./v15.38/filing_sources38.csv) · [filing evidence38](./v15.38/filing_evidence38.csv) · [filing tests38](./v15.38/filing_tests38.csv)

### Budget editions and coverage

[book sources37](./v15.38/book_sources37.csv) · [book lines37](./v15.38/book_lines37.csv) · [book checks37](./v15.38/book_checks37.csv)

### Transfers, amounts and repeat checks

[budget paths37](./v15.38/budget_paths37.csv) · [price checks37](./v15.38/price_checks37.csv) · [case watch37](./v15.38/case_watch37.csv)

### Filing records and source limits

[filing sources37](./v15.38/filing_sources37.csv) · [filing evidence37](./v15.38/filing_evidence37.csv) · [filing tests37](./v15.38/filing_tests37.csv)

### Budget transfer and source levels

[finance sources36](./v15.38/finance_sources36.csv) · [transfer items36](./v15.38/transfer_items36.csv) · [transfer checks36](./v15.38/transfer_checks36.csv)

### Two annual readings and funding tests

[deposits36](./v15.38/deposits36.csv) · [funding tests36](./v15.38/funding_tests36.csv) · [case watch36](./v15.38/case_watch36.csv)

### Earlier filing guidance and monthly reports

[filing sources36](./v15.38/filing_sources36.csv) · [filing evidence36](./v15.38/filing_evidence36.csv) · [filing tests36](./v15.38/filing_tests36.csv)

### Provincial plans and agreement amounts

[plan sources35](./v15.38/plan_sources35.csv) · [plan lines35](./v15.38/plan_lines35.csv) · [plan totals35](./v15.38/plan_totals35.csv) · [plan bridge35](./v15.38/plan_bridge35.csv)

### Filing evidence and administrative alternatives

[filing guides35](./v15.38/filing_guides35.csv) · [filing events35](./v15.38/filing_events35.csv) · [filing tests35](./v15.38/filing_tests35.csv)

### References and repeat observations

[price fields35](./v15.38/price_fields35.csv) · [case watch35](./v15.38/case_watch35.csv)

### Khorat asset transfers and timing

[korat sources34](./v15.38/korat_sources34.csv) · [korat assets34](./v15.38/korat_assets34.csv) · [korat months34](./v15.38/korat_months34.csv) · [korat transfer34](./v15.38/korat_transfer34.csv)

[korat splits34](./v15.38/korat_splits34.csv) · [korat timing34](./v15.38/korat_timing34.csv) · [korat delays34](./v15.38/korat_delays34.csv)

### Udon depreciation and baseline comparisons

[amount depreciation34](./v15.38/amount_depreciation34.csv) · [amount sources34](./v15.38/amount_sources34.csv) · [amount timing34](./v15.38/amount_timing34.csv)

### Registration dates and case coverage

[filing cases34](./v15.38/filing_cases34.csv) · [filing examples34](./v15.38/filing_examples34.csv) · [filing counts34](./v15.38/filing_counts34.csv) · [filing sources34](./v15.38/filing_sources34.csv)

[case watch34](./v15.38/case_watch34.csv)

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.38/korat_services33.csv) · [service sets33](./v15.38/service_sets33.csv) · [joint sets33](./v15.38/joint_sets33.csv) · [korat groups33](./v15.38/korat_groups33.csv)

[korat contracts33](./v15.38/korat_contracts33.csv) · [korat sources33](./v15.38/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.38/amount_contracts33.csv) · [amount assets33](./v15.38/amount_assets33.csv) · [amount sources33](./v15.38/amount_sources33.csv) · [amount tests33](./v15.38/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.38/filing_sources33.csv) · [filing forms33](./v15.38/filing_forms33.csv) · [filing lookup33](./v15.38/filing_lookup33.csv) · [filing controls33](./v15.38/filing_controls33.csv)

[case sources33](./v15.38/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.38/amount_sources32.csv) · [amount contracts32](./v15.38/amount_contracts32.csv) · [amount ledger32](./v15.38/amount_ledger32.csv) · [amount tests32](./v15.38/amount_tests32.csv)

[equipment sets32](./v15.38/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.38/filing_panels32.csv) · [filing repeats32](./v15.38/filing_repeats32.csv) · [filing groups32](./v15.38/filing_groups32.csv) · [filing sources32](./v15.38/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.38/order_links32.csv) · [method counts32](./v15.38/method_counts32.csv) · [buyer sources32](./v15.38/buyer_sources32.csv) · [offer rows32](./v15.38/offer_rows32.csv)

[portal lines32](./v15.38/portal_lines32.csv) · [portal files32](./v15.38/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.38/calendar31.csv) · [sheets31](./v15.38/sheets31.csv) · [repeats31](./v15.38/repeats31.csv) · [april31](./v15.38/april31.csv)

[monthly sources31](./v15.38/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.38/filing_types31.csv) · [filing links31](./v15.38/filing_links31.csv) · [filing sources31](./v15.38/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.38/amount_sources31.csv) · [amount tests31](./v15.38/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.38/offer_checks30.csv) · [offer rows30](./v15.38/offer_rows30.csv) · [award notes30](./v15.38/award_notes30.csv) · [buyer files30](./v15.38/buyer_files30.csv)

[matched orders30](./v15.38/matched_orders30.csv) · [comparison tests30](./v15.38/comparison_tests30.csv) · [contract lines30](./v15.38/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.38/filing_tests30.csv) · [filing evidence30](./v15.38/filing_evidence30.csv) · [filing sources30](./v15.38/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.38/source_lines30.csv) · [posting tests30](./v15.38/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.38/security_sources29.csv) · [security bridge29](./v15.38/security_bridge29.csv) · [guarantee cohorts29](./v15.38/guarantee_cohorts29.csv) · [fine controls29](./v15.38/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.38/filing_tests29.csv) · [filing examples29](./v15.38/filing_examples29.csv) · [filing cells29](./v15.38/filing_cells29.csv) · [document views29](./v15.38/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.38/order_chain29.csv) · [reference totals29](./v15.38/reference_totals29.csv) · [prior orders29](./v15.38/prior_orders29.csv) · [ebid terms29](./v15.38/ebid_terms29.csv)

[tender objects29](./v15.38/tender_objects29.csv) · [buyer files29](./v15.38/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.38/buyer_files28.csv) · [buyer scope28](./v15.38/buyer_scope28.csv) · [service terms28](./v15.38/service_terms28.csv) · [price steps28](./v15.38/price_steps28.csv)

[reference tests28](./v15.38/reference_tests28.csv) · [order review28](./v15.38/order_review28.csv) · [offer rows28](./v15.38/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.38/filing_fields28.csv) · [filing shapes28](./v15.38/filing_shapes28.csv) · [filing tests28](./v15.38/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.38/carryover28.csv) · [fine limits28](./v15.38/fine_limits28.csv) · [later entries28](./v15.38/later_entries28.csv) · [release limits28](./v15.38/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.38/filing_files27.csv) · [filing groups27](./v15.38/filing_groups27.csv) · [filing pairs27](./v15.38/filing_pairs27.csv) · [filing matches27](./v15.38/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.38/price_intervals.csv) · [deduction tests](./v15.38/deduction_tests.csv) · [deduction windows](./v15.38/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.38/basis_sources.csv) · [service basis](./v15.38/service_basis.csv) · [selection months](./v15.38/selection_months.csv) · [selection rows](./v15.38/selection_rows.csv)

[selection checks](./v15.38/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.38/filing_controls26.csv) · [filing views](./v15.38/filing_views.csv) · [filing alignment](./v15.38/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.38/posting_limits.csv) · [posting offsets](./v15.38/posting_offsets.csv) · [posting windows](./v15.38/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.38/monthly_crosswalk.csv) · [monthly pool](./v15.38/monthly_pool.csv) · [order sources](./v15.38/order_sources.csv) · [project checks](./v15.38/project_checks.csv)

[candidate checks](./v15.38/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.38/filing_replay.csv) · [filing bounds](./v15.38/filing_bounds.csv) · [filing sources](./v15.38/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.38/clearing_inputs.csv) · [clearing flows](./v15.38/clearing_flows.csv) · [paired balances](./v15.38/paired_balances.csv) · [paired paths](./v15.38/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.38/award_rows.csv) · [document times](./v15.38/document_times.csv) · [link review](./v15.38/link_review.csv) · [archive checks](./v15.38/archive_checks.csv)

[date audit](./v15.38/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.38/opening_floor.csv) · [mask tests](./v15.38/mask_tests.csv) · [mask cases](./v15.38/mask_cases.csv) · [filing guides](./v15.38/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.38/line_tests.csv) · [line matches](./v15.38/line_matches.csv) · [opening tests](./v15.38/opening_tests.csv) · [opening matches](./v15.38/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.38/date_checks.csv) · [outage index](./v15.38/outage_index.csv) · [source clocks](./v15.38/source_clocks.csv) · [package clocks](./v15.38/package_clocks.csv)

[transition sources](./v15.38/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.38/instruments.csv) · [excise notices](./v15.38/excise_notices.csv) · [calendar windows](./v15.38/calendar_windows.csv) · [event routes](./v15.38/event_routes.csv)

[comparison sets](./v15.38/comparison_sets.csv) · [goods manual](./v15.38/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.38/benchmark.csv) · [verified](./v15.38/verified.csv) · [recovery](./v15.38/recovery.csv) · [bids](./v15.38/bids.csv)

[gaps](./v15.38/gaps.csv) · [conflicts](./v15.38/conflicts.csv) · [context](./v15.38/context.csv) · [registers](./v15.38/registers.csv)

[annual](./v15.38/annual.csv) · [agreements](./v15.38/agreements.csv) · [followup](./v15.38/followup.csv) · [field audit](./v15.38/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.38/overlap_inputs.csv) · [overlap checks](./v15.38/overlap_checks.csv) · [overlap stress](./v15.38/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.38/report_check.csv) · [row checks](./v15.38/row_checks.csv) · [row order](./v15.38/row_order.csv) · [collector checks](./v15.38/collector_checks.csv)

[position checks](./v15.38/position_checks.csv) · [hidden prices](./v15.38/hidden_prices.csv) · [filing controls](./v15.38/filing_controls.csv) · [archived roles](./v15.38/archived_roles.csv)

[archived slots](./v15.38/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.38/source_files.csv) · [source parts](./v15.38/source_parts.csv) · [archive coverage](./v15.38/archive_coverage.csv) · [source checks](./v15.38/source_checks.csv)

[document checks](./v15.38/document_checks.csv) · [attachment checks](./v15.38/attachment_checks.csv) · [search refresh](./v15.38/search_refresh.csv) · [case refresh](./v15.38/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.38/service_contracts.csv) · [service returns](./v15.38/service_returns.csv) · [service sample](./v15.38/service_sample.csv) · [annual lines](./v15.38/annual_lines.csv)

[annual parts](./v15.38/annual_parts.csv) · [agency scan](./v15.38/agency_scan.csv) · [agency parts](./v15.38/agency_parts.csv) · [fiscal review](./v15.38/fiscal_review.csv)

[construction files](./v15.38/construction_files.csv) · [cost bids](./v15.38/cost_bids.csv) · [contract fields](./v15.38/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.38/buyer_review.csv) · [buyer pairs](./v15.38/buyer_pairs.csv) · [buyer sources](./v15.38/buyer_sources.csv) · [selection log](./v15.38/selection_log.csv)

[selection controls](./v15.38/selection_controls.csv) · [pair candidates](./v15.38/pair_candidates.csv) · [key checks](./v15.38/key_checks.csv) · [year window](./v15.38/year_window.csv)

[window controls](./v15.38/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.38/date_fields.csv) · [date pairs](./v15.38/date_pairs.csv) · [date rules](./v15.38/date_rules.csv) · [form timing](./v15.38/form_timing.csv)

[legal forms](./v15.38/legal_forms.csv) · [display groups](./v15.38/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.38/monthly_reading.csv) · [schedule index](./v15.38/schedule_index.csv) · [progress](./v15.38/progress.csv) · [drafts](./v15.38/drafts.csv)

[stage check](./v15.38/stage_check.csv) · [stage inputs](./v15.38/stage_inputs.csv) · [stage blocks](./v15.38/stage_blocks.csv) · [stage order](./v15.38/stage_order.csv)

[direction checks](./v15.38/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.38/survey_lines.csv) · [price models](./v15.38/price_models.csv) · [estimate lines](./v15.38/estimate_lines.csv) · [quantity tests](./v15.38/quantity_tests.csv)

[whole fits](./v15.38/whole_fits.csv) · [nearby](./v15.38/nearby.csv) · [k rules](./v15.38/k_rules.csv) · [k months](./v15.38/k_months.csv)

[k ranges](./v15.38/k_ranges.csv) · [candidate prices](./v15.38/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.38/office_periods.csv) · [office refresh](./v15.38/office_refresh.csv) · [office trace](./v15.38/office_trace.csv) · [office choices](./v15.38/office_choices.csv)

[office stocks](./v15.38/office_stocks.csv) · [account checks](./v15.38/account_checks.csv) · [offset limits](./v15.38/offset_limits.csv) · [opening pairs](./v15.38/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.38/stock_paths.csv) · [credit share](./v15.38/credit_share.csv) · [boundary tests](./v15.38/boundary_tests.csv) · [boundary paths](./v15.38/boundary_paths.csv)

[timing checks](./v15.38/timing_checks.csv) · [amount stocks](./v15.38/amount_stocks.csv) · [amount timing](./v15.38/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.38/amount_replay.csv) · [amount bounds](./v15.38/amount_bounds.csv) · [amount relaxation](./v15.38/amount_relaxation.csv) · [amount omissions](./v15.38/amount_omissions.csv)

[amount subsets](./v15.38/amount_subsets.csv) · [amount choices](./v15.38/amount_choices.csv) · [amount witnesses](./v15.38/amount_witnesses.csv)
