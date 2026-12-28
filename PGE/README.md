# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.25/) · [Compare two lists](https://probing.you/PGE/v15.25/#review25) · [Test the accounts](https://probing.you/PGE/v15.25/#accounts25) · [Check award documents](https://probing.you/PGE/v15.25/#documents25)

## What changed in v15.25 · 28 December 2026

**Four questions remain open in the Thai Excise Department records.** In two purchases a price is missing from one list and a name from another. In two construction projects the public contract totals disagree. The [four records](./v15.25/followup.csv) show what each source reports.

| Purchase | What the records show | What would settle it |
| --- | --- | --- |
| Sa Kaeo repairs | Eight filings, seven visible offers. Five offer links have matching keys in the archive. | A receipt tying the unnamed filing to a quotation and the committee’s offer list. |
| Toner | Two filings, one visible offer. The award gives a total. | The same link from receipt to quotation to offer list. |
| Bua Yai | The printed total is 85,926.83 below the annual figure. | Project entries showing how the final work passed through the October and November accounts. |
| Ban Phue | The printed total is 574,613.72 below the annual figure. | Signed stage changes, acceptance dates and the amounts held back and released. |

Amounts are in Thai baht. The annual figures come from the Digital Government Development Agency (DGA). The printed figures come from [contract reports](./v15.25/report_check.csv) in Thailand’s electronic procurement system (e-GP).

### Can the first filing and the first offer belong to different bidders?

Yes. Imagine two filings in order A, B and their offers in order B, A. Hide the first name and the first offer. If B offered the unique minimum and the agreement equals it, the price test succeeds. Yet the missing name is A and the missing offer is B’s. Compare the remaining labels and the problem becomes visible. Only B remains on the filing list and only A on the offer list.

