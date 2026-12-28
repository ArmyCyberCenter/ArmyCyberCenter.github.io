# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.21/) · [Compare two rows](https://probing.you/PGE/v15.21/#review21) · [Search nearby years](https://probing.you/PGE/v15.21/#years21) · [Test monthly balances](https://probing.you/PGE/v15.21/#stocks21) · [Earlier buyer checks](https://probing.you/PGE/v15.21/#review20)

## What changed in v15.21 · 28 December 2026

### Which purchase does the record describe?

**Rows 14 and 61 share a signing date of 2023-04-28 and the same agreed amount.** Only one agency record in the annual files fits both values. Its project number points to row 14. Its supplier number, supplier label and subject point to row 61. Neither row agrees with its scheduled end date.

[![Rows 14 and 61 share a date and amount. C41 matches the project number on row 14 and the supplier number, label and subject on row 61. Neither end date matches.](./coverage.svg)](https://probing.you/PGE/v15.21/#review21)

To follow the comparison, open the [education buyer workbook](https://bict.moe.go.th/wp-content/uploads/2024/04/รายงานสรุปผลการจัดซื้อจัดจ้างหรือการจัดหาพัสดุ.xls) and find rows 14 and 61. In the [annual files](https://data.go.th/dataset/cdg-contract-2566), look in part 1 at data record 178,337, counting the first record after the header as one. We call that candidate **C41**. Its project number, signing date and exact amount locate one contract line in the [DGA spending service](https://govspending.data.go.th/search).

| Field compared with C41 | Row 14 | Row 61 |
|---|---|---|
| Project number | Same | Different |
| Full supplier number | Different | Same |
| Supplier label after normalization | Different | Same |
| Annual title contains the entire workbook subject | No | Yes |
| Scheduled end date | Different | Different |

The original search used the project number printed on each row. For row 61 that search returned a different signing date and amount. Searching by date and amount instead makes C41 visible on **both** rows. A unique result in one file can still have two possible counterparts in another. We leave both records unchanged. An original agreement or a buyer register linking the purchase to its project and supplier could distinguish them.

### How often do the fields disagree?

We searched 15,315 records for the education ministry’s permanent secretary office across all 12 parts of fiscal 2566. We matched the signing date and compared the workbook amount with the annual contract budget to the satang. We checked the DGA agreed amount separately. Of 219 workbook rows, **97 have no candidate, 121 have one and one has three**. That gives 124 pairings with 120 distinct candidates. Across all pairings, 32 project numbers agree and 92 differ.

For the 121 rows with a single candidate, we then checked three more conditions together. The full supplier number must agree, the supplier labels must agree and the annual title must contain the complete workbook subject. For text we normalize Unicode, lowercase letters and remove whitespace. We compare supplier fields only when both numbers have the required format and the service flags neither an individual nor a consortium. Unavailable comparisons cannot count as agreement. Even a complete short subject can occur in unrelated titles.

| Single candidate | All three conditions met | Other outcomes | Rows |
|---|---:|---:|---:|
| Same project number | 3 | 29 | 32 |
| Different project number | 25 | 64 | 89 |
| **Total** | **28** | **93** | **121** |

Among those **25** with a different project number and all three conditions met, 23 have a date and amount unique within the workbook. Only **row 63** also agrees on the end date. Its workbook project number repeats. We chose these comparisons after seeing the records. They give leads for checking originals and cannot establish a correction rate.

[Annual file coverage](./v15.21/agency_parts.csv) · [All 219 rows](./v15.21/selection_controls.csv) · [All 124 pairings](./v15.21/pair_candidates.csv)

### Does a wider year search help?

Keep the original project numbers and vary only the fiscal year. Of 180 distinct workbook numbers, 105 returned records for 2566. Another 47 returned records for 2565 and four for 2567. The remaining 24 returned none in the three years. A blank response tells us only what this search returned.

Of the **51 additional responses**, 50 contained one contract line and one contained three. Two of the 50 correspond to repeated workbook numbers. That leaves **48 new comparisons** with one workbook row and one contract line. Eight agree on amount. **None agrees on signing date.**

| Outcome across all three years | Workbook rows |
|---|---:|
| Repeated project number, set aside first | 68 |
| One contract in the stated year | 79 |
| One contract in a neighboring year | 48 |
| Multiple contract lines | 1 |
| No result | 23 |
| **Total** | **219** |

The [year search](./v15.21/year_window.csv) includes four separate checks for Bua Yai, Ban Phue, Sa Kaeo and toner. Each returned a record only in its stated year. Join the [workbook outcomes](./v15.21/window_controls.csv) by project tag, then use the workbook row to compare with the candidate search. Fiscal years use the Buddhist calendar. Full dates use the Gregorian calendar.

### Can every month-end balance agree and still leave the amount open?

**Bua Yai and Phimai.** Assume these two projects account for every change in four office accounts from October 2018 through October 2019. Combine construction in progress, structures and both clearing accounts, treating credits as negative. Subtract the opening balance. The resulting series rises in nine months and stays flat in four.

Assign whole draft stages to the increases. Place each final stage in the reported delivery month and allow other stages out of order. Permit reductions in at most two groups for Bua Yai and one for Phimai. **23 paired schedules fit all 13 closings.** Specifying which project takes each reduction gives 37 cases.

In cases 27–29, December 2018 combines a 10% Bua Yai stage and a 20% Phimai stage. Moving one satang of the shortfall from one project to the other leaves every combined balance unchanged. That split alone spans all **41,018,901 possible Bua Yai totals**. Both the DGA amount and the lower amount in the printed e-GP report lie in that range. Fixing Phimai at its displayed price forces the Bua Yai printed price by subtraction. It would reuse a comparison value as an input.

If the projects cannot share a reduction in the same month, 24 totals remain. Neither displayed Bua Yai figure survives that test. Requiring seven positive months per project or enforcing draft order separately leaves no schedule. The count of possible totals gives no probability to either figure.

**Ban Phue.** Start with the October 2021 opening and require the September 2022 closing. With up to two reduced groups and the final stage last, construction alone fits at most nine of twelve closings. Adding construction clearing raises that to ten. All three best combined schedules omit March and either June or July. Two reproduce DGA after the first reduction. The closing already equals the printed amount, so every fit reproduces it.

The [balance readings](./v15.21/office_stocks.csv) come from 25 archived reports. Attempts to refresh the files failed. Use Khorat for the paired projects and Udon for Ban Phue. Look up each office and period in the [monthly observations](./v15.21/office_periods.csv) to find the source link. The [schedules](./v15.21/stock_paths.csv) contain one row per period and case. An `x` marks an omitted closing and a zero marks a retained flat month in the Ban Phue series. The [twelve tests](./v15.21/amount_stocks.csv) show how changing the assumptions affects each result.

Office accounts lack project identifiers. Coverage and posting months remain assumptions. Delivery dates cannot establish journal dates. Resolving the differences requires signed changes, executed installment terms and project records linking inspections, postings, reversals and settlements. The arithmetic cannot confirm payment or loss.

## What changed in v15.20 · 28 December 2026

The sections below summarize the [v15.20 report](https://probing.you/PGE/v15.20/) and earlier work. The original guide is `PGE/README.md` at commit `d0ae4e08ef20b999883b017ba2fa20de088ac53b`. The table links below open the same data in v15.21.

### Which supplier number appears on the same purchase?

In the fiscal 2566 education workbook, 21 of 79 single-row, single-contract comparisons agree on signing date and amount. Of these, 18 also agree on supplier number. The exceptions are rows 14, 52 and 55.

Two software purchases, rows 52 and 55, carry the earlier registration number in the workbook and the later one in DGA. Both signing dates and all four scheduled end dates precede the later registration on 12 May 2023. Scheduled dates cannot confirm delivery.

A [six-lot notice](https://drive.google.com/file/d/1kBdtj8YU5ZIZ3SpeX3NuzuqntsKl1Mhm/preview) dated 3 April 2023 uses the earlier name. The buyer, subject, invitation date and total agree with the DGA record showing the later number. The notice lacks a central project number and supplier number. These purchases cannot identify the unnamed toner filer.

[Workbook rows](./v15.21/buyer_review.csv) · [Three comparisons](./v15.21/buyer_pairs.csv) · [Sources and hashes](./v15.21/buyer_sources.csv)

### Can a date predict the displayed name?

Of 147 toner comparison rows with a verified name and number pairing, 13 signing days show both names. Even a separate majority choice for each day misses at least 15 rows. The best single cutoff misses 31. Using the registration date misses 33.

Holding out one project-year at a time and abstaining when the best cutoffs disagree gives 89 correct, 54 wrong and four abstentions. Sa Kaeo gives 28 correct and two abstentions. These selected records cannot measure nationwide accuracy.

[Four date fields](./v15.21/date_fields.csv) · [Results with and without the number check](./v15.21/date_rules.csv)

### How much does an exact total narrow the search?

We followed one debit or credit line with at most one switch, required seven positive months and assigned each draft stage once. We knew the comparison amounts when choosing the rules.

At Bua Yai, 120 monthly series fit the draft and reproduce DGA. One also matches print. At Ban Phue, a fit requires an unverified guarantee deduction in September 2022. At Phimai, two series match both totals with different final months. These tests follow individual account movements. The v15.21 tests combine balances across accounts.

[Monthly entries](./v15.21/office_choices.csv) · [Ten account tests](./v15.21/amount_choices.csv) · [Matching examples](./v15.21/amount_witnesses.csv)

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

The [31 annual file parts](./v15.21/fiscal_review.csv) contain 14,572,799 records. We excluded 39 with a different fiscal year. A new request for [registry data](https://opendata.dbd.go.th/th/dataset/dataset_11_03) returned HTTP 403. We used files verified on 27 December 2026.

Rounding the earlier toner number to the nearest million gives a value shared by 284 other labels. Within each project-year, signing date and amount located one service line per row. The full number and normalized name agreed with a registry entry in 177 rows. One row dated 2023-03-23 agreed on name alone and remains unattributed. Shared sources cannot date a name change.

[Project-year tags](./v15.21/form_timing.csv) · [Service lines](./v15.21/service_sample.csv) · [Rounded numbers](./v15.21/display_groups.csv)

### Can two starting amounts reproduce both published totals?

Bua Yai and Ban Phue each fit both the award and twice the award when arbitrary positive whole percentages sum to 100. Both doubled awards exceed budget. Among fits with the fewest reduced groups, the budget limit leaves only the award.

[Percentage tests](./v15.21/amount_relaxation.csv)

### Does recovering the award recover a missing amount?

The award was the sole best start in all 23 single and 78 paired omissions. For a single hidden share, eight answers were uniquely correct, ten included the answer in a tie and five missed. Among 762 partial sets, 650 uniquely recovered the award, 105 tied and six missed. One lacked an unchanged visible group.

[Single omissions](./v15.21/amount_omissions.csv) · [All partial sets](./v15.21/amount_subsets.csv)

## What changed in v15.18 · 28 December 2026

### Can an award tell us the missing offer price?

**Winning offers equalled awards in 39 of 42 bids and exceeded them in three.** Every award fell below the other offer.

Toner has two qualifying filings and one visible offer. In 42 complete single-lot electronic bids with two qualifiers, we hid the marked winner’s price and compared the award with both prices. Selection may matter. The missing toner offer remains unknown.

A wider check hid the winning price on 245 comparable projects. In 219, the award was below every remaining offer. The hidden offer exceeded the award in 28 of those 219. The displayed offer may differ from the initial quotation.

[Price comparisons](./v15.21/hidden_prices.csv) · [Source documents and hashes](./v15.21/document_checks.csv)

### Can row order identify a filer?

Of 42 electronic bids, 12 matched the filing order and 30 matched the reverse. Across 249 projects with multiple filers, matching by position found 268 of 955 rows in order and 293 in reverse. A random order would average 249. Neither rule reliably links an offer to a filing.

[Row comparisons for all 274 registers](./v15.21/position_checks.csv)

### Can the office accounts reproduce the three published amounts?

For Bua Yai and Ban Phue, a first reduction from the award reproduces DGA and a second gives print. Reversing the reductions misses DGA. Phimai has one reduction. Allowing increases or rounding changes the number of tied solutions. Of 27 office reports checked again, 19 matched byte for byte and eight agreed through the last table.

[Reconstruction](./v15.21/amount_replay.csv) · [Rounding bounds for 23 groups](./v15.21/amount_bounds.csv) · [Office report checks](./v15.21/office_refresh.csv)

## What changed in v15.17 · 28 December 2026

### Can a monthly report tell us how many offers were filed?

**Six monthly rows show one offer name each, repeated under selection. Registers list two or three filings each.** Neither column shows separate prices or receipt links. Counts cannot establish missing bids. Toner row 94 leaves the date-only filer unknown.

Ten of 21 electronic bidding rows in the [buyer workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx) have project numbers in the filing register. Excluding two with a shared key and two with multiple amounts leaves six. Of the 15 listed entries, 14 passed.

In the [December report, page 11](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndkz/~edisp/uatucm493179.pdf#page=11), line 40 names one supplier for workbook row 65. The register lists three filings and marks two as passed. Four monthly reports show signing one day later than the service. The other two scans are less legible.

[Six page readings](./v15.21/monthly_reading.csv) · [All 12 reports and 61 pages](./v15.21/schedule_index.csv) · [Agency records by annual file](./v15.21/agency_scan.csv)

### What if one digit differs?

Of 218 unique workbook keys, 207 have exact matches and six of those also have one-digit alternatives with different amounts. Among the other 11, only row 26 has a one-digit alternative. Subject, method and amount agree. Matching the dates requires adding 57 years. The reference in the December report occurs 24 times in agency records. We leave row 26 unmatched.

[All 218 comparisons](./v15.21/key_checks.csv)

### How far do the construction files reach?

None of the 695 service project numbers appears in nine [CoST bidder files](https://data.go.th/dataset/egpcost-bidder). Only 561 have a response within the fiscal range. CoST covers a subset of construction work and these files lack filing receipts.

[CoST file counts and sources](./v15.21/cost_bids.csv)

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

[Date pairs and source positions](./v15.21/date_pairs.csv) · [Row selection](./v15.21/selection_log.csv) · [Twelve file hashes](./v15.21/annual_parts.csv)

### A company name and registration number can describe different dates

At Sa Kaeo the e-GP report pairs an earlier partnership number with a company name registered 55 days after the contract. No direct succession link was available. For toner, the public company registered two days after bidding. The award uses the earlier form. The printed contract shows the later name and number.

Neither Bua Yai nor Ban Phue appeared by project or contract control in 18 CoST project and contract files for fiscal years 2559–2567. Absence from those files cannot rule out a change.

[Registration timeline](./v15.21/legal_forms.csv) · [Construction source files](./v15.21/construction_files.csv)

The verifier checks dates and totals. Authentication requires source records.

## What changed in v15.15 · 27 December 2026

The service returned 713 contracts for 696 project-years across 695 projects. One project appears in two years and repeats its last contract. For three consortium projects, the two member amounts sum to the project total. Adding both levels counts the same value twice.

[Service responses](./v15.21/service_returns.csv) · [Contract entries](./v15.21/service_contracts.csv) · [Annual rows](./v15.21/annual_lines.csv) · [Seventeen source files](./v15.21/source_parts.csv) · [Document locators](./v15.21/source_checks.csv)

### How the results depend on the fields used

Among 562 project-year combinations in scope, 560 appeared in the annual files. Signing dates and amounts agreed in 559, falling to 400 when we also required the literal contract reference. Formatting may explain some differences. Of 657 responses marked *In Progress*, 627 had only end dates earlier than retrieval. The label cannot establish performance or acceptance.

The [2019 report, page 90](https://webdev.excise.go.th/annual-reports/2019/Resource/eBook/files/extfile/DownloadURL.pdf#page=90) and [2022 report, page 124](https://webdev.excise.go.th/annual-reports/2022/files/extfile/DownloadURL.pdf#page=124) contain possible matches by work, office and time. Their lists omit contract control numbers.

## Earlier roster evidence

The [ACT project archive](https://opendata.actai.co/dataset/ds_001_002) supplies a name for each of the eight Sa Kaeo filings. Row 1 matches the selected seller in the archived contract and the first name on the qualification list. The other seven names match seven printed offers, five with a matching identifier and two by displayed name alone. Repeated exports of the same filings count once.

The first public filing row shows only a date. The archive still leaves the offer link open. One toner filer remains unknown. Both cases need original filing logs and quotations linked by receipt.

[Row map](./v15.21/archived_slots.csv) · [Roles and duplicates](./v15.21/archived_roles.csv) · [Search coverage](./v15.21/archive_coverage.csv) · [Filings](https://opendata.actai.co/dataset/ds_001_007) · [Qualification](https://opendata.actai.co/dataset/ds_001_005) · [Collection](https://opendata.actai.co/dataset/ds_001_004)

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
* **Ban Phue.** The archived detail matches DGA to the satang. The retrieval date was 4 April 2022 in Thailand. The printed report shows completed delivery and a lower figure. The summary is 35 satang above the archived detail. That difference is separate from the gap between DGA and print.

Shared feeds cannot establish cause, approval, payment or effective date. Check signed changes, history and acceptance records.

[Field amounts in satang](./v15.21/contract_fields.csv) · [Source file manifest](./v15.21/source_files.csv) · [Combined archive](https://opendata.actai.co/dataset/ds_001_001) · [Awards](https://opendata.actai.co/dataset/ds_001_006)

## How much can a numerical match tell us?

We used office entries, draft shares and awards. Both contract totals were excluded from computation and known at selection.

All six Bua Yai patterns match print because selected debits sum to it. Ban Phue’s rounded net fits two gross totals one satang apart. October’s opening reuses data to select one. With minimum reductions and this opening check, the first reduction reproduces each DGA figure. Payments remain unverified.

[Candidate values](./v15.21/candidate_prices.csv) · [Opening balances](./v15.21/opening_pairs.csv) · [Drafts](./v15.21/drafts.csv) · [Estimate lines](./v15.21/estimate_lines.csv) · [Quantity checks](./v15.21/quantity_tests.csv)

[Schedule inputs](./v15.21/stage_inputs.csv) · [Groups](./v15.21/stage_blocks.csv) · [Order](./v15.21/stage_order.csv) · [Direction](./v15.21/direction_checks.csv) · [Whole units](./v15.21/whole_fits.csv) · [Nearby amounts](./v15.21/nearby.csv) · [Collection controls](./v15.21/collector_checks.csv)

## Reproduce the checks

Keep all 86 CSVs and [check_snapshot.py](./v15.21/check_snapshot.py) together. Python 3.10 or later runs the checks offline. The first command includes the schedule search and whole-unit checks. The second includes finer quantity grids, the sensitivity panels and the earlier exhaustive offset search.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

[File hashes](./v15.21/SHA256SUMS.txt) · [Price stages](./v15.21/stage_check.csv) · [Row order](./v15.21/row_order.csv) · [Monthly indices](./v15.21/k_months.csv) · [Formulas](./v15.21/k_rules.csv) · [Ranges](./v15.21/k_ranges.csv)

[Printed reports](./v15.21/report_check.csv) · [Filing controls](./v15.21/row_checks.csv) · [Progress charts](./v15.21/progress.csv) · [Office traces](./v15.21/office_trace.csv) · [Attachments](./v15.21/attachment_checks.csv) · [Offset limits](./v15.21/offset_limits.csv) · [Account changes](./v15.21/account_checks.csv) · [Monthly observations](./v15.21/office_periods.csv)

[Benchmark](./v15.21/benchmark.csv) · [Details](./v15.21/verified.csv) · [Decisions](./v15.21/recovery.csv) · [Coded filings](./v15.21/bids.csv) · [Disputes](./v15.21/conflicts.csv) · [Context](./v15.21/context.csv) · [List gaps](./v15.21/gaps.csv) · [Register](./v15.21/registers.csv) · [Annual comparison](./v15.21/annual.csv) · [Agreements](./v15.21/agreements.csv) · [Four open cases](./v15.21/followup.csv) · [Archive comparison](./v15.21/field_audit.csv)

The 78 earlier tables are unchanged from v15.20. The new checks use the published comparison fields. Repeating the extraction requires the workbook, annual files, service responses and office reports. Recomputing these checks establishes internal consistency. Source authentication requires the underlying records.

For a separate source check, place the 20 ACT files named in the manifest in one directory named ACT. Run `python3 check_snapshot.py --act-dir ACT` from the version folder. The verifier checks file hashes before reading the archived records. Record numbers start at one after the header. Keep source downloads private. This optional check covers the selected archive files only. It cannot verify a native receipt or reproduce the full search for an absent project.

To check the annual sources locally, place all 12 original [fiscal 2566 CSVs](https://data.go.th/dataset/cdg-contract-2566) in a folder named `FY2566` inside the version folder. Keep the filenames listed in the [annual file index](./v15.21/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566` from the version folder. This checks file hashes, recounts the Excise records and tests the six contract references and the row 26 alternative. It does not repeat the education workbook search. Checking the visual readings still requires the scanned pages.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/) · [15.12](./v15.12/) · [15.13](./v15.13/) · [15.14](./v15.14/) · [15.15](./v15.15/) · [15.16](./v15.16/) · [15.17](./v15.17/) · [15.18](./v15.18/) · [15.19](./v15.19/) · [15.20](./v15.20/) · [15.21](./v15.21/)
