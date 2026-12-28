# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.24/) · [Test a missing offer](https://probing.you/PGE/v15.24/#review24) · [Compare office accounts](https://probing.you/PGE/v15.24/#ledger24) · [Check document dates](https://probing.you/PGE/v15.24/#archive24)

## What changed in v15.24 · 28 December 2026

**Can a price identify a missing offer?** In two Thai Excise Department purchases the opening minimum equals the award amount. Both minima fall below every offer still visible in the contract report. Under a precise limit on price changes, that tells us which price is missing. The filing behind each missing row remains unverified.

Two construction totals also remain unresolved. For Bua Yai, the result depends on one December ledger entry. For Ban Phue, it depends on whether a stage can span two reporting periods. A separate review checks what the dates on archived documents tell us about publication.

Amounts in Thai baht. One baht equals 100 satang.

### How much could a visible price have changed?

Compare the [preliminary opening summaries](./v15.24/opening_floor.csv) in Thailand’s electronic procurement system (e-GP) with the [printed contract reports](./v15.24/report_check.csv). Use page one of each preliminary summary. In [public e-GP](https://process5.gprocurement.go.th/egp-agpc01-web/announcement), use the project identifiers in the table and procurement years 2563 for Sa Kaeo and 2566 for toner.

| Purchase | Filings | Visible prices | Opening minimum | Lowest visible price | Gap |
| --- | ---: | ---: | ---: | ---: | ---: |
| Sa Kaeo repairs | 8 | 7 | 1,476,600.00 | 1,548,000.00 | 71,400.00 |
| Toner | 2 | 1 | 15,728,800.00 | 15,731,250.00 | 2,450.00 |

Assume each visible price comes from a different opening offer and only one offer is missing. If every increase was **strictly smaller than the gap**, all the visible offers started above the minimum. The omitted offer must then have been the minimum.

Take toner. Even if the visible price rose by 2,449.99, it started at least one satang above the minimum. Allow a rise of 2,450.00 and the visible offer itself could have started at the minimum, with the missing offer one satang higher. This example tests the price information alone. It supplies no evidence that a price changed.

The [Sa Kaeo award](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyx/~edisp/uatucm361057.pdf) names the low bidder and gives the offer. The [toner award](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndk3/~edisp/uatucm497367.pdf) gives a winner and a total without a separate original quotation. Neither connects the date-only filing row to a specific offer.

### What happens if any row can disappear?

In 93 complete single-lot electronic bids, each with at least two priced filings and as many passes as filings, remove each price in turn. That gives [341 omissions](./v15.24/mask_tests.csv). Use the selection mark only to check the result. The complete table’s minimum stands in for the opening minimum in these comparisons. Only the two purchases above have separately rechecked opening summaries here.

[![Of 341 omissions in 93 projects, 106 match the agreement test and 84 match both conditions.](./coverage.svg)](https://probing.you/PGE/v15.24/#review24)

| Condition after removing a price | Matches | Selected offer removed | Other offer removed |
| --- | ---: | ---: | ---: |
| Agreement below every remaining price | 106 | 91 | 15 |
| Original minimum below every remaining price | 93 | 91 | 2 |
| Agreement equals that minimum and falls below every remaining price | 84 | 84 | 0 |

All 15 agreement matches involving an unselected offer come from seven service projects where the agreement was already below **every** offer. Removing any row works. The [nine exceptions](./v15.24/mask_cases.csv) also include two projects where the selected offer exceeded the minimum. One was the only complete works comparison from the Sa Kaeo buying unit. Removing its first filing hides the minimum, while the fourth filing was selected.

Restrict the exercise to hiding just the first filing in each project. The agreement test accepts 53 of 93 omissions, including three unselected offers. The combined test accepts 46, all selected. Filing positions follow the register. The price table can list offers in a different order.

The combined test keeps only projects where the agreement equals the unique minimum. Its 84 matches depend on that restriction. Larger tables contribute more omissions. These counts cannot estimate the probability that a particular filing belongs to the winner.

**What would settle it?** Look for a reference connecting a successful filing, its submitted quotation and the committee’s list of all offers. A quotation number can appear in a preview. The [supplier guides](./v15.24/filing_guides.csv) show a blank number in an earlier preview and a number before confirmation in March 2023. The April joint-venture guide reuses the same two illustrations of preview and success. The two official catalogue links identify the editions by PDF digest and page. A manual cannot identify the software running on a particular filing day.

### Which ledger entry distinguishes the Bua Yai amounts?

The [Khorat office accounts](./v15.24/office_periods.csv) lack project identifiers. Assume that the relevant changes belong entirely to Bua Yai and Phimai. Compare [37 earlier ways](./v15.24/stock_paths.csv) of dividing those changes with 286 debit or credit columns observed every month from October 2018 through September 2019.

Only **one of 10,582 comparisons** matches every month. The structures clearing debits total 6,840,530.00. Adding the model’s October 2019 increase of 2,954,873.17 gives the printed Bua Yai total of **9,795,403.17**. Three [tests of that result](./v15.24/line_tests.csv) show its limits.

* Omit just the [December 2018 comparison, cell H62](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzm3/~edisp/uatucm337156.xls). Eleven allocations fit, allowing 41,018,901 totals from 9,639,884.17 to 10,050,073.17 at one-satang intervals. This omits one comparison while keeping the monthly balances in the model. Omitting any other single month leaves one total.
* Require the Digital Government Development Agency (DGA) figure of **9,881,330.00**. The closest allocation needs 844,856.83 in December against a debit of 758,930.00. That one month accounts for the entire 85,926.83 difference.
* Require the same column to match through October 2019. None of 274 complete columns fits. Structures clearing records 5,995,673.17 on each side that month. Those entries alone cannot identify a reversal.

For Phimai, no unadjusted column fits the first twelve months. Allow one credit to be subtracted in its own month. The [closest matches](./v15.24/line_matches.csv) give four possible Bua Yai totals. Only the December subtraction of 648,800.00 also fits the unadjusted Bua Yai column. Both tests divide the same office balance, so they cannot independently confirm each other.

### Can one Ban Phue stage span August?

The Ban Phue figures are **14,165,499.65** in DGA and **13,590,885.93** in the printed report. The model already uses the closing balance that gives the printed figure. The question is whether an earlier subtotal could equal the DGA figure.

Assume that the [August 2021 debit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndmy/~edisp/uatucm432335.htm) of 1,250,999.69 is net of 10% retention. The [October opening balances](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndm1/~edisp/uatucm435830.htm) imply a total net of 2,273,039.69. The remainder is 1,022,040.00. The [listed September file](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndm0/~edisp/uatucm434106.pdf) identifies another office, so that remainder cannot be assigned to September from this evidence.

Start with [16 schedules](./v15.24/boundary_paths.csv) and count reduced individual stages. Keep the last stage last. The [opening tests](./v15.24/opening_tests.csv) change one assumption at a time.

| Rule | Schedules that fit | Of those, DGA total after the opening group |
| --- | ---: | ---: |
| Whole stages, at most two reduced | 8 | 8 |
| Whole stages, at most three reduced | 12 | 8 |
| Allow one split across August, at most two reduced | 16 | 12 |

With a 22% opening group, carrying as little as **29,500.35 gross** across the boundary permits a subtotal of 13,597,699.65. The [stage allocations](./v15.24/opening_matches.csv) give examples. The split is hypothetical. Both construction questions need dated signed changes and project records tying acceptance to journal entries, retentions, reversals and settlement.

### Can a file date establish when an award appeared?

The [Excise award index](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/index.htm) listed 65 links for 29–30 September in 2025 and 2026. Two links in 2025 led to the same PDF. The dates read from all [64 distinct PDFs](./v15.24/outage_index.csv) match the index days. Compare each printed day with the server’s `Last-Modified` day in Bangkok.

| Index dates | Links | Files | Same day | Later | Largest gap in days |
| --- | ---: | ---: | ---: | ---: | ---: |
| 29–30 September 2025 | 53 | 52 | 46 | 6 | 45 |
| 29–30 September 2026 | 12 | 12 | 12 | 0 | 0 |

For one document dated 30 September 2025 the server reports 14 November. The header cannot tell us when the public first saw it. In a [separate set of 13 previously selected documents](./v15.24/source_clocks.csv), ten dates match and three headers fall one day later. The [date summary](./v15.24/date_checks.csv) keeps that set separate as `other13`.

Two [circulars](./v15.24/transition_sources.csv) clarify the timeline.

* **ว 656, pages 1–2.** During the e-GP outage on 29–30 September 2025, the guidance allowed Ministry of Finance agencies to handle invitations and offers directly for selection and specific procurement. It set 15 October 2025 as the deadline to send bidders’ files for later system entry. The dates cannot establish whether any purchase used that route or explain the six later headers.
* **ว 298, pages 1–2.** The introduction dates the Ministry of Finance electronic appeals pilot to 1 December 2025. The expansion began on 5 May 2026. The table records the expansion date.

For **Excise electronic bid 35 of fiscal year 2569**, storage records place the creation of [three ACT archive files](./v15.24/package_clocks.csv) less than two seconds apart on 29 September 2026, Bangkok time. The draft and invitation contain the same terms-of-reference attachment. Their tender PDFs have different hashes and creation dates of 21 and 29 September. The storage times establish neither the upload channel nor the time of publication in e-GP.

**All four [cases](./v15.24/followup.csv) remain open.** Price comparisons, office balances and file dates alone cannot establish coordinated conduct, payment or loss.

## What changed in v15.23 · 28 December 2026

The [full archived v15.23 report](https://probing.you/PGE/v15.23/) tracks filing and appeal procedures separately across 1 October 2026. A consultation date can matter for appeals even when a later invitation governs filing. The report also compares offer validity with delivery periods, tests omissions of selected offers and examines alternative allocations of office balances.

Across the historical Excise sample, 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. The labels indicate name matches. A shared list leaves completeness and conduct unresolved.

## Reproduce the checks

Keep the 118 CSVs, [verification script](./v15.24/check_snapshot.py) and [hash list](./v15.24/SHA256SUMS.txt) together in the version folder. Use Python 3.10 or later. The first command checks the public tables offline. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

The 105 tables from v15.23 are unchanged. The 13 additions cover filings, office accounts and document dates. Fields ending in `_satang` use integer satang. Recomputing the results checks consistency with the recorded inputs. Checking the underlying readings requires the original documents.

For optional checks on local copies of the source files, run these commands from the same folder.

* Put the 20 files listed in the [ACT file index](./v15.24/source_files.csv) in a folder named `ACT`. Run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Put the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in a folder named `FY2566` with the names in the [annual file index](./v15.24/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

Both checks compare file hashes before reading the records. Their scope is limited to those files.

## Table index

### Opening prices, omissions and supplier guides

[opening floor](./v15.24/opening_floor.csv) · [mask tests](./v15.24/mask_tests.csv) · [mask cases](./v15.24/mask_cases.csv) · [filing guides](./v15.24/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.24/line_tests.csv) · [line matches](./v15.24/line_matches.csv) · [opening tests](./v15.24/opening_tests.csv) · [opening matches](./v15.24/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.24/date_checks.csv) · [outage index](./v15.24/outage_index.csv) · [source clocks](./v15.24/source_clocks.csv) · [package clocks](./v15.24/package_clocks.csv)

[transition sources](./v15.24/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.24/instruments.csv) · [excise notices](./v15.24/excise_notices.csv) · [calendar windows](./v15.24/calendar_windows.csv) · [event routes](./v15.24/event_routes.csv)

[comparison sets](./v15.24/comparison_sets.csv) · [goods manual](./v15.24/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.24/benchmark.csv) · [verified](./v15.24/verified.csv) · [recovery](./v15.24/recovery.csv) · [bids](./v15.24/bids.csv)

[gaps](./v15.24/gaps.csv) · [conflicts](./v15.24/conflicts.csv) · [context](./v15.24/context.csv) · [registers](./v15.24/registers.csv)

[annual](./v15.24/annual.csv) · [agreements](./v15.24/agreements.csv) · [followup](./v15.24/followup.csv) · [field audit](./v15.24/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.24/overlap_inputs.csv) · [overlap checks](./v15.24/overlap_checks.csv) · [overlap stress](./v15.24/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.24/report_check.csv) · [row checks](./v15.24/row_checks.csv) · [row order](./v15.24/row_order.csv) · [collector checks](./v15.24/collector_checks.csv)

[position checks](./v15.24/position_checks.csv) · [hidden prices](./v15.24/hidden_prices.csv) · [filing controls](./v15.24/filing_controls.csv) · [archived roles](./v15.24/archived_roles.csv)

[archived slots](./v15.24/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.24/source_files.csv) · [source parts](./v15.24/source_parts.csv) · [archive coverage](./v15.24/archive_coverage.csv) · [source checks](./v15.24/source_checks.csv)

[document checks](./v15.24/document_checks.csv) · [attachment checks](./v15.24/attachment_checks.csv) · [search refresh](./v15.24/search_refresh.csv) · [case refresh](./v15.24/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.24/service_contracts.csv) · [service returns](./v15.24/service_returns.csv) · [service sample](./v15.24/service_sample.csv) · [annual lines](./v15.24/annual_lines.csv)

[annual parts](./v15.24/annual_parts.csv) · [agency scan](./v15.24/agency_scan.csv) · [agency parts](./v15.24/agency_parts.csv) · [fiscal review](./v15.24/fiscal_review.csv)

[construction files](./v15.24/construction_files.csv) · [cost bids](./v15.24/cost_bids.csv) · [contract fields](./v15.24/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.24/buyer_review.csv) · [buyer pairs](./v15.24/buyer_pairs.csv) · [buyer sources](./v15.24/buyer_sources.csv) · [selection log](./v15.24/selection_log.csv)

[selection controls](./v15.24/selection_controls.csv) · [pair candidates](./v15.24/pair_candidates.csv) · [key checks](./v15.24/key_checks.csv) · [year window](./v15.24/year_window.csv)

[window controls](./v15.24/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.24/date_fields.csv) · [date pairs](./v15.24/date_pairs.csv) · [date rules](./v15.24/date_rules.csv) · [form timing](./v15.24/form_timing.csv)

[legal forms](./v15.24/legal_forms.csv) · [display groups](./v15.24/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.24/monthly_reading.csv) · [schedule index](./v15.24/schedule_index.csv) · [progress](./v15.24/progress.csv) · [drafts](./v15.24/drafts.csv)

[stage check](./v15.24/stage_check.csv) · [stage inputs](./v15.24/stage_inputs.csv) · [stage blocks](./v15.24/stage_blocks.csv) · [stage order](./v15.24/stage_order.csv)

[direction checks](./v15.24/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.24/survey_lines.csv) · [price models](./v15.24/price_models.csv) · [estimate lines](./v15.24/estimate_lines.csv) · [quantity tests](./v15.24/quantity_tests.csv)

[whole fits](./v15.24/whole_fits.csv) · [nearby](./v15.24/nearby.csv) · [k rules](./v15.24/k_rules.csv) · [k months](./v15.24/k_months.csv)

[k ranges](./v15.24/k_ranges.csv) · [candidate prices](./v15.24/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.24/office_periods.csv) · [office refresh](./v15.24/office_refresh.csv) · [office trace](./v15.24/office_trace.csv) · [office choices](./v15.24/office_choices.csv)

[office stocks](./v15.24/office_stocks.csv) · [account checks](./v15.24/account_checks.csv) · [offset limits](./v15.24/offset_limits.csv) · [opening pairs](./v15.24/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.24/stock_paths.csv) · [credit share](./v15.24/credit_share.csv) · [boundary tests](./v15.24/boundary_tests.csv) · [boundary paths](./v15.24/boundary_paths.csv)

[timing checks](./v15.24/timing_checks.csv) · [amount stocks](./v15.24/amount_stocks.csv) · [amount timing](./v15.24/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.24/amount_replay.csv) · [amount bounds](./v15.24/amount_bounds.csv) · [amount relaxation](./v15.24/amount_relaxation.csv) · [amount omissions](./v15.24/amount_omissions.csv)

[amount subsets](./v15.24/amount_subsets.csv) · [amount choices](./v15.24/amount_choices.csv) · [amount witnesses](./v15.24/amount_witnesses.csv)
