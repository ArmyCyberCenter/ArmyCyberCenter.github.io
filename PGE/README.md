# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.20/) · [Buyer records](https://probing.you/PGE/v15.20/#review20) · [Date tests](https://probing.you/PGE/v15.20/#clock20) · [Office accounts](https://probing.you/PGE/v15.20/#model20) · [Registration dates](https://probing.you/PGE/v15.20/#review19)

## What changed in v15.20 · 28 December 2026

### Which supplier number appears on the same purchase?

**Two software purchases match on project number, signing date and agreed amount.** The [education technology centre’s workbook](https://bict.moe.go.th/wp-content/uploads/2024/04/รายงานสรุปผลการจัดซื้อจัดจ้างหรือการจัดหาพัสดุ.xls) gives the earlier registration number in each case. [DGA](https://govspending.data.go.th/search) gives the later one. Both signing dates and all four scheduled end dates precede the later registration on 12 May 2023.

[![Two software purchases with matching signing dates and amounts but different supplier registration numbers](./coverage.svg)](https://probing.you/PGE/v15.20/#review20)

| Workbook row | Purchase | Signed | Workbook end | DGA end |
|---|---|---|---|---|
| 52 · T68 | Annual software licence | 2023-03-20 | 2023-04-20 | 2023-04-19 |
| 55 · T74 | Office software | 2023-03-22 | 2023-03-29 | 2023-04-21 |

The Ministry of Education workbook for fiscal 2566 has 219 rows and 180 project numbers. We set aside 68 rows with repeated numbers and 72 with no contract returned for that year. Of 79 single-row, single-contract pairs, 21 agree on signing date and amount. Registration numbers agree in 18. Only rows 52 and 55 show the earlier and later numbers in the toner study. The difference on row 14 remains unexplained. We left 17 malformed or impossible end dates unresolved. Scheduled dates cannot confirm delivery. Among the 28 rows displaying the later name before registration, only these two software purchases also have DGA end dates before registration.

The [Kanchanaburi education district](https://kaned3.go.th/) published a [two-page award notice](https://drive.google.com/file/d/1kBdtj8YU5ZIZ3SpeX3NuzuqntsKl1Mhm/preview) for teaching computers (T56). The notice, dated 3 April 2023, uses the earlier name. The buyer, subject, invitation date and sum of six lots agree with DGA, which shows the later number. The notice lacks a central project number and supplier number. All three comparisons concern other purchases. They cannot date a record change or identify the unnamed toner filer.

[Workbook rows](./v15.20/buyer_review.csv) · [Three comparisons](./v15.20/buyer_pairs.csv) · [Sources and hashes](./v15.20/buyer_sources.csv)

### Can a date predict the displayed name?

Predict the earlier name before a cutoff and the later name from that day onward. Among 147 rows in the toner comparison where the service name and full number match a reference record, **13 signing days show both names**. Choosing the majority separately each day misses at least 15 rows. The best single cutoff misses 31, compared with 33 using the registration date.

Holding out each project-year in turn, we refit on the remaining rows and abstain when the best cutoffs disagree. Signing dates give 89 correct, 54 wrong and four abstentions. In Sa Kaeo a cutoff fits all 30 rows together, and the holdout test gives 28 correct and two abstentions. Notice dates cover only 115 and 28 rows respectively. Signing, transaction and scheduled end dates cover every row. A smaller error count on fewer rows can mislead. These selected records cannot measure nationwide accuracy.

[Four date fields](./v15.20/date_fields.csv) · [Results with and without the number check](./v15.20/date_rules.csv)

### How much does an exact total narrow the search?

At **Bua Yai**, 120 monthly series fit the draft and reproduce DGA. All share the first six positive amounts. Only one also matches print. Switching in either September or October gives that series because both September entries are zero. At **Ban Phue**, no series fits until we model a September 2022 guarantee deduction. Three choices then give one matching series. The deduction remains unverified. At **Phimai**, two series match both totals and have their last positive entries in different months.

We follow one debit or credit line with at most one switch between months. A missing line cannot supply a zero. We assign each draft stage once to a nonempty group, keeping the last stage in the final group. We require seven positive months, the earlier windows and awards, and at most two reductions (one for Phimai). Ban Phue retains two related opening observations and assumes a 90% net rounded half up to whole satang. Other entries count as gross. We compare DGA after the first reduction and print after all reductions. One allocation must match both totals. We knew the totals when we chose the rules. Office accounts lack project keys. Neither discrepancy is resolved.

A separate test keeps earlier choices fixed and replaces the final month with one movement or the difference between two. At Ban Phue, none of 113 single entries fits the draft. Four pairs give the same answer through two different calculations. At Bua Yai, 4,097 distinct series from differences fit the draft and DGA. None matches print.

[Monthly entries](./v15.20/office_choices.csv) · [Ten account tests](./v15.20/amount_choices.csv) · [Matching examples](./v15.20/amount_witnesses.csv)

## What changed in v15.19 · 28 December 2026

The sections below summarize the [v15.19 report](https://probing.you/PGE/v15.19/) and prior versions. The original guide is `PGE/README.md` at commit `9053bb9d3b31f515d21c3644831f82f6702c15e5`.

### Does the name shown today date back to signing?

**Of 96 rows showing the later toner supplier name, 28 predate its registration.** The earlier name also appears after that date in five rows. Sa Kaeo has two such rows.

| Comparison | Later registration | Name shown | Signed before | Signed after |
|---|---|---|---:|---:|
| Toner | 2023-05-12 | Earlier | 47 | 5 |
| Toner | 2023-05-12 | Later | 28 | 68 |
| Sa Kaeo | 2019-11-14 | Earlier | 19 | 2 |
| Sa Kaeo | 2019-11-14 | Later | 0 | 9 |

No signing fell on the registration day. These **178 contract rows cover 174 project-year pairs**. We searched for four known names within selected fiscal years. The results cannot describe all projects.

We checked fiscal years [2562](https://data.go.th/dataset/cgd-contract-2562) and [2563](https://data.go.th/dataset/cgd-contract-2563) for Sa Kaeo and [2566](https://data.go.th/dataset/cdg-contract-2566) for toner. The [31 annual file parts](./v15.20/fiscal_review.csv) contain 14,572,799 records. We excluded 39 whose year differed from the file year. We normalized Unicode, case and whitespace and verified the hashes of the [registry records](https://opendata.dbd.go.th/th/dataset/dataset_11_03) checked on 27 December 2026. A fresh request returned HTTP 403. Current registry status remains unverified.

### What does the full number add?

Some annual files show rounded numbers in scientific notation. Rounding the earlier toner registration number to the nearest million gives a value shared by 284 other company or partnership labels. Spelling variants may refer to the same entity.

Within each project and year, the signing date and exact agreed amount matched one [DGA service](https://govspending.data.go.th/search) line per row. **The full registration number and normalized name matched the registry record in 177 rows.** One comparison dated **2023-03-23** matched the earlier toner name but had a different number. We include it only in the name count and leave it unattributed.

The two publications may share a source. Neither dates a name update or establishes the name used at filing. Both receipt links remain open.

Each [project-year](./v15.20/form_timing.csv) has one tag. Join [service checks](./v15.20/service_sample.csv) by fiscal year, part and row, counting from one after the header. Two additional rows recheck earlier responses for Bua Yai and Ban Phue. The [overlap table](./v15.20/display_groups.csv) counts rows matching both name and rounded number.

### Can two starting amounts reproduce both published totals?

For Bua Yai and Ban Phue, **the award and twice the award** both fit if we allow any positive whole percentages totaling 100. Each gives the DGA figure after the first reduction and the printed total after all reductions. Each doubled award exceeds its project budget.

We kept the gross amounts fixed and required exact satang shares. Among fits reducing the fewest groups, the budget limit leaves only the recorded award as a start. Three percentage patterns remain for Bua Yai and five for Ban Phue. Only one per office matches DGA. Phimai has one fit throughout.

[Percentage tests](./v15.20/amount_relaxation.csv)

### Does recovering the award recover a missing amount?

The award was the sole best start in all 23 single and 78 paired omissions. For one hidden share, eight answers were uniquely correct, ten included the answer in a tie and five missed.

We hid gross amounts, preserved positions and minimized visible reductions without a budget cap. Every group received a stage, each stage appeared once and the final stage stayed last. The award served only for scoring.

Of 762 partial sets, 650 uniquely recovered the award, 105 tied and six missed. One lacked an unchanged visible group to infer a start.

Selection used known totals and two linked Ban Phue opening balances. The unkeyed office entries cannot verify changes or payments.

[Single omissions](./v15.20/amount_omissions.csv) · [All partial sets](./v15.20/amount_subsets.csv)

## What changed in v15.18 · 28 December 2026

### Can an award tell us the missing offer price?

**Winning offers equalled awards in 39 of 42 bids and exceeded them in three.** Every award fell below the other offer.

Toner has two qualifying filings and one visible offer. In 42 complete single-lot electronic bids with two qualifiers, we hid the marked winner’s price and compared the award with both prices. Selection may matter. The missing toner offer remains unknown.

The award notices for [Network](https://www.excise.go.th/excise2017/NEWS/BID_NEWS/AUCTION_NEWS/2562/UATUCM371305), [Data lake](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzk5/~edisp/uatucm399503.pdf) and [Revenue](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nde4/~edisp/uatucm418508.pdf) match the procurement records on buyer, subject and award. They leave open whether the displayed offer was the initial quotation and why the figures differ.

Of 274 registers, three cover multiple lots and two lack confirmed filing links. Of the remaining 269, two have no winner marked and two lack displayed prices. Removing 20 single-filer projects from the 265 price checks leaves 245 comparisons. In 219, the award fell below every remaining offer. The hidden offer exceeded the award in 28 of those 219. We compared integer satang throughout.

[Price comparisons](./v15.20/hidden_prices.csv) · [Source documents and hashes](./v15.20/document_checks.csv)

### Can row order identify a filer?

F1 denotes the first filing. F2 F1 maps the first offer to the second filing and the next offer to the first. We skipped empty placeholders and checked positional matches against displayed labels. Of 42 electronic bids, 12 matched in order and 30 in reverse.

| Projects with multiple filers | Rows matched | All rows matched | No rows matched |
|---|---:|---:|---:|
| Same order | 268 of 955 | 54 of 249 | 91 of 249 |
| Reverse order | 293 of 955 | 72 of 249 | 79 of 249 |

Random order predicts 249 matches, one per project. Neither order reliably links offers to filings. Sa Kaeo has eight known filers and one unlinked quotation. Toner has one unknown filer. Both need receipt references.

[Row comparisons for all 274 registers](./v15.20/position_checks.csv)

### Can the office accounts reproduce the three published amounts?

Bua Yai and Ban Phue start at the award. The first reduction reproduces DGA, both reproduce print and reversing them misses DGA. Phimai has one reduction.

| Office | Percentage sequences tested | Fewest reductions |
|---|---:|---:|
| Bua Yai | 13,183 | 2 |
| Ban Phue | 3,192 | 2 |
| Phimai | 10,035 | 1 |

We assigned each stage once to nonempty groups, fixing only the last stage in the final group. We required whole satang shares and minimized reductions without increases. Gross divided by unchanged share supplied possible starts. We scored against published totals afterward.

Each office had one best sequence and start, allowing multiple assignments. Allowing increases ties three patterns at Bua Yai and five at Ban Phue. Half-up rounding with a balancing final share ties five Bua Yai starts.

Bua Yai and Phimai use gross entries. Ban Phue’s half-up 90% net fits two gross totals one satang apart. October’s opening selects one using overlapping information. Office data lack project keys and were selected with totals known. Report order cannot date transactions. Both discrepancies remain open.

Of 27 office reports checked again, 19 matched byte for byte. The eight other pages matched through the end of the last table, including all 16 selected lines.

[Reconstruction](./v15.20/amount_replay.csv) · [Rounding bounds for 23 groups](./v15.20/amount_bounds.csv) · [Office report checks](./v15.20/office_refresh.csv)

## What changed in v15.17 · 28 December 2026

### Can a monthly report tell us how many offers were filed?

**Six monthly rows show one offer name each, repeated under selection. Registers list two or three filings each.** Neither column shows separate prices or receipt links. Counts cannot establish missing bids. Toner row 94 leaves the date-only filer unknown.

[Select a project](https://probing.you/PGE/v15.20/#review17) or open a scanned page below. For the project on workbook row 65, the register lists three filings and marks two as passed. Line 40 of the December report shows one offer name. Across all six projects, 14 of the 15 listed entries passed.

| Workbook row | Monthly report | Line | Listed | Passed | Signing date in report | Signing date in service |
|---:|---|---:|---:|---:|---|---|
| 65 | [2022-12, p. 11](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndkz/~edisp/uatucm493179.pdf#page=11) | 40 | 3 | 2 | 2022-12-29 | 2022-12-28 |
| 73 | [2023-02, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndg4/~edisp/uatucm488507.pdf#page=5) | 2 | 2 | 2 | 2023-02-07 | 2023-02-06 |
| 81 | [2023-03, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492250.pdf#page=5) | 1 | 3 | 3 | 2023-03-31 | 2023-03-30 |
| 94 | [2023-06, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nta0/~edisp/uatucm504680.pdf#page=4) | 2 | 2 | 2 | 2023-06-22 | 2023-06-22 |
| 96 | [2023-08, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntew/~edisp/uatucm510304.pdf#page=4) | 1 | 2 | 2 | 2023-08-09 | 2023-08-09 |
| 97 | [2023-09, p. 7](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nte1/~edisp/uatucm515560.pdf#page=7) | 1 | 3 | 3 | 2023-09-21 | 2023-09-20 |

Four reports show a signing date one day later than the [spending service](https://govspending.data.go.th/search). The two dates that agree come from the less legible June and August scans. The cause of the one-day differences remains open.

**How we chose the six.** Of 21 e-bidding rows in the [buyer workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx), ten have project numbers in the [filing register](./v15.20/registers.csv). Two share a project number and two others contain multiple amounts. Each remaining row has a single agreed amount that matches the annual file, service and award. Each of the six contract references occurs more than once in the agency files. Combining the reference with the e-bidding method gives a unique match for each of these six within those files.

[Six page readings](./v15.20/monthly_reading.csv) · [All 12 reports and 61 pages](./v15.20/schedule_index.csv) · [Agency records by annual file](./v15.20/agency_scan.csv)

### What if one digit differs?

The [project number check](https://probing.you/PGE/v15.20/#key17) compares 218 unique workbook keys with 1,947 keys in 1,955 agency rows. Six of 207 exact matches also have one-digit alternatives with different amounts.

Of the 11 unmatched rows, only **row 26** has a one-digit alternative. The alternative matches the normalized subject, purchasing method and agreed amount. Matching both dates requires adding 57 years to the workbook dates. The [December report, page 6, line 17](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndkz/~edisp/uatucm493179.pdf#page=6) shows the candidate contract reference, which occurs 24 times in the agency records. The workbook has no contract reference column. Row 26 remains unmatched and the published number stays unchanged.

[All 218 comparisons](./v15.20/key_checks.csv)

### How far do the construction files reach?

Nine [CoST bidder files](https://data.go.th/dataset/egpcost-bidder) for fiscal years 2559–2567 contain 11,497 rows covering 3,036 distinct projects. None of the 695 project numbers in the service comparison appears in those files. Only 561 of the 695 have a service response in that fiscal range, and CoST covers a subset of construction projects. The files contain no offer price or filing receipt reference. Absence from this collection cannot establish whether an offer was filed.

[CoST file counts and sources](./v15.20/cost_bids.csv)

## What changed in v15.16 · 27 December 2026

### One successful date adjustment fails on most other rows

The [buyer workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx) renders the signing and end dates for the toner purchase as 1966-06-22 and 1966-07-22 in cells Q94 and R94 of ซื้อ-จ้าง. The spending service and [fiscal 2566 annual contract files](https://data.go.th/dataset/cdg-contract-2566) show 2023-06-22 and 2023-07-22. See part one, data record 690. The test adds 57 to the displayed Gregorian year only. It leaves the source cells intact.

Of 223 project cells, one repeats a key internally, four share keys and eleven others lack service dates. All 207 remaining pairs match the annual files (12 parts, 5,585,085 records, 119 matches in part one and 88 elsewhere). Shared sources could explain agreement.

**Row 94 suggested the test, so it is excluded from the following 206 rows.** A comparison of years alone would accept 201. Complete calendar dates give a different result.

| Purchasing method | Both dates | End only | Signing only | Neither | Rows |
|---|---:|---:|---:|---:|---:|
| E-bidding | 7 | 4 | 3 | 2 | 16 |
| Selection | 27 | 3 | 4 | 0 | 34 |
| Specific | 29 | 120 | 0 | 6 | 155 |
| E-market | 1 | 0 | 0 | 0 | 1 |
| **All methods** | **64** | **127** | **7** | **8** | **206** |

No date pair matched unchanged or after adding 56 or 58 years. Check contracts individually. One e-market case cannot generalize. Of 207 amounts, 198 matched, six differed and three cells held multiple figures.

[Date pairs and source positions](./v15.20/date_pairs.csv) · [Row selection](./v15.20/selection_log.csv) · [Twelve file hashes](./v15.20/annual_parts.csv)

### A company name and registration number can describe different dates

Four [registration records](https://opendata.dbd.go.th/th/dataset/dataset_11_03) matched by exact number. Both earlier entities show converted status. We normalized Unicode and spaces and omitted names, addresses and numbers.

* **Sa Kaeo.** The e-GP report pairs the earlier partnership number with a name matching a limited company registered 55 days after the contract. The two public records supply no direct succession link. The archive names all eight filers. It still cannot link the date-only row to a confirmed quotation.
* **Toner.** The public company registered two days after bidding. The award notice uses the earlier form. The printed contract shows the later name and number together. The second filing identity remains unconfirmed.

### What the construction files can tell us

Neither Bua Yai nor Ban Phue appeared by project number or contract control in 18 CoST [project](https://data.go.th/dataset/egpcost) and [contract](https://data.go.th/dataset/egpcost-contract) files, fiscal years 2559–2567. These files do not contain paired old and new values. Absence cannot rule out a change. The [finance-system transition guide, page 7](https://www.pinkanakorn.or.th/wp-content/uploads/2022/09/7_แนวทางการขึ้นระบบงานบริหารการเงินการคลังNew-GFMIS-Thai.pdf#page=7) describes a purchase order comparison that could help if a transfer occurred. No transfer or amendment is inferred from the date of a data retrieval.

[Registration timeline](./v15.20/legal_forms.csv) · [Construction source files](./v15.20/construction_files.csv)

The verifier checks dates and totals. Authentication requires source records.

## What changed in v15.15 · 27 December 2026

The [spending service](https://govspending.data.go.th/search) returned 713 contracts for 696 project-years across 695 projects. Four cases explain the entire excess over counting one reported total per project.

* **One project crosses years.** The first response contains three contracts and the second repeats the last. The project total appears in both. The [2563 annual file](https://data.go.th/dataset/cgd-contract-2563) places the first two together. The [2564 annual file](https://data.go.th/dataset/cdg-contract-2564) lists only the last. Adding the entries from both responses counts the December contract twice.
* **Three consortium projects.** Two member rows sharing each consortium’s contract reference and signing date sum to its total. One member value is zero. Summing both levels doubles the amount.

A published project total may represent a member allocation. See [agreement checks](./v15.20/agreements.csv).

[Service responses](./v15.20/service_returns.csv) · [Contract entries](./v15.20/service_contracts.csv) · [Annual rows](./v15.20/annual_lines.csv) · [Seventeen source files](./v15.20/source_parts.csv) · [Document locators](./v15.20/source_checks.csv)

### How the results depend on the fields used

We checked part one for each Buddhist year 2561–2566 and all eleven parts for 2567. Dates are Gregorian. Sources may overlap.

| Comparison | Result |
|---|---:|
| Project and year combinations in scope | 562 |
| Found in the checked files | 560 |
| Same signing dates and amounts, retaining repeated pairs | 559 |
| Same pairs with the literal contract reference added | 400 |
| Outside the annual comparison, fiscal years 2568 and 2569 | 134 |

Two service keys are absent from all 2567 parts. Formatting may affect the 159 reference mismatches. Rechecking needs original strings and identifiers omitted here.

The [Excise workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntkw/~edisp/uatucm590740.xls) includes both missing keys in ITA-o13 (P for project, N for price). Row 74 gives the full agreement against a service member share. Row 97 matches the project total. Annual coverage stays unchanged.

Of the 657 responses marked *In Progress*, 627 have only listed end dates earlier than the day of retrieval. These labels cannot establish actual completion, late performance or acceptance.

### What the original documents establish

The [2019 annual report, page 90](https://webdev.excise.go.th/annual-reports/2019/Resource/eBook/files/extfile/DownloadURL.pdf#page=90) and [2022 report, page 124](https://webdev.excise.go.th/annual-reports/2022/files/extfile/DownloadURL.pdf#page=124) contain possible matches by work, office and time. Their lists give no contract control numbers. Relative to the financial year ends on pages 103 and 137, respectively, the e-GP delivery dates fall 16 days after for Bua Yai, 35 days before for Phimai and 21 days before for Ban Phue. The reporting cutoffs and delivery dates answer different questions. The two outstanding contract differences still require signed records or a documented correction.

The [Sa Kaeo conditions, page 6](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=6) and [toner conditions, page 7](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492335.pdf#page=7) distinguish absence from the document recipient register from omission of a name on the submitted offer. Neither follows from a blank field displayed later. Both original receipt links and one historical filer remain unconfirmed.

## Earlier roster evidence

The [ACT project archive](https://opendata.actai.co/dataset/ds_001_002) supplies a name for each of the eight Sa Kaeo filings. Row 1 matches the selected seller in the archived contract and the first name on the qualification list. The other seven names match seven printed offers, five with a matching identifier and two by displayed name alone. Repeated exports of the same filings count once.

The first public filing row shows only a date. Linking it requires a receipt reference. No price is assigned. Collection, filing, qualification, offer and contract are distinct events.

One toner filer remains unknown. None of 5,130 ACT filing files matched the project. The 2023 folder contains nine earlier filings. Both cases need original filing logs and quotations linked by receipt.

[Row map](./v15.20/archived_slots.csv) · [Roles and duplicates](./v15.20/archived_roles.csv) · [Search coverage](./v15.20/archive_coverage.csv) · [Filings](https://opendata.actai.co/dataset/ds_001_007) · [Qualification](https://opendata.actai.co/dataset/ds_001_005) · [Collection](https://opendata.actai.co/dataset/ds_001_004)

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

[Field amounts in satang](./v15.20/contract_fields.csv) · [Source file manifest](./v15.20/source_files.csv) · [Combined archive](https://opendata.actai.co/dataset/ds_001_001) · [Awards](https://opendata.actai.co/dataset/ds_001_006)

## How much can a numerical match tell us?

We used office entries, draft shares and awards. Both contract totals were excluded from computation and known at selection.

All six Bua Yai patterns match print because selected debits sum to it. Ban Phue’s rounded net fits two gross totals one satang apart. October’s opening reuses data to select one. With minimum reductions and this opening check, the first reduction reproduces each DGA figure. Payments remain unverified.

[Candidate values](./v15.20/candidate_prices.csv) · [Opening balances](./v15.20/opening_pairs.csv) · [Drafts](./v15.20/drafts.csv) · [Estimate lines](./v15.20/estimate_lines.csv) · [Quantity checks](./v15.20/quantity_tests.csv)

[Schedule inputs](./v15.20/stage_inputs.csv) · [Groups](./v15.20/stage_blocks.csv) · [Order](./v15.20/stage_order.csv) · [Direction](./v15.20/direction_checks.csv) · [Whole units](./v15.20/whole_fits.csv) · [Nearby amounts](./v15.20/nearby.csv) · [Collection controls](./v15.20/collector_checks.csv)


## Reproduce the checks

Keep all 78 CSVs and [check_snapshot.py](./v15.20/check_snapshot.py) together. Python 3.10 or later runs the checks offline. The first command includes the schedule search and whole-unit checks. The second includes finer quantity grids, the sensitivity panels and the earlier exhaustive offset search.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

[File hashes](./v15.20/SHA256SUMS.txt) · [Price stages](./v15.20/stage_check.csv) · [Row order](./v15.20/row_order.csv) · [Monthly indices](./v15.20/k_months.csv) · [Formulas](./v15.20/k_rules.csv) · [Ranges](./v15.20/k_ranges.csv)

[Printed reports](./v15.20/report_check.csv) · [Filing controls](./v15.20/row_checks.csv) · [Progress charts](./v15.20/progress.csv) · [Office traces](./v15.20/office_trace.csv) · [Attachments](./v15.20/attachment_checks.csv) · [Offset limits](./v15.20/offset_limits.csv) · [Account changes](./v15.20/account_checks.csv) · [Monthly observations](./v15.20/office_periods.csv)

[Benchmark](./v15.20/benchmark.csv) · [Details](./v15.20/verified.csv) · [Decisions](./v15.20/recovery.csv) · [Coded filings](./v15.20/bids.csv) · [Disputes](./v15.20/conflicts.csv) · [Context](./v15.20/context.csv) · [List gaps](./v15.20/gaps.csv) · [Register](./v15.20/registers.csv) · [Annual comparison](./v15.20/annual.csv) · [Agreements](./v15.20/agreements.csv) · [Four open cases](./v15.20/followup.csv) · [Archive comparison](./v15.20/field_audit.csv)

The 70 earlier tables are unchanged from v15.19. Recomputing these checks establishes internal consistency. Source authentication requires the underlying records.


For a separate source check, place the 20 ACT files named in the manifest in one directory named ACT. Run `python3 check_snapshot.py --act-dir ACT` from the version folder. The verifier checks file hashes before reading the archived records. Record numbers start at one after the header. Keep source downloads private. This optional check covers the selected archive files only. It cannot verify a native receipt or reproduce the full search for an absent project.

To check the annual sources locally, place all 12 original [fiscal 2566 CSVs](https://data.go.th/dataset/cdg-contract-2566) in a folder named `FY2566` inside the version folder. Keep the filenames listed in the [annual file index](./v15.20/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566` from the version folder. This checks file hashes, recounts the agency records and tests the six contract references and the row 26 alternative. Checking the visual readings still requires the scanned pages.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/) · [15.12](./v15.12/) · [15.13](./v15.13/) · [15.14](./v15.14/) · [15.15](./v15.15/) · [15.16](./v15.16/) · [15.17](./v15.17/) · [15.18](./v15.18/) · [15.19](./v15.19/) · [15.20](./v15.20/)