[![Of 341 tests hiding the same position, 84 passed the price test. The two omissions belonged to the same filing in 20 and to different filings in 64.](./coverage.svg)](https://probing.you/PGE/v15.25/#review25)

The [comparison](./v15.25/filing_replay.csv) uses 93 complete single-lot electronic bids with at least two priced filings, all of which passed qualification. Hide one filing label and one offer. Count a price match when the agreement equals the full table’s minimum and falls below every remaining offer. The full table supplies the minimum here. The comparison projects have no separately verified opening summaries in this test.

| Positions hidden | Pairs tested | Price matches | Same filing | Different filings |
| --- | ---: | ---: | ---: | ---: |
| Same position in both lists | 341 | 84 | 20 | 64 |
| First position in both lists | 93 | 28 | 13 | 15 |
| First filing and any offer | 341 | 84 | 46 | 38 |
| Any filing and any offer | 1,829 | 312 | 84 | 228 |

Every price match hid the selected offer. Among the 84 matches in the first row, comparing the remaining labels caught all 64 mismatches. A single wrong label could conceal any one of them. The tests overlap and larger projects contribute more pairs. These counts describe hypothetical omissions and give no probability for a real filing.

### What can we establish for Sa Kaeo and toner?

Both [opening summaries](./v15.25/opening_floor.csv) give a minimum equal to the award. It falls below the lowest visible offer by **71,400.00 for Sa Kaeo** and **2,450.00 for toner**. Assume one offer is missing and each visible price comes from a different offer. Suppose every price increase was strictly smaller than the gap. Under these assumptions the omitted offer was the minimum. The [first filing in each register](./v15.25/row_order.csv) has a date but no name. Connecting the two omissions requires another assumption.

* **Keep every visible link.** Assume both lists cover the same round, with one offer per filing. If every visible offer points to the correct filing, only the blank remains for the missing offer.
* **Allow one link to change.** Set aside seller identity. Move any visible offer to the blank and put the missing offer in its place. Counting the unchanged assignment too, [all eight Sa Kaeo positions and both toner positions](./v15.25/filing_bounds.csv) are possible.
* **Keep the five archive matches.** For Sa Kaeo, [five links match by key and two by name alone](./v15.25/archived_slots.csv). Carry the five into the current register and allow one name-only link to change. Three destinations remain. The [archive places the seller first](./v15.25/archived_roles.csv), but no receipt connects that historical position to the blank in the later register. Toner lacks comparable archive matches.

Two [later circulars](./v15.25/filing_sources.csv) describe why a published minimum can appear without names. Circular 510 announced a stop to the summaries from 2 September 2024. Circular 536 withdrew that instruction on 6 September and directed continued publication, with no separate restart date. They give different years for a storage change. Neither identifies how the earlier filings were processed. A common reference across the receipt, quotation and committee list could resolve the link even with names redacted.

### Bua Yai · Can the last group of work fit the accounts?

Hold the first twelve months at **6,840,530.00** in [structures clearing debits](./v15.25/line_tests.csv). This fixes the disputed December allocation. Subtract that amount from each possible total to obtain the final group.

| Source | Total | Final group | Excess over October construction debit | Excess over November payable credits |
| --- | ---: | ---: | ---: | ---: |
| Printed report | 9,795,403.17 | 2,954,873.17 | 0.00 | 72,029.58 |
| DGA | 9,881,330.00 | 3,040,800.00 | 85,926.83 | 157,956.41 |

In [October 2019](./v15.25/clearing_inputs.csv), Khorat recorded 5,995,673.17 on each side of structures clearing. Suppose part cancels through the goods receipt and invoice receipt account and the rest remains in that account at month end. The [offset test](./v15.25/clearing_flows.csv) allows either final group. Requiring the group to fit the October construction debit leaves only the printed figure.

Now require the whole group to pass through external trade payables the next month. Even assigning all 2,882,843.59 in November credits to this project leaves the differences in the last column. Those differences measure how far the assumed route falls short. Other posting dates, routes or earlier allocations could change the result. The office totals cannot show how much anyone owes.

### Ban Phue · Which stage schedules fit the retained amounts?

Compare [16 schedules](./v15.25/boundary_paths.csv) with the [Udon office balances](./v15.25/paired_balances.csv) at eleven month ends from October 2021 through August 2022. For each boundary take both gross work and the amount held back from the same closing report or the next opening report. Estimate the hold by subtracting 90% of cumulative gross, rounded half up to a satang, from gross.

The test assigns an initial 90,050.00 in guarantees to unrelated activity, then lowers that baseline for two debits of 300.00 and 1,500.00. The remaining guarantees track the other-assets balance, so the two lines count as one check. The listed [September 2021 attachment](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndm0/~edisp/uatucm434106.pdf) describes a different office. Udon’s September entries remain unknown.

**Eight schedules fit all eleven comparisons.** They are the same eight that passed the earlier [whole-stage test](./v15.25/opening_tests.csv) with at most two reduced stages. Each gives DGA’s **14,165,499.65** after the opening reduction. All sixteen already assume the printed closing amount of **13,590,885.93**. The other eight miss June by 254,828.63. Round the 10% hold directly instead and none fits every month. The actual rounding rule remains unknown.

A [separate check](./v15.25/paired_paths.csv) asks whether the goods receipt and invoice receipt balance could cover gross work less estimated net funding. Assign all monthly investment credits to the project. At the March 2022 closing and April opening every schedule still needs **593,239.96** against a zero balance. Counting negative construction clearing as additional capacity closes the gap exactly. That account already contributes to the gross model. Only project journals could show whether the two balances serve the same purpose.

For both projects the [office reports](./v15.25/office_periods.csv) cover shared activity. A reconciliation needs signed amendments and acceptance records linked to journal entries, reversals, retentions and payments.

### Does a link lead to the award named beside it?

The [Excise award index](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/index.htm) contained [764 data rows](./v15.25/award_rows.csv) with displayed dates from 2023 through 2026. These are the rows on the captured page. Four had no link. The other 760 led to [755 distinct targets](./v15.25/document_times.csv), including 753 PDFs with a standard header, one PDF missing its header and one XDW file. Count each row once even if its date repeats the same link. Ignore links with no visible text.

[Five targets](./v15.25/link_review.csv) each served two rows. Three pairs have related headings. In two pairs the subjects differ. Row numbers start at one and include the rows without links.

* **Rows 95 and 97, 21 September 2026.** The [shared PDF](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM669332) concerns mobile enforcement, matching row 95. Row 97 describes a tax exemption and refund system. Row 104 repeats that heading and date and leads to the [matching document](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM669322).
* **Rows 514 and 515, May 2024.** The [shared PDF](https://excise.go.th/excise2017/NEWS/BID_NEWS/ANNOUNCE_PURCHASE/UATUCM544192) concerns the laboratory repair listed on 23 May. The equipment purchase listed on 21 May still lacks a matching document in this pair.

### Which date does the file support?

For the [758 rows linking to standard PDFs](./v15.25/archive_checks.csv), compare the index day with the server’s `Last-Modified` day in Bangkok. Repeated links count once per row. The server date matched the index in **521 rows**, came later in **235** and came earlier in **two**.

We [read the dates in twelve scans](./v15.25/date_audit.csv) where the server day came earlier or more than 180 days later. Eleven differed from the index. Eight had the same day and month in the following year, two were four days earlier and one showed November in place of May. In row 674 the document and index both say 31 August 2023, while the server reports 13 May 2024, 256 days later.

We checked two other dates separately. An image embedded in the XDW file at row 126 reads 31 August 2026. A repaired copy of the PDF at row 306 reads 4 August 2025. Both match the index. Reading these dates does not establish full recovery of either file. Neither enters the 758 comparisons.

The twelve scans were selected for unusual gaps. Their results cannot estimate the frequency of errors across the page. The server timestamp alone cannot establish first public access. These checks leave the four procurement questions open and establish neither coordinated conduct nor financial loss.

## What changed in v15.24 · 28 December 2026

The [archived v15.24 report](https://probing.you/PGE/v15.24/) tested how changes to a visible price affect the missing minimum. It also checked how a December allocation in Bua Yai and a split stage in Ban Phue affect the totals, and compared printed dates against server dates for 64 distinct PDFs.

In the wider historical Excise sample, 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These are name matches. The lists alone cannot establish completeness or explain bidder conduct.

## Reproduce the checks

Keep all 130 CSVs, the [verification script](./v15.25/check_snapshot.py) and the [hash list](./v15.25/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later. Run the first command there to check the tables offline. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

The 118 tables from v15.24 are unchanged. The first three groups below contain the twelve additions. Fields ending in `_satang` use integer satang, with one hundred to a baht. A successful replay checks consistency with the recorded inputs. Verifying the source readings requires the original documents.

Optional checks on local copies of the source files compare hashes before reading the records.

* Place the 20 files from the [ACT file index](./v15.25/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.25/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

## Table index

### Filing links and disclosure circulars

[filing replay](./v15.25/filing_replay.csv) · [filing bounds](./v15.25/filing_bounds.csv) · [filing sources](./v15.25/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.25/clearing_inputs.csv) · [clearing flows](./v15.25/clearing_flows.csv) · [paired balances](./v15.25/paired_balances.csv) · [paired paths](./v15.25/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.25/award_rows.csv) · [document times](./v15.25/document_times.csv) · [link review](./v15.25/link_review.csv) · [archive checks](./v15.25/archive_checks.csv)

[date audit](./v15.25/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.25/opening_floor.csv) · [mask tests](./v15.25/mask_tests.csv) · [mask cases](./v15.25/mask_cases.csv) · [filing guides](./v15.25/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.25/line_tests.csv) · [line matches](./v15.25/line_matches.csv) · [opening tests](./v15.25/opening_tests.csv) · [opening matches](./v15.25/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.25/date_checks.csv) · [outage index](./v15.25/outage_index.csv) · [source clocks](./v15.25/source_clocks.csv) · [package clocks](./v15.25/package_clocks.csv)

[transition sources](./v15.25/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.25/instruments.csv) · [excise notices](./v15.25/excise_notices.csv) · [calendar windows](./v15.25/calendar_windows.csv) · [event routes](./v15.25/event_routes.csv)

[comparison sets](./v15.25/comparison_sets.csv) · [goods manual](./v15.25/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.25/benchmark.csv) · [verified](./v15.25/verified.csv) · [recovery](./v15.25/recovery.csv) · [bids](./v15.25/bids.csv)

[gaps](./v15.25/gaps.csv) · [conflicts](./v15.25/conflicts.csv) · [context](./v15.25/context.csv) · [registers](./v15.25/registers.csv)

[annual](./v15.25/annual.csv) · [agreements](./v15.25/agreements.csv) · [followup](./v15.25/followup.csv) · [field audit](./v15.25/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.25/overlap_inputs.csv) · [overlap checks](./v15.25/overlap_checks.csv) · [overlap stress](./v15.25/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.25/report_check.csv) · [row checks](./v15.25/row_checks.csv) · [row order](./v15.25/row_order.csv) · [collector checks](./v15.25/collector_checks.csv)

[position checks](./v15.25/position_checks.csv) · [hidden prices](./v15.25/hidden_prices.csv) · [filing controls](./v15.25/filing_controls.csv) · [archived roles](./v15.25/archived_roles.csv)

[archived slots](./v15.25/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.25/source_files.csv) · [source parts](./v15.25/source_parts.csv) · [archive coverage](./v15.25/archive_coverage.csv) · [source checks](./v15.25/source_checks.csv)

[document checks](./v15.25/document_checks.csv) · [attachment checks](./v15.25/attachment_checks.csv) · [search refresh](./v15.25/search_refresh.csv) · [case refresh](./v15.25/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.25/service_contracts.csv) · [service returns](./v15.25/service_returns.csv) · [service sample](./v15.25/service_sample.csv) · [annual lines](./v15.25/annual_lines.csv)

[annual parts](./v15.25/annual_parts.csv) · [agency scan](./v15.25/agency_scan.csv) · [agency parts](./v15.25/agency_parts.csv) · [fiscal review](./v15.25/fiscal_review.csv)

[construction files](./v15.25/construction_files.csv) · [cost bids](./v15.25/cost_bids.csv) · [contract fields](./v15.25/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.25/buyer_review.csv) · [buyer pairs](./v15.25/buyer_pairs.csv) · [buyer sources](./v15.25/buyer_sources.csv) · [selection log](./v15.25/selection_log.csv)

[selection controls](./v15.25/selection_controls.csv) · [pair candidates](./v15.25/pair_candidates.csv) · [key checks](./v15.25/key_checks.csv) · [year window](./v15.25/year_window.csv)

[window controls](./v15.25/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.25/date_fields.csv) · [date pairs](./v15.25/date_pairs.csv) · [date rules](./v15.25/date_rules.csv) · [form timing](./v15.25/form_timing.csv)

[legal forms](./v15.25/legal_forms.csv) · [display groups](./v15.25/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.25/monthly_reading.csv) · [schedule index](./v15.25/schedule_index.csv) · [progress](./v15.25/progress.csv) · [drafts](./v15.25/drafts.csv)

[stage check](./v15.25/stage_check.csv) · [stage inputs](./v15.25/stage_inputs.csv) · [stage blocks](./v15.25/stage_blocks.csv) · [stage order](./v15.25/stage_order.csv)

[direction checks](./v15.25/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.25/survey_lines.csv) · [price models](./v15.25/price_models.csv) · [estimate lines](./v15.25/estimate_lines.csv) · [quantity tests](./v15.25/quantity_tests.csv)

[whole fits](./v15.25/whole_fits.csv) · [nearby](./v15.25/nearby.csv) · [k rules](./v15.25/k_rules.csv) · [k months](./v15.25/k_months.csv)

[k ranges](./v15.25/k_ranges.csv) · [candidate prices](./v15.25/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.25/office_periods.csv) · [office refresh](./v15.25/office_refresh.csv) · [office trace](./v15.25/office_trace.csv) · [office choices](./v15.25/office_choices.csv)

[office stocks](./v15.25/office_stocks.csv) · [account checks](./v15.25/account_checks.csv) · [offset limits](./v15.25/offset_limits.csv) · [opening pairs](./v15.25/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.25/stock_paths.csv) · [credit share](./v15.25/credit_share.csv) · [boundary tests](./v15.25/boundary_tests.csv) · [boundary paths](./v15.25/boundary_paths.csv)

[timing checks](./v15.25/timing_checks.csv) · [amount stocks](./v15.25/amount_stocks.csv) · [amount timing](./v15.25/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.25/amount_replay.csv) · [amount bounds](./v15.25/amount_bounds.csv) · [amount relaxation](./v15.25/amount_relaxation.csv) · [amount omissions](./v15.25/amount_omissions.csv)

[amount subsets](./v15.25/amount_subsets.csv) · [amount choices](./v15.25/amount_choices.csv) · [amount witnesses](./v15.25/amount_witnesses.csv)
