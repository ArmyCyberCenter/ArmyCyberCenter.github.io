# PGE · Public procurement records

[Open the Thai and English report](https://probing.you/PGE/v15.19/) · [Compare names and dates](https://probing.you/PGE/v15.19/#review19) · [Change the percentages](https://probing.you/PGE/v15.19/#stress19) · [Hide amounts](https://probing.you/PGE/v15.19/#drop19) · [Test a hidden offer](https://probing.you/PGE/v15.19/#review18)

## What changed in v15.19 · 28 December 2026

### Does the name shown today date back to signing?

**Of 96 rows showing the later toner supplier name, 28 predate its registration.** The earlier name also appears after that date in five rows. Sa Kaeo has two such rows.

[![Supplier names before and after the later registration date for toner and Sa Kaeo](./coverage.svg)](https://probing.you/PGE/v15.19/#review19)

| Comparison | Later registration | Name shown | Signed before | Signed after |
|---|---|---|---:|---:|
| Toner | 2023-05-12 | Earlier | 47 | 5 |
| Toner | 2023-05-12 | Later | 28 | 68 |
| Sa Kaeo | 2019-11-14 | Earlier | 19 | 2 |
| Sa Kaeo | 2019-11-14 | Later | 0 | 9 |

No signing fell on the registration day. These **178 contract rows cover 174 project-year pairs**. We searched for four known names within selected fiscal years. The results cannot describe all projects.

We checked fiscal years [2562](https://data.go.th/dataset/cgd-contract-2562) and [2563](https://data.go.th/dataset/cgd-contract-2563) for Sa Kaeo and [2566](https://data.go.th/dataset/cdg-contract-2566) for toner. The [31 annual file parts](./v15.19/fiscal_review.csv) contain 14,572,799 records. We excluded 39 whose year differed from the file year. We normalized Unicode, case and whitespace and verified the hashes of the [registry records](https://opendata.dbd.go.th/th/dataset/dataset_11_03) checked on 27 December 2026. A fresh request returned HTTP 403. Current registry status remains unverified.

### What does the full number add?

Some annual files show rounded numbers in scientific notation. Rounding the earlier toner registration number to the nearest million gives a value shared by 284 other company or partnership labels. Spelling variants may refer to the same entity.

Within each project and year, the signing date and exact agreed amount matched one [DGA service](https://govspending.data.go.th/search) line per row. **The full registration number and normalized name matched the registry record in 177 rows.** One comparison dated **2023-03-23** matched the earlier toner name but had a different number. We include it only in the name count and leave it unattributed.

The two publications may share a source. Neither dates a name update or establishes the name used at filing. Both receipt links remain open.

Each [project-year](./v15.19/form_timing.csv) has one tag. Join [service checks](./v15.19/service_sample.csv) by fiscal year, part and row, counting from one after the header. Two additional rows recheck earlier responses for Bua Yai and Ban Phue. The [overlap table](./v15.19/display_groups.csv) counts rows matching both name and rounded number.

### Can two starting amounts reproduce both published totals?

For Bua Yai and Ban Phue, **the award and twice the award** both fit if we allow any positive whole percentages totaling 100. Each gives the DGA figure after the first reduction and the printed total after all reductions. Each doubled award exceeds its project budget.

We kept the gross amounts fixed and required exact satang shares. Among fits reducing the fewest groups, the budget limit leaves only the recorded award as a start. Three percentage patterns remain for Bua Yai and five for Ban Phue. Only one per office matches DGA. Phimai has one fit throughout.

[Percentage tests](./v15.19/amount_relaxation.csv)

### Does recovering the award recover a missing amount?

The award was the sole best start in all 23 single and 78 paired omissions. The hidden group’s share before reductions was **uniquely correct in only 8 of 23** single omissions. Ten included the correct amount among several answers. Five missed it.

We kept group positions, hid gross amounts and minimized reductions among visible groups without a budget cap. Each draft stage went into one group, every group had a stage and the last stage stayed in the last group. We used the award only to score results.

Across 762 ways to hide at least one amount and retain at least one, the award stood alone in 650 and tied in 105. Six produced only other starts. One allowed no unchanged visible group from which to calculate a start.

The original selection used known totals. Two Ban Phue groups share opening-balance information. Office entries lack project keys. Neither difference is resolved, and these tests cannot establish a contract change or payment.

[Single omissions](./v15.19/amount_omissions.csv) · [All partial sets](./v15.19/amount_subsets.csv)

## What changed in v15.18 · 28 December 2026

### Can an award tell us the missing offer price?

**In 39 of 42 electronic bids, the winning offer equalled the award. In three, it was higher.** In every project the award was lower than the other offer. Using the award as a substitute would have understated three winning offers.

The toner register shows two qualifying filings and one visible offer. To test what we could infer, we chose 42 other single-lot projects with two qualified filers, both prices visible and the winner marked. We hid the marked offer, compared the award with the other price, then revealed the hidden figure. Complete records may differ from incomplete ones. The missing toner price remains unknown.

The award notices for [Network](https://www.excise.go.th/excise2017/NEWS/BID_NEWS/AUCTION_NEWS/2562/UATUCM371305), [Data lake](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzk5/~edisp/uatucm399503.pdf) and [Revenue](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nde4/~edisp/uatucm418508.pdf) match the procurement records on buyer, subject and award. They leave open whether the displayed offer was the initial quotation and why the figures differ.

Of 274 registers, three cover multiple lots and two lack confirmed filing links. Of the remaining 269, two have no winner marked and two lack displayed prices. Removing 20 single-filer projects from the 265 price checks leaves 245 comparisons. In 219, the award fell below every remaining offer. The hidden offer exceeded the award in 28 of those 219. We compared integer satang throughout.

[Price comparisons](./v15.19/hidden_prices.csv) · [Source documents and hashes](./v15.19/document_checks.csv)

### Can row order identify a filer?

In the row comparison file, F1 means the first filing in that project. F2 F1 means the first offer maps to the second filing and the next maps to the first. After skipping empty placeholders, we paired offers with filings by position. We scored each pairing against the stored matches between displayed labels. Only 12 of the 42 electronic bids matched in the same order. The other 30 matched in reverse.

| Projects with multiple filers | Rows matched | All rows matched | No rows matched |
|---|---:|---:|---:|
| Same order | 268 of 955 | 54 of 249 | 91 of 249 |
| Reverse order | 293 of 955 | 72 of 249 | 79 of 249 |

A uniformly random ordering would yield one expected match per project, or 249 rows overall. Neither ordering reliably links a particular offer to its filing. **Two receipt links remain unverified.** The archive accounts for all eight Sa Kaeo filers. It cannot connect the date-only entry to a confirmed quotation. For toner, one of the two filers is still unknown. Both links need a shared receipt reference.

[Row comparisons for all 274 registers](./v15.19/position_checks.csv)

### Can the office accounts reproduce the three published amounts?

For Bua Yai and Ban Phue, the fitted starting amount matches the award. Subtracting the first reduction alone matches the spending service. Applying both reductions matches the printed contract. Starting with the last reduction misses the service figure in both projects. Phimai has just one reduction, so order makes no difference.

| Office | Percentage sequences tested | Fewest reductions |
|---|---:|---:|
| Bua Yai | 13,183 | 2 |
| Ban Phue | 3,192 | 2 |
| Phimai | 10,035 | 1 |

We grouped draft stages against selected office entries, using each stage once. Every group had to contain a stage. We kept the final stage in the last group and allowed the others to move. We required exact whole satang shares, allowed only reductions and minimized the number of groups reduced. Each unchanged group supplied a possible starting amount by dividing its gross value by its share. We compared the best fits with the published amounts afterward.

Each office had one best percentage sequence and starting amount. Several stage assignments can produce the same sequence. Allowing increases gives three tied patterns for Bua Yai and five for Ban Phue. Rounding each share half up and balancing the last gives five tied starting amounts for Bua Yai.

We treated the Bua Yai and Phimai entries as gross. For Ban Phue we assumed a 90% net amount rounded half up. Two gross totals one satang apart fit the observations. The October opening balance selects one, reusing information already in the calculation. The reports lack project keys and the totals were known when the entries were first selected. Report order cannot establish transaction dates. **Both discrepancies remain open.** The calculation cannot verify a change, its cause or a payment.

Of 27 office reports checked again, 19 matched byte for byte. The eight other pages matched through the end of the last table, including all 16 selected lines.

[Reconstruction](./v15.19/amount_replay.csv) · [Rounding bounds for 23 groups](./v15.19/amount_bounds.csv) · [Office report checks](./v15.19/office_refresh.csv)

## What changed in v15.17 · 28 December 2026

### Can a monthly report tell us how many offers were filed?

**Each of six project rows in the monthly reports shows one name in the offer column. The corresponding registers list two or three filings per project.** Within each row the same name appears in the selection column. The scans show no separate prices in those two columns and give no receipt reference linking a name to a particular filing. The counts alone cannot establish whether any bid is missing. For the toner purchase on row 94, the printed name cannot identify the filer in the entry that shows only a date.

[Select a project](https://probing.you/PGE/v15.19/#review17) or open a scanned page below. For the project on workbook row 65, the register lists three filings and marks two as passed. Line 40 of the December report shows one offer name. Across all six projects, 14 of the 15 listed entries passed.

| Workbook row | Monthly report | Line | Listed | Passed | Signing date in report | Signing date in service |
|---:|---|---:|---:|---:|---|---|
| 65 | [2022-12, p. 11](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndkz/~edisp/uatucm493179.pdf#page=11) | 40 | 3 | 2 | 2022-12-29 | 2022-12-28 |
| 73 | [2023-02, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndg4/~edisp/uatucm488507.pdf#page=5) | 2 | 2 | 2 | 2023-02-07 | 2023-02-06 |
| 81 | [2023-03, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492250.pdf#page=5) | 1 | 3 | 3 | 2023-03-31 | 2023-03-30 |
| 94 | [2023-06, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nta0/~edisp/uatucm504680.pdf#page=4) | 2 | 2 | 2 | 2023-06-22 | 2023-06-22 |
| 96 | [2023-08, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntew/~edisp/uatucm510304.pdf#page=4) | 1 | 2 | 2 | 2023-08-09 | 2023-08-09 |
| 97 | [2023-09, p. 7](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nte1/~edisp/uatucm515560.pdf#page=7) | 1 | 3 | 3 | 2023-09-21 | 2023-09-20 |

Four reports show a signing date one day later than the [spending service](https://govspending.data.go.th/search). The two dates that agree come from the less legible June and August scans. The cause of the one-day differences remains open.

**How we chose the six.** Of 21 e-bidding rows in the [buyer workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx), ten have project numbers in the [filing register](./v15.19/registers.csv). Two share a project number and two others contain multiple amounts. Each remaining row has a single agreed amount that matches the annual file, service and award. Each of the six contract references occurs more than once in the agency files. Combining the reference with the e-bidding method gives a unique match for each of these six within those files.

[Six page readings](./v15.19/monthly_reading.csv) · [All 12 reports and 61 pages](./v15.19/schedule_index.csv) · [Agency records by annual file](./v15.19/agency_scan.csv)

### What if one digit differs?

Each of 218 workbook rows contains a single project number that occurs only once in the workbook. The [project number check](https://probing.you/PGE/v15.19/#key17) compares those numbers with 1,947 distinct project numbers in the agency’s 1,955 annual records. Of the 207 rows with an exact match, six also have a one-digit alternative. Each alternative has a different agreed amount.

Of the 11 unmatched rows, only **row 26** has a one-digit alternative. The alternative matches the normalized subject, purchasing method and agreed amount. Matching both dates requires adding 57 years to the workbook dates. The [December report, page 6, line 17](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndkz/~edisp/uatucm493179.pdf#page=6) shows the candidate contract reference, which occurs 24 times in the agency records. The workbook has no contract reference column. Row 26 remains unmatched and the published number stays unchanged.

[All 218 comparisons](./v15.19/key_checks.csv)

### How far do the construction files reach?

Nine [CoST bidder files](https://data.go.th/dataset/egpcost-bidder) for fiscal years 2559–2567 contain 11,497 rows covering 3,036 distinct projects. None of the 695 project numbers in the service comparison appears in those files. Only 561 of the 695 have a service response in that fiscal range, and CoST covers a subset of construction projects. The files contain no offer price or filing receipt reference. Absence from this collection cannot establish whether an offer was filed.

[CoST file counts and sources](./v15.19/cost_bids.csv)

## What changed in v15.16 · 27 December 2026

### One successful date adjustment fails on most other rows

The [buyer workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntm5/~edisp/uatucm539068.xlsx) renders the signing and end dates for the toner purchase as 1966-06-22 and 1966-07-22 in cells Q94 and R94 of ซื้อ-จ้าง. The spending service and [fiscal 2566 annual contract files](https://data.go.th/dataset/cdg-contract-2566) show 2023-06-22 and 2023-07-22. See part one, data record 690. The test adds 57 to the displayed Gregorian year only. It leaves the source cells intact.

Of 223 populated project fields, one repeats a key inside a cell and four share a key with another row. Eleven other rows lack a service date pair under that year. This leaves 207 comparisons. The 12 annual files contain 5,585,085 data records. All 207 service date pairs appear identically in these files, including 119 in the first part and 88 across the others. The publications may share an upstream source. The annual files cannot independently certify that a date represents the actual event.

**Row 94 suggested the test, so it is excluded from the following 206 rows.** A comparison of years alone would accept 201. Complete calendar dates give a different result.

| Purchasing method | Both dates | End only | Signing only | Neither | Rows |
|---|---:|---:|---:|---:|---:|
| E-bidding | 7 | 4 | 3 | 2 | 16 |
| Selection | 27 | 3 | 4 | 0 | 34 |
| Specific | 29 | 120 | 0 | 6 | 155 |
| E-market | 1 | 0 | 0 | 0 | 1 |
| **All methods** | **64** | **127** | **7** | **8** | **206** |

Without adjusting the year or when adding 56 or 58, no complete date pair matched. The single e-market row cannot establish a general success rate. Check individual contracts before changing any date. The separate amount comparison across all 207 rows found 198 matching single amounts, six different single amounts and three cells with multiple figures. The comparison alone does not explain any difference.

[Date pairs and source positions](./v15.19/date_pairs.csv) · [Row selection](./v15.19/selection_log.csv) · [Twelve file hashes](./v15.19/annual_parts.csv)

### A company name and registration number can describe different dates

Four [registration records](https://opendata.dbd.go.th/th/dataset/dataset_11_03) were checked by exact registration number. Each earlier entity has a converted status. Names were compared after normalizing Unicode and whitespace. The public table omits supplier names, addresses and numbers.

* **Sa Kaeo.** The e-GP report pairs the earlier partnership number with a name matching a limited company registered 55 days after the contract. The two public records supply no direct succession link. The archive names all eight filers. It still cannot link the date-only row to a confirmed quotation.
* **Toner.** The public company registered two days after bidding. The award notice uses the earlier form. The printed contract shows the later name and number together. The second filing identity remains unconfirmed.

### What the construction files can tell us

Neither Bua Yai nor Ban Phue appeared by project number or contract control in 18 CoST [project](https://data.go.th/dataset/egpcost) and [contract](https://data.go.th/dataset/egpcost-contract) files, fiscal years 2559–2567. These files do not contain paired old and new values. Absence cannot rule out a change. The [finance-system transition guide, page 7](https://www.pinkanakorn.or.th/wp-content/uploads/2022/09/7_แนวทางการขึ้นระบบงานบริหารการเงินการคลังNew-GFMIS-Thai.pdf#page=7) describes a purchase order comparison that could help if a transfer occurred. No transfer or amendment is inferred from the date of a data retrieval.

[Registration timeline](./v15.19/legal_forms.csv) · [Construction source files](./v15.19/construction_files.csv)

The verifier recomputes the date outcomes from the supplied fields. It checks the reported selection, timing and coverage totals. Source extraction, registration identity, signed instruments and actual payments require the underlying records.

## What changed in v15.15 · 27 December 2026

The [government spending service](https://govspending.data.go.th/search) returned 713 contract entries in 696 project and fiscal-year queries covering 695 projects. Summing every entry **overstates the total** relative to counting one reported value per project. Four examples account for the entire difference. This is a counting error that can arise when reading the exports.

* **One project crosses years.** The first response contains three contracts and the second repeats the last. The project total appears in both. The [2563 annual file](https://data.go.th/dataset/cgd-contract-2563) places the first two together. The [2564 annual file](https://data.go.th/dataset/cdg-contract-2564) lists only the last. Adding the entries from both responses counts the December contract twice.
* **Three projects combine a whole with its parts.** For each, the service flags one consortium row. Two additional rows share its contract reference and signing date. Their sum equals the consortium figure. One component has a recorded value of zero. Adding both levels doubles each joint total. The interactive comparison shows each amount.

The calculation counts each reported project total once. It measures the published field in this panel. It does not settle whether that field represents the entire contract in every case. See the [previous agreement checks](./v15.19/agreements.csv) for examples of member allocations.

[Service responses](./v15.19/service_returns.csv) · [Contract entries](./v15.19/service_contracts.csv) · [Annual rows](./v15.19/annual_lines.csv) · [Seventeen source files](./v15.19/source_parts.csv) · [Document locators](./v15.19/source_checks.csv)

### How the results depend on the fields used

We checked the first official annual CSV for each fiscal year from 2561 through 2566 and all eleven parts for 2567. The service and files may share upstream records. These fiscal years use Buddhist Era labels. Dates in the new tables are Gregorian.

| Comparison | Result |
|---|---:|
| Project and year combinations in scope | 562 |
| Found in the checked files | 560 |
| Same signing dates and amounts, retaining repeated pairs | 559 |
| Same pairs with the literal contract reference added | 400 |
| Outside the annual comparison, fiscal years 2568 and 2569 | 134 |

Two project keys appear in the service but are absent from all eleven 2567 parts. The coverage panel lists both keys. A missing key is a coverage limit. For the 159 cases that match until the reference is added, formatting alone can change a comparison. The extract leaves out original reference strings and supplier identifiers. The reference result is a recorded observation. Repeating it requires the source publications.

A separate [Excise Department workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntkw/~edisp/uatucm590740.xls) contains **both missing project keys** in the ITA-o13 worksheet. Compare column P against the project number and column N against the agreed price. Row 74 records the full agreement while the service reports a member allocation. Row 97 agrees with the project total. This buyer record supplies a separate comparison. It leaves the annual CSV coverage count unchanged.

Of the 657 responses marked *In Progress*, 627 have only listed end dates earlier than the day of retrieval. These labels cannot establish actual completion, late performance or acceptance.

### What the original documents establish

The [2019 annual report, page 90](https://webdev.excise.go.th/annual-reports/2019/Resource/eBook/files/extfile/DownloadURL.pdf#page=90) and [2022 report, page 124](https://webdev.excise.go.th/annual-reports/2022/files/extfile/DownloadURL.pdf#page=124) contain possible matches by work, office and time. Their lists give no contract control numbers. Relative to the financial year ends on pages 103 and 137, respectively, the e-GP delivery dates fall 16 days after for Bua Yai, 35 days before for Phimai and 21 days before for Ban Phue. The reporting cutoffs and delivery dates answer different questions. The two outstanding contract differences still require signed records or a documented correction.

The [Sa Kaeo conditions, page 6](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=6) and [toner conditions, page 7](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492335.pdf#page=7) distinguish absence from the document recipient register from omission of a name on the submitted offer. Neither follows from a blank field displayed later. Both original receipt links and one historical filer remain unconfirmed.

## Earlier roster evidence

The [ACT project archive](https://opendata.actai.co/dataset/ds_001_002) supplies a name for each of the eight Sa Kaeo filings. Row 1 matches the selected seller in the archived contract and the first name on the qualification list. The other seven names match seven printed offers, five with a matching identifier and two by displayed name alone. Repeated exports of the same filings count once.

This recovers the historical list. The first row in the reviewed public filing view shows only a date. A shared receipt reference is still needed to authenticate that particular row. No offer price is assigned to it. Collection, filing, qualification, a printed offer and a signed contract are separate events.

For the toner purchase, one of two names remains unknown. An exact project search across all 5,130 files in the listed ACT filing archive found no match. The folder labelled 2023 contains just nine filing rows, with dates from earlier years. The absence of this project from the files tells us nothing about whether a firm filed. Both cases still need the original filing log and confirmed quotation linked by receipt reference.

[Row map](./v15.19/archived_slots.csv) · [Roles and duplicates](./v15.19/archived_roles.csv) · [Search coverage](./v15.19/archive_coverage.csv) · [Filings](https://opendata.actai.co/dataset/ds_001_007) · [Qualification](https://opendata.actai.co/dataset/ds_001_005) · [Collection](https://opendata.actai.co/dataset/ds_001_004)

## Additional archive checks · 27 December 2026

An expanded search for the toner project returned no matching project key in three ACT Open Data collections. The last column is a check on another project that appears in all three collections.

| Archive | CSV files checked | Toner rows | Ban Phue rows |
|---|---:|---:|---:|
| [Filings](https://opendata.actai.co/dataset/ds_001_007) | 5,130 | 0 | 2 |
| [Qualification](https://opendata.actai.co/dataset/ds_001_005) | 5,024 | 0 | 2 |
| [Offers](https://opendata.actai.co/dataset/ds_001_003) | 4,913 | 0 | 3 |

All 15,067 CSVs in the three inventories were checked, reusing verified results for unchanged object generations. The filing row includes the earlier 5,130 files. To repeat the search, compare the full document_id as text against the public project number across all folders. Count raw rows separately for each collection. The counts cannot be summed to obtain a number of bidders. Ban Phue has three names in its embedded filing list, while its separate filing export contains two rows with neither names nor company keys. Missing rows cannot rule out a submission.

### What would resolve the remaining questions?

The [Comptroller General’s Department service catalogue](https://process5.gprocurement.go.th/egp-ogpc01-web/service-catalog/webservice-list) documents how the fields are organized. The examples describe the format. They supply no new project records.

* **Filings.** The EGPAPI204 example on pages 18–19 has two tenderers and one bidding entry. Row position cannot identify who submitted a particular offer. A confirmed quotation and a successful filing need a shared receipt reference or an explicit cross-reference from the records custodian.
* **Contracts.** EGPAPI303 pages 15–16 and 28–29 show old and new amounts under an amendment identifier. Match both the contract control and improveId before comparing valueType O and N. Verify the reason and effective date against the signed instrument. Keep delivery, acceptance and payment separate.

The offline snapshot verifier checks the release tables. A fresh archive search requires the source files.

## Where the contract amounts diverge

Contract control number, local reference, signing date and seller identifier agree between the archived contract detail and section 7 of the printed e-GP report in four comparisons. The Phimai and Sa Kaeo amounts agree across the compared fields.

* **Bua Yai.** One archived project record contains both totals. Its summary matches DGA. The contract detail inside the same record matches the lower printed figure. The detail has no retrieval date.
* **Ban Phue.** The archived detail matches DGA to the satang. The retrieval date was 4 April 2022 in Thailand. The printed report shows completed delivery and a lower figure. The summary is 35 satang above the archived detail. That difference is separate from the gap between DGA and print.

The comparison locates two field differences. It cannot establish the cause, authorization, payment or effective date of a change. Some feeds share upstream records. Signed instruments, the change history and acceptance documents would resolve questions the exports leave open.

[Field amounts in satang](./v15.19/contract_fields.csv) · [Source file manifest](./v15.19/source_files.csv) · [Combined archive](https://opendata.actai.co/dataset/ds_001_001) · [Awards](https://opendata.actai.co/dataset/ds_001_006)

## How much can a numerical match tell us?

We recalculated totals using selected office entries, draft percentages and the award. The computation excludes both contract totals as inputs. The entries were chosen with the targets already known, so this is a retrospective check.

All six Bua Yai patterns reproduce the printed amount because the selected debits already sum to it. For Ban Phue, two gross totals one satang apart can produce the same rounded net. Checking the October opening balance leaves one total, but the calculation already uses part of that information. The opening balance supplies no independent confirmation. Under the fewest-reductions assumption and the opening check, applying only the first modeled reduction reproduces each DGA amount. Neither the model nor the office accounts identify a particular payment.

[Candidate values](./v15.19/candidate_prices.csv) · [Opening balances](./v15.19/opening_pairs.csv) · [Drafts](./v15.19/drafts.csv) · [Estimate lines](./v15.19/estimate_lines.csv) · [Quantity checks](./v15.19/quantity_tests.csv)

[Schedule inputs](./v15.19/stage_inputs.csv) · [Groups](./v15.19/stage_blocks.csv) · [Order](./v15.19/stage_order.csv) · [Direction](./v15.19/direction_checks.csv) · [Whole units](./v15.19/whole_fits.csv) · [Nearby amounts](./v15.19/nearby.csv) · [Collection controls](./v15.19/collector_checks.csv)


## Reproduce the checks

Keep all 70 CSVs and [check_snapshot.py](./v15.19/check_snapshot.py) together. Python 3.10 or later runs the checks offline. The first command includes the schedule search and whole-unit checks. The second includes finer quantity grids, the sensitivity panels and the earlier exhaustive offset search.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

[File hashes](./v15.19/SHA256SUMS.txt) · [Price stages](./v15.19/stage_check.csv) · [Row order](./v15.19/row_order.csv) · [Monthly indices](./v15.19/k_months.csv) · [Formulas](./v15.19/k_rules.csv) · [Ranges](./v15.19/k_ranges.csv)

[Printed reports](./v15.19/report_check.csv) · [Filing controls](./v15.19/row_checks.csv) · [Progress charts](./v15.19/progress.csv) · [Office traces](./v15.19/office_trace.csv) · [Attachments](./v15.19/attachment_checks.csv) · [Offset limits](./v15.19/offset_limits.csv) · [Account changes](./v15.19/account_checks.csv) · [Monthly observations](./v15.19/office_periods.csv)

[Benchmark](./v15.19/benchmark.csv) · [Details](./v15.19/verified.csv) · [Decisions](./v15.19/recovery.csv) · [Coded filings](./v15.19/bids.csv) · [Disputes](./v15.19/conflicts.csv) · [Context](./v15.19/context.csv) · [List gaps](./v15.19/gaps.csv) · [Register](./v15.19/registers.csv) · [Annual comparison](./v15.19/annual.csv) · [Agreements](./v15.19/agreements.csv) · [Four open cases](./v15.19/followup.csv) · [Archive comparison](./v15.19/field_audit.csv)

The 63 earlier tables are unchanged from v15.18. Recomputing these checks establishes internal consistency. Source authentication requires the underlying records.


For a separate source check, place the 20 ACT files named in the manifest in one directory named ACT. Run `python3 check_snapshot.py --act-dir ACT` from the version folder. The verifier checks file hashes before reading the archived records. Record numbers start at one after the header. Keep source downloads private. This optional check covers the selected archive files only. It cannot verify a native receipt or reproduce the full search for an absent project.

To check the annual sources locally, place all 12 original [fiscal 2566 CSVs](https://data.go.th/dataset/cdg-contract-2566) in a folder named `FY2566` inside the version folder. Keep the filenames listed in the [annual file index](./v15.19/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566` from the version folder. This checks file hashes, recounts the agency records and tests the six contract references and the row 26 alternative. Checking the visual readings still requires the scanned pages.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/) · [15.12](./v15.12/) · [15.13](./v15.13/) · [15.14](./v15.14/) · [15.15](./v15.15/) · [15.16](./v15.16/) · [15.17](./v15.17/) · [15.18](./v15.18/) · [15.19](./v15.19/)
