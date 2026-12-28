# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.22/) · [Compare bidder lists](https://probing.you/PGE/v15.22/#review22) · [Read the toner survey](https://probing.you/PGE/v15.22/#toner22) · [Test posting dates](https://probing.you/PGE/v15.22/#posting22) · [Compare two workbook rows](https://probing.you/PGE/v15.22/#review21)

## What changed in v15.22 · 28 December 2026

### How much overlap do the list counts already imply?

**PGE and B appear together on 45 bidder lists, all from one buying unit.** Selection accounts for 41 of those lists and electronic bidding for four. The observed count stays at 45 as we change which projects we compare. The room for a different result shrinks.

[![The 45 observed overlaps stay fixed. The reference rises from 9.05 across all eligible projects to 39.04 with budget bands. At exact budgets the grouping forces 45.](./coverage.svg)](https://probing.you/PGE/v15.22/#review22)

The chart uses a pale line for feasible counts, an amber mark for the shuffle average and a green dot for the observed count. At exact budgets the marks coincide. The display correction keeps the final tick on one line in both languages. The tables and calculations are unchanged.

Of 695 Excise projects, 64 list only one entry. The remaining **631** can show both labels. Among these, 68 lists include PGE and 84 include B. We count each project once, including the one with two fiscal years. A label records a name match. The records cannot establish that every list is complete.

Take one group of 20 service purchases by unit U1 in fiscal 2562. All used selection, listed three entries and fell in the same budget band. PGE appears on 16 lists. Only four lists lack PGE, so at least 13 of B’s 17 appearances must share a list with PGE. **We observe exactly 13.** The possible range is 13 to 16. Placing B on any 17 lists with equal probability gives an average of 16 × 17 ÷ 20, or 13.6.

Apply that calculation to each group, called a cell. Hold the lists with PGE fixed and rearrange the B labels uniformly within the cell, keeping their count fixed. For a cell of size *n* with label counts *a* and *b*, the overlap runs from the larger of zero and *a + b − n* to the smaller of *a* and *b*. Add the cell averages *a × b ÷ n* to obtain the reference. The last column counts projects in cells where the overlap can change.

| Grouping, adding one row at a time | Cells | Possible overlaps | Reference | Projects with room for change |
|---|---:|---:|---:|---:|
| All eligible projects | 1 | 0–68 | 9.0523 | 631 |
| Procedure | 2 | 0–68 | 13.7207 | 631 |
| Buying unit and project kind | 85 | 0–68 | 14.8981 | 452 |
| List length | 170 | 0–64 | 17.9285 | 380 |
| Fiscal year label | 257 | 9–55 | 24.4573 | 232 |
| Budget band | 416 | 30–52 | 39.0417 | 79 |
| Exact budget in place of the band | 626 | 45–45 | 45.0000 | 0 |

With the first band rule, just 16 cells can change. They contain 37 of the 45 overlaps. The other eight are fixed. For electronic bidding alone, only six of 387 eligible projects are in cells that can change. Matching exact budgets removes every remaining comparison with room to vary.

We tried 16 starting thresholds from one million to one million nine hundred thirty-seven thousand five hundred baht in equal steps. Put budgets below the starting threshold together, then double the threshold repeatedly. Each band includes its lower boundary and excludes its upper boundary. The worked example uses the first starting threshold and the band from 16 to under 32 times that threshold.

The reference ranges from **36.3048 to 39.0571** overall, 33.1381 to 35.3190 for selection and 2.8333 to 4.0000 for electronic bidding. These are descriptive comparisons. Uniform rearrangement assumes every placement within a cell is equally available. We lack evidence that suppliers faced those choices. The exercise gives no significance test or inference about conduct.

Join [grouping inputs](./v15.22/overlap_inputs.csv) to the [bidder lists](./v15.22/benchmark.csv) on `id`. Keep the full fiscal year label. In the [seven grouping rules](./v15.22/overlap_checks.csv) and [16 threshold tests](./v15.22/overlap_stress.csv), divide `reference_1e4` by 10,000. SEL denotes selection and EB denotes electronic bidding.

### Does the toner survey give a unique price per box?

Open [page 2 of the Excise reference form](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndkw/~edisp/uatucm490003.pdf#page=2), section 5.2. **Item 3 prints the same amount twice beside one quantity. Item 4 gives a higher amount in words than in digits.** Count the pink line once and keep both readings of yellow. Using words moves the second quotation above the third. The first quotation still gives the lowest total and matches the reference amount. The form leaves the calculation rule unstated.

The [12 survey lines](./v15.22/survey_lines.csv) cover three quotations, each with 700 black boxes and 650 each of cyan, pink and yellow. A, B and C here refer to sections 5.1, 5.2 and 5.3. They carry no bidder identity. The tender’s wording rule concerns a proposed bid total. It leaves the survey line unresolved.

Start with the first quotation. Keep the quantities fixed and allow each price per box to stay the same or fall. How many combinations reach the award or the one visible offer?

| Permitted price changes | Award | Visible offer |
|---|---:|---:|
| Whole baht, three colours equal | 1 | 0 |
| Whole baht, colours independent | 139 | 321 |
| Single satang, three colours equal | 64 | 55 |
| Single satang, colours independent | 230,307,424 | 146,075,380 |

The [eight price models](./v15.22/price_models.csv) treat black separately throughout. Zero means the target is unreachable under that rule. The single solution depends on both restrictions. Recovering the original survey requires the quotation or an authenticated correction. These calculations cannot recover a missing bid.

### Can posting dates distinguish the construction totals?

We compared earlier month-end schedules with October through August credits to an office investment-budget revenue account. The [54 timing tests](./v15.22/amount_timing.csv) allow a credit in the recognition month or up to one or two months later. The table counts distinct amounts still possible by August with a two-month limit.

| Amount compared | Split at any satang | Keep draft stages whole | Keep each increase whole |
|---|---:|---:|---:|
| Bua Yai final total | 15,551,903 | 1 | 0 |
| Ban Phue after first reduction, construction and clearing | 2 | 1 | 1 |
| Ban Phue after first reduction, construction alone | 3 | 1 | 0 |

**Bua Yai.** Assigning Khorat credits to Phimai and keeping stages whole leaves four possible Bua Yai totals through January 2019. By August only case 28 survives. It matches the printed figure. Phimai’s July increase can then split into two whole stages across July and August. Requiring the entire increase to stay together rules that out.

**Ban Phue.** We assumed a 10% retention to work back from Udon credits to gross amounts. Keeping stages whole leaves one value after the first reduction under either account definition. It matches DGA. The construction-only fit omits June through August 2022, so the late dates are weakly constrained. The September closing already fixes the printed amount.

Use the [100 surviving ranges](./v15.22/timing_checks.csv) with the earlier schedules by project, rule and case. Merge overlapping ranges before counting values. The office ledger lacks project keys. The account and earlier schedules were chosen with the outcomes in view. A match cannot establish a contractor payment.

### What changed at the sources?

The [20 repeat searches](./v15.22/search_refresh.csv) cover two procedures in fiscal years 2561–2570. All 696 project-year records agreed on the fields compared, including budget, agreed amount, dates and title digest. The [27 case checks](./v15.22/case_refresh.csv) also matched earlier file hashes across four DGA responses, 16 ACT responses and seven buyer documents. The timing tests use archived office reports. Requests for the January and July examples returned HTTP 403.

**All four cases remain open.** Sa Kaeo and toner need filing receipts linked to offers. Bua Yai and Ban Phue need signed changes, executed installment terms and project records linking acceptance to postings, reversals and settlement.

## What changed in v15.21 · 28 December 2026

The following sections summarize the [v15.21 report](https://probing.you/PGE/v15.21/) and earlier work. The previous guide is `PGE/README.md` at commit `307388f3115ecf0303a5c26a3e1afe7526076a58`. Table links open the same data in v15.22.

### Which purchase does the record describe?

Rows 14 and 61 in the [education buyer workbook](https://bict.moe.go.th/wp-content/uploads/2024/04/รายงานสรุปผลการจัดซื้อจัดจ้างหรือการจัดหาพัสดุ.xls) share a signing date and amount. One candidate in the [annual files](https://data.go.th/dataset/cdg-contract-2566) fits both. In part 1, count 178,337 records after the header to find C41. Its project number agrees with row 14. Its supplier number, label and subject agree with row 61. Neither scheduled end date agrees. The [DGA spending service](https://govspending.data.go.th/search) shows one contract line for that project, signing date and amount.

Across 15,315 agency records, 97 workbook rows have no candidate, 121 have one and one has three. Among single matches, 25 agree on supplier number, normalized supplier label and full subject despite a different project number. Only row 63 also agrees on end date. The comparisons leave the original rows unchanged.

[Annual file coverage](./v15.22/agency_parts.csv) · [All 219 rows](./v15.22/selection_controls.csv) · [All 124 pairings](./v15.22/pair_candidates.csv)

### Does a wider year search help?

The [year search](./v15.22/year_window.csv) found 105 of 180 workbook project numbers in fiscal 2566 and another 51 in neighboring years. Of 48 additional comparisons with one workbook row and one contract line, eight agree on amount and none on signing date. The [workbook outcomes](./v15.22/window_controls.csv) track repeated numbers and missing results. Fiscal years follow the Buddhist calendar. Full dates use the Gregorian calendar.

### Do month-end balances determine the amount?

For Bua Yai and Phimai, 23 paired schedules fit all 13 monthly closings under the draft-stage assumptions. Assigning reductions to projects gives 37 cases. In cases 27–29, changing the split of one December shortfall preserves every combined balance and spans 41,018,901 Bua Yai totals. Both displays fit. Prohibiting shared reductions leaves 24 totals and excludes both displays.

Ban Phue fits at most nine of twelve closings for construction alone and ten with clearing. All three best combined schedules omit March and either June or July. The September closing fixes the printed amount.

[Balance readings](./v15.22/office_stocks.csv) · [Monthly sources](./v15.22/office_periods.csv) · [Schedules](./v15.22/stock_paths.csv) · [Twelve tests](./v15.22/amount_stocks.csv)

## What changed in v15.20 · 28 December 2026

### Which supplier number appears on the same purchase?

In the fiscal 2566 education workbook, 21 of 79 single-row, single-contract comparisons agree on signing date and amount. Of these, 18 also agree on supplier number. The exceptions are rows 14, 52 and 55.

Two software purchases, rows 52 and 55, carry the earlier registration number in the workbook and the later one in DGA. Both signing dates and all four scheduled end dates precede the later registration on 12 May 2023. Scheduled dates cannot confirm delivery.

A [six-lot notice](https://drive.google.com/file/d/1kBdtj8YU5ZIZ3SpeX3NuzuqntsKl1Mhm/preview) dated 3 April 2023 uses the earlier name. The buyer, subject, invitation date and total agree with the DGA record showing the later number. The notice lacks a central project number and supplier number. These purchases cannot identify the unnamed toner filer.

[Workbook rows](./v15.22/buyer_review.csv) · [Three comparisons](./v15.22/buyer_pairs.csv) · [Sources and hashes](./v15.22/buyer_sources.csv)

### Can a date predict the displayed name?

Of 147 toner comparison rows with a verified name and number pairing, 13 signing days show both names. Even a separate majority choice for each day misses at least 15 rows. The best single cutoff misses 31. Using the registration date misses 33.

Holding out one project-year at a time and abstaining when the best cutoffs disagree gives 89 correct, 54 wrong and four abstentions. Sa Kaeo gives 28 correct and two abstentions. These selected records cannot measure nationwide accuracy.

[Four date fields](./v15.22/date_fields.csv) · [Results with and without the number check](./v15.22/date_rules.csv)

### How much does an exact total narrow the search?

We followed one debit or credit line with at most one switch, required seven positive months and assigned each draft stage once. We knew the comparison amounts when choosing the rules.

At Bua Yai, 120 monthly series fit the draft and reproduce DGA. One also matches print. At Ban Phue, a fit requires an unverified guarantee deduction in September 2022. At Phimai, two series match both totals with different final months. These tests follow individual account movements. The v15.21 tests combine balances across accounts.

[Monthly entries](./v15.22/office_choices.csv) · [Ten account tests](./v15.22/amount_choices.csv) · [Matching examples](./v15.22/amount_witnesses.csv)

## What changed in v15.19 · 28 December 2026

### Does the name shown today date back to signing?

**Of 96 rows showing the later toner supplier name, 28 predate its registration.** The earlier name also appears after that date in five rows. Sa Kaeo has two such rows.

| Comparison | Later registration | Name shown | Signed before | Signed after |
|---|---|---|---:|---:|
| Toner | 2023-05-12 | Earlier | 47 | 5 |
| Toner | 2023-05-12 | Later | 28 | 68 |
| Sa Kaeo | 2019-11-14 | Earlier | 19 | 2 |
| Sa Kaeo | 2019-11-14 | Later | 0 | 9 |

No signing fell on the registration day. These **178 contract rows cover 174 project-year pairs**. We searched for four known names within selected fiscal years. The results cannot describe all projects.

The [31 annual file parts](./v15.22/fiscal_review.csv) contain 14,572,799 records. We excluded 39 with a different fiscal year. A new request for [registry data](https://opendata.dbd.go.th/th/dataset/dataset_11_03) returned HTTP 403. We used files verified on 27 December 2026.

Rounding the earlier toner number to the nearest million gives a value shared by 284 other labels. Within each project-year, signing date and amount located one service line per row. The full number and normalized name agreed with a registry entry in 177 rows. One row dated 2023-03-23 agreed on name alone and remains unattributed. Shared sources cannot date a name change.

[Project-year tags](./v15.22/form_timing.csv) · [Service lines](./v15.22/service_sample.csv) · [Rounded numbers](./v15.22/display_groups.csv)

### Can two starting amounts reproduce both published totals?

Bua Yai and Ban Phue each fit both the award and twice the award when arbitrary positive whole percentages sum to 100. Both doubled awards exceed budget. Among fits with the fewest reduced groups, the budget limit leaves only the award.

[Percentage tests](./v15.22/amount_relaxation.csv)

### Does recovering the award recover a missing amount?

The award was the sole best start in all 23 single and 78 paired omissions. For a single hidden share, eight answers were uniquely correct, ten included the answer in a tie and five missed. Among 762 partial sets, 650 uniquely recovered the award, 105 tied and six missed. One lacked an unchanged visible group.

[Single omissions](./v15.22/amount_omissions.csv) · [All partial sets](./v15.22/amount_subsets.csv)

## What changed in v15.18 · 28 December 2026

### Can an award tell us the missing offer price?

**Winning offers equalled awards in 39 of 42 bids and exceeded them in three.** Every award fell below the other offer.

Toner has two qualifying filings and one visible offer. In 42 complete single-lot electronic bids with two qualifiers, we hid the marked winner’s price and compared the award with both prices. Selection may matter. The missing toner offer remains unknown.

A wider check hid the winning price on 245 comparable projects. In 219, the award was below every remaining offer. The hidden offer exceeded the award in 28 of those 219. The displayed offer may differ from the initial quotation.

[Price comparisons](./v15.22/hidden_prices.csv) · [Source documents and hashes](./v15.22/document_checks.csv)

### Can row order identify a filer?

Of 42 electronic bids, 12 matched the filing order and 30 matched the reverse. Across 249 projects with multiple filers, matching by position found 268 of 955 rows in order and 293 in reverse. A random order would average 249. Neither rule reliably links an offer to a filing.

[Row comparisons for all 274 registers](./v15.22/position_checks.csv)

### Can the office accounts reproduce the three published amounts?

For Bua Yai and Ban Phue, a first reduction from the award reproduces DGA and a second gives print. Reversing the reductions misses DGA. Phimai has one reduction. Allowing increases or rounding changes the number of tied solutions. Of 27 office reports checked again, 19 matched byte for byte and eight agreed through the last table.

[Reconstruction](./v15.22/amount_replay.csv) · [Rounding bounds for 23 groups](./v15.22/amount_bounds.csv) · [Office report checks](./v15.22/office_refresh.csv)

## What changed in v15.17 · 28 December 2026

### Can a monthly report tell us how many offers were filed?

**Six monthly rows show one offer name each, repeated under selection. Registers list two or three filings each.** Neither column shows separate prices or receipt links. Counts cannot establish missing bids. Toner row 94 leaves the date-only filer unknown.

Ten of 21 electronic bidding rows in the [buyer workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx) have project numbers in the filing register. Excluding two with a shared key and two with multiple amounts leaves six. Of the 15 listed entries, 14 passed.

In the [December report, page 11](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndkz/~edisp/uatucm493179.pdf#page=11), line 40 names one supplier for workbook row 65. The register lists three filings and marks two as passed. Four monthly reports show signing one day later than the service. The other two scans are less legible.

[Six page readings](./v15.22/monthly_reading.csv) · [All 12 reports and 61 pages](./v15.22/schedule_index.csv) · [Agency records by annual file](./v15.22/agency_scan.csv)

### What if one digit differs?

Of 218 unique workbook keys, 207 have exact matches and six of those also have one-digit alternatives with different amounts. Among the other 11, only row 26 has a one-digit alternative. Subject, method and amount agree. Matching the dates requires adding 57 years. The reference in the December report occurs 24 times in agency records. We leave row 26 unmatched.

[All 218 comparisons](./v15.22/key_checks.csv)

### How far do the construction files reach?

None of the 695 service project numbers appears in nine [CoST bidder files](https://data.go.th/dataset/egpcost-bidder). Only 561 have a response within the fiscal range. CoST covers a subset of construction work and these files lack filing receipts.

[CoST file counts and sources](./v15.22/cost_bids.csv)

## What changed in v15.16 · 27 December 2026

### One successful date adjustment fails on most other rows

The toner workbook displays 1966-06-22 and 1966-07-22 on row 94. The service and annual records show 2023-06-22 and 2023-07-22. We tested adding 57 years without changing the cells. Excluding row 94, which suggested the test, gives 206 comparisons. Year alone agrees for 201. Only 64 agree on both full dates.

| Purchasing method | Both dates | End only | Signing only | Neither |
|---|---:|---:|---:|---:|
| E-bidding | 7 | 4 | 3 | 2 |
| Selection | 27 | 3 | 4 | 0 |
| Specific | 29 | 120 | 0 | 6 |
| E-market | 1 | 0 | 0 | 0 |

No pair matched unchanged or after adding 56 or 58 years. Of 207 amounts including row 94, 198 matched, six differed and three cells held multiple figures.

[Date pairs and source positions](./v15.22/date_pairs.csv) · [Row selection](./v15.22/selection_log.csv) · [Twelve file hashes](./v15.22/annual_parts.csv)

### A company name and registration number can describe different dates

At Sa Kaeo the e-GP report pairs an earlier partnership number with a company name registered 55 days after the contract. No direct succession link was available. For toner, the public company registered two days after bidding. The award uses the earlier form. The printed contract shows the later name and number.

Neither Bua Yai nor Ban Phue appeared by project or contract control in 18 CoST project and contract files for fiscal years 2559–2567. Absence from those files cannot rule out a change.

[Registration timeline](./v15.22/legal_forms.csv) · [Construction source files](./v15.22/construction_files.csv)

The verifier checks dates and totals. Authentication requires source records.

## What changed in v15.15 · 27 December 2026

The service returned 713 contracts for 696 project-years across 695 projects. One project appears in two years and repeats its last contract. For three consortium projects, the two member amounts sum to the project total. Adding both levels counts the same value twice.

[Service responses](./v15.22/service_returns.csv) · [Contract entries](./v15.22/service_contracts.csv) · [Annual rows](./v15.22/annual_lines.csv) · [Seventeen source files](./v15.22/source_parts.csv) · [Document locators](./v15.22/source_checks.csv)

### How the results depend on the fields used

Among 562 project-year combinations in scope, 560 appeared in the annual files. Signing dates and amounts agreed in 559, falling to 400 when we also required the literal contract reference. Formatting may explain some differences. Of 657 responses marked *In Progress*, 627 had only end dates earlier than retrieval. The label cannot establish performance or acceptance.

The [2019 report, page 90](https://webdev.excise.go.th/annual-reports/2019/Resource/eBook/files/extfile/DownloadURL.pdf#page=90) and [2022 report, page 124](https://webdev.excise.go.th/annual-reports/2022/files/extfile/DownloadURL.pdf#page=124) contain possible matches by work, office and time. Their lists omit contract control numbers.

## Earlier roster evidence

The [ACT project archive](https://opendata.actai.co/dataset/ds_001_002) supplies a name for each of the eight Sa Kaeo filings. Row 1 matches the selected seller in the archived contract and the first name on the qualification list. The other seven names match seven printed offers, five with a matching identifier and two by displayed name alone. Repeated exports of the same filings count once.

The first public filing row shows only a date. The archive still leaves the offer link open. One toner filer remains unknown. Both cases need original filing logs and quotations linked by receipt.

[Row map](./v15.22/archived_slots.csv) · [Roles and duplicates](./v15.22/archived_roles.csv) · [Search coverage](./v15.22/archive_coverage.csv) · [Filings](https://opendata.actai.co/dataset/ds_001_007) · [Qualification](https://opendata.actai.co/dataset/ds_001_005) · [Collection](https://opendata.actai.co/dataset/ds_001_004)

## Additional archive checks · 27 December 2026

Three ACT collections lack the toner project key. Ban Phue provides a comparison.

| Archive | CSV files checked | Toner rows | Ban Phue rows |
|---|---:|---:|---:|
| [Filings](https://opendata.actai.co/dataset/ds_001_007) | 5,130 | 0 | 2 |
| [Qualification](https://opendata.actai.co/dataset/ds_001_005) | 5,024 | 0 | 2 |
| [Offers](https://opendata.actai.co/dataset/ds_001_003) | 4,913 | 0 | 3 |

We checked 15,067 CSVs including the earlier filing search, reusing verified unchanged versions. Compare full document_id as text across folders. Count rows separately by collection. Ban Phue lists three embedded filers and two exported rows lacking names and keys. Row counts cannot establish participation.

### What would resolve the remaining questions?

The [service catalogue](https://process5.gprocurement.go.th/egp-ogpc01-web/service-catalog/webservice-list) illustrates formats only.

* **Filings.** EGPAPI204 pages 18–19 show two tenderers and one bid. Linking requires a shared receipt or custodian cross-reference.
* **Contracts.** EGPAPI303 pages 15–16 and 28–29 pair old and new amounts. Match contract control and improveId before comparing valueType O and N. Check signed reasons and dates. Distinguish delivery, acceptance and payment.

Repeating the search requires archive files.

## Where the contract amounts diverge

Contract control number, local reference, signing date and seller identifier agree between the archived contract detail and section 7 of the printed e-GP report in four comparisons. The Phimai and Sa Kaeo amounts agree across the compared fields.

* **Bua Yai.** One archived project record contains both totals. Its summary matches DGA. The contract detail inside the same record matches the lower printed figure. The detail has no retrieval date.
* **Ban Phue.** The archived detail matches DGA to the satang. The retrieval date was 4 April 2022 in Thailand. The printed report shows completed delivery and a lower figure. The summary is slightly above the archived detail. That difference is separate from the gap between DGA and print.

Shared feeds cannot establish cause, approval, payment or effective date. Check signed changes, history and acceptance records.

[Field amounts in satang](./v15.22/contract_fields.csv) · [Source file manifest](./v15.22/source_files.csv) · [Combined archive](https://opendata.actai.co/dataset/ds_001_001) · [Awards](https://opendata.actai.co/dataset/ds_001_006)

## How much can a numerical match tell us?

We used office entries, draft shares and awards. Both contract totals were excluded from computation and known at selection.

All six Bua Yai patterns match print because selected debits sum to it. Ban Phue’s rounded net fits two gross totals one satang apart. October’s opening reuses data to select one. With minimum reductions and this opening check, the first reduction reproduces each DGA figure. Payments remain unverified.

[Candidate values](./v15.22/candidate_prices.csv) · [Opening balances](./v15.22/opening_pairs.csv) · [Drafts](./v15.22/drafts.csv) · [Estimate lines](./v15.22/estimate_lines.csv) · [Quantity checks](./v15.22/quantity_tests.csv)

[Schedule inputs](./v15.22/stage_inputs.csv) · [Groups](./v15.22/stage_blocks.csv) · [Order](./v15.22/stage_order.csv) · [Direction](./v15.22/direction_checks.csv) · [Whole units](./v15.22/whole_fits.csv) · [Nearby amounts](./v15.22/nearby.csv) · [Collection controls](./v15.22/collector_checks.csv)

## Reproduce the checks

Keep all 95 CSVs and [check_snapshot.py](./v15.22/check_snapshot.py) together. Python 3.10 or later runs the checks offline. The first command includes the schedule search and whole-unit checks. The second includes finer quantity grids, the sensitivity panels and the earlier exhaustive offset search.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

[File hashes](./v15.22/SHA256SUMS.txt) · [Price stages](./v15.22/stage_check.csv) · [Row order](./v15.22/row_order.csv) · [Monthly indices](./v15.22/k_months.csv) · [Formulas](./v15.22/k_rules.csv) · [Ranges](./v15.22/k_ranges.csv)

[Printed reports](./v15.22/report_check.csv) · [Filing controls](./v15.22/row_checks.csv) · [Progress charts](./v15.22/progress.csv) · [Office traces](./v15.22/office_trace.csv) · [Attachments](./v15.22/attachment_checks.csv) · [Offset limits](./v15.22/offset_limits.csv) · [Account changes](./v15.22/account_checks.csv) · [Monthly observations](./v15.22/office_periods.csv)

[Benchmark](./v15.22/benchmark.csv) · [Details](./v15.22/verified.csv) · [Decisions](./v15.22/recovery.csv) · [Coded filings](./v15.22/bids.csv) · [Disputes](./v15.22/conflicts.csv) · [Context](./v15.22/context.csv) · [List gaps](./v15.22/gaps.csv) · [Register](./v15.22/registers.csv) · [Annual comparison](./v15.22/annual.csv) · [Agreements](./v15.22/agreements.csv) · [Four open cases](./v15.22/followup.csv) · [Archive comparison](./v15.22/field_audit.csv)

All 86 earlier tables are unchanged from v15.21. The new checks use the published comparison fields. Repeating the extraction requires the workbook, annual files, service responses, buyer documents and office reports. Recomputing these checks establishes internal consistency. Source authentication requires the underlying records.

For a separate source check, place the 20 ACT files named in the manifest in one directory named ACT. Run `python3 check_snapshot.py --act-dir ACT` from the version folder. The verifier checks file hashes before reading the archived records. Record numbers start at one after the header. Keep source downloads private. This optional check covers the selected archive files only. It cannot verify a native receipt or reproduce the full search for an absent project.

To check the annual sources locally, place all 12 original [fiscal 2566 CSVs](https://data.go.th/dataset/cdg-contract-2566) in a folder named `FY2566` inside the version folder. Keep the filenames listed in the [annual file index](./v15.22/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566` from the version folder. This checks file hashes, recounts the Excise records and tests the six contract references and the row 26 alternative. It does not repeat the education workbook search. Checking the visual readings still requires the scanned pages.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/) · [15.12](./v15.12/) · [15.13](./v15.13/) · [15.14](./v15.14/) · [15.15](./v15.15/) · [15.16](./v15.16/) · [15.17](./v15.17/) · [15.18](./v15.18/) · [15.19](./v15.19/) · [15.20](./v15.20/) · [15.21](./v15.21/) · [15.22](./v15.22/)
