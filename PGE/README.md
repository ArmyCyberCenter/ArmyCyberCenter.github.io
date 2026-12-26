# PGE · Public procurement records

[Open the bilingual report](https://probing.you/PGE/) · [Current release v15.4](./v15.4/) · [Project-level evidence](./v15.4/benchmark.csv)

[![Bidder-list coverage by fiscal year, including the six holds](./coverage.svg)](https://probing.you/PGE/v15.4/)

## What is documented

There are 695 distinct projects in the comparison. Of the 421 projects with usable bidder lists, 31 name both focal suppliers. The remaining 274 have no usable list in the reviewed sources. Six of those projects have conflicting records. The overlap alone does not establish coordination.

| Evidence available | Projects | Both listed | Still unresolved |
|---|---:|---:|---:|
| [v15.0](./v15.0/) | 323 | 29 | 372 |
| [v15.1](./v15.1/) | 406 | 31 | 289 |
| [v15.2](./v15.2/) | 421 | 31 | 274 |
| [v15.3](./v15.3/) | 421 | 31 | 274 |
| [v15.4](./v15.4/) | 421 | 31 | 274 |

Each row uses the same set of project IDs. The changes measure how much evidence was located. They cannot establish a trend in supplier behavior.

## Reading the chart

Choose a procedure, then select a year to open its exact project set. The cross-year project is counted once in a separate row. On small screens the lengths of the segments represent the number of projects in each group. The label on the right shows usable lists divided by all projects in the row. In fiscal year 2563 only 26 of 103 have lists. In 2569 the corresponding count is 82 of 84. Comparisons of bidder overlap need to account for that difference in coverage.

## Checking a project

Select a project ID in the report to inspect its source. Keep the announcement, offer, agreed contract amount and payment evidence separate. A winner notice alone cannot establish the number of competitors. The [six held cases](./v15.4/conflicts.csv) and [missing records](./v15.4/gaps.csv) identify what would help resolve each question.

The [price sources and comparison notices](./v15.4/context.csv) explain the six decisions. The six price forms lack project numbers. Their matches rely on the buyer, scope, period and reference amount. Price inquiries and award notices cannot replace opening registers. The [snapshot verifier](./v15.4/check_snapshot.py) checks the seven CSV files with Python 3.10 or later. Run it from a local copy of the [release folder](./v15.4/) and compare the files with the [hash list](./v15.4/SHA256SUMS.txt).

## Revision log

**2026-12-26 · v15.4.** The bilingual report adds a fiscal-year chart with project-level navigation, eight contextual references, a coverage graphic and expanded verification. The six lists remain on hold within the 274 gaps. Earlier editions are preserved.

**2026-12-26 · Documentation review.** The guide now links to public sources and versioned files only. A new review is checking the 274 gaps, the six conflicting records and the presentation of missing evidence. The v15.3 counts are unchanged pending verification.

**2026-12-26 · Document review.** We checked the five annual extracts again and screened all 423 pages with sparse text, including 371 new OCR passes. Regional award notices provided context for 19 cases. Six price worksheets list firms consulted before bidding. None establishes a new submission. One disputed amount in [the December workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653056.xlsx) agrees with [an award for different work](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntyy/~edisp/uatucm562851.pdf). The cause is unknown. All six lists remain on hold.

**2026-12-26 · Display review.** The new chart separates fiscal-year coverage from supplier overlap. Narrow screens use proportional bars. The report distinguishes the share of PGE contract value from the share of its project count. These presentation changes leave the project data unchanged.

**2026-12-26 · Print correction.** A print stylesheet obscured the marks in the new chart. Printed reports now give exact counts for each fiscal year, evidence status and selected procedure. The interactive chart and underlying data are unchanged.

**2026-12-26 · Register review in progress.** The figures above describe the frozen 15.4 release. Direct [government procurement records](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) have since identified additional dated submissions. The review compares the names on receipt registers with the priced offers in each results table. A failed evaluation can follow a valid submission. A joint venture can submit one offer even when contract details show multiple members. Updated totals will follow reconciliation.

**2026-12-26 · Six-case reconciliation.** Dated lists are now available for all six former holds. In project 67099422829 three filings correspond to three offer amounts. The preliminary inquiry alone could not support that conclusion. In two other projects, the filings match evaluation records while the offer price cells show dashes. Monetary and spreadsheet discrepancies remain separate. Later searches prioritized awards to the focal labels. The updated report will show how that affected coverage.
