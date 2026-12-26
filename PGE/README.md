# PGE · Public procurement records

[Open the bilingual report](https://probing.you/PGE/) · [Current release v15.5](./v15.5/) · [Project-level evidence](./v15.5/benchmark.csv)

[![Bidder-list coverage by fiscal year, with six former holds resolved](./coverage.svg)](https://probing.you/PGE/v15.5/)

## What changed

Of 274 projects without a usable list in v15.4, **57 now have matched e-GP filing records**. They contain 193 submissions. Of these, 187 passed evaluation. The other 6 still count as submissions. We left displayed dashes as unknown prices in 2 projects.

| Measure | v15.4 | v15.5 |
|---|---:|---:|
| Different project IDs | 695 | 695 |
| Usable bidder lists | 421 | 478 |
| Lists showing both focal labels | 31 | 45 |
| Among available lists | 7.36% | 9.41% |
| Still missing | 274 | 217 |
| Six prior holds without a dated list | 6 | 0 |

The search started with links and disputed records, then prioritized awards to the focal suppliers. We recovered **29 of 29** such gaps and **28 of 245** gaps where another supplier won. A change in the ratio can reflect that search order. Observing both names cannot establish coordination. A supplier label is neither a verified corporate identity nor a finding about conduct.

The 97 projects recorded as awards to PGE or B all have lists, and every remaining gap concerns a different recorded awardee. The 97 were selected by award outcome. Their overlap fraction cannot stand in for the 695-project fraction.

In the 45 joint appearances, the recorded awardee was PGE in 27 cases and B in 18. The initial supplier selection was retrospective. The files do not support estimating a general win probability.

## Recheck a submission

1. Find the [project in the new register index](./v15.5/registers.csv). The two year columns keep the DGA budget period and e-GP procurement year separate.
2. Use [e-GP advanced search](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) with the project ID and procurement year. Open the issuing agency’s project, then compare the dated submission list with the results tab. A document purchase, invitation or market inquiry by itself is insufficient.
3. Compare the [coded filing rows](./v15.5/bids.csv) and [recovery decisions](./v15.5/recovery.csv). Rejected filings stay in the submission count. A joint venture is one submitting party. In two cases e-GP shows a full award while the DGA figure matches one member component. Count the joint venture as the filer, even when one focal supplier belongs to it. Adding those amounts would double count. Neither amount is proof of payment.

The [six source conflicts](./v15.5/conflicts.csv) retain historical descriptions. The filing questions for these IDs are resolved. The original monthly discrepancies persist. The [highlighted selection project](https://probing.you/PGE/v15.5/#conflicts) has three dated filings including both focal labels. The project with duplicated supplier cells has two. The [price research references](./v15.5/context.csv) remain separate from this evidence.

**Correction · 2026-12-27.** An earlier note described eight named filings and said that the contract identified the remaining name. The register has eight dates and only seven visible names. The earlier check accepted an empty string as a match. We withdraw that match. The original bid summary confirms eight bidders. Seven prices are visible in the results table. The exclusion in v15.5 is unchanged. The new investigation is checking separate offer, evaluation and contract records.

For one fully matched four-offer register, the e-GP amount is from the contract tab despite no winner marking in the offer table. Its difference from DGA remains unresolved.

## Files and verification

[Unresolved projects](./v15.5/gaps.csv) · [695-project comparison](./v15.5/benchmark.csv) · [157-project detail file](./v15.5/verified.csv) · [Checksums](./v15.5/SHA256SUMS.txt)

Run [check_snapshot.py](./v15.5/check_snapshot.py) beside the eight CSVs using Python 3.10 or later. It checks file integrity, relationships and reported counts. The evidence digest in registers.csv identifies a retained source capture or a minimized transcription of the visible tables. A digest alone cannot authenticate the source. The portal may fail temporarily. An error is never recorded as zero bids. Government pages can change.

## Revision log

**2026-12-27 · Register correction.** The guide corrects an empty-name comparison. The 217 unresolved projects are under review.

**2026-12-26 · v15.5.** The bilingual report includes 57 new official list comparisons, a filing and evaluation breakdown and a recovery comparison by award group. Use the timeline to inspect the unchanged project cohort.

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/)

**2026-12-26 · v15.4.** The bilingual report adds a fiscal-year chart with project-level navigation, eight contextual references, a coverage graphic and expanded verification. The six lists remain on hold within the 274 gaps. Earlier editions are preserved.

**2026-12-26 · Documentation review.** The guide now links to public sources and versioned files only. A new review is checking the 274 gaps, the six conflicting records and the presentation of missing evidence. The v15.3 counts are unchanged pending verification.

**2026-12-26 · Document review.** We checked the five annual extracts again and screened all 423 pages with sparse text, including 371 new OCR passes. Regional award notices provided context for 19 cases. Six price worksheets list firms consulted before bidding. None establishes a new submission. One disputed amount in [the December workbook](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/njuz/~edisp/uatucm653056.xlsx) agrees with [an award for different work](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ntyy/~edisp/uatucm562851.pdf). The cause is unknown. All six lists remain on hold.

**2026-12-26 · Display review.** The new chart separates fiscal-year coverage from supplier overlap. Narrow screens use proportional bars. The report distinguishes the share of PGE contract value from the share of its project count. These presentation changes leave the project data unchanged.

**2026-12-26 · Print correction.** A print stylesheet obscured the marks in the new chart. Printed reports now give exact counts for each fiscal year, evidence status and selected procedure. The interactive chart and underlying data are unchanged.

**2026-12-26 · Initial register review.** We began with the frozen 15.4 release. Direct [government procurement records](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) have since identified additional dated submissions. The review compares the names on receipt registers with the priced offers in each results table. A failed evaluation can follow a valid submission. A joint venture can submit one offer even when contract details show multiple members.

**2026-12-26 · Six-case reconciliation.** Dated lists are now available for all six former holds. In the highlighted project, three filings correspond to three offer amounts. The preliminary inquiry alone could not support that conclusion. In two other projects, the filings match evaluation records while the offer price cells show dashes. Monetary and spreadsheet discrepancies remain separate. Later searches prioritized awards to the focal labels. The updated report will show how that affected coverage.

**2026-12-27 · Opening evidence located.** The original e-GP summary confirms eight bidders. The seven visible price rows are all higher than the opening minimum. The [buyer's award notice](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyx/~edisp/uatucm361057.pdf) names a different bidder and explicitly gives that minimum as its offer. This supports seven directly matched offers and one from a separate document. The blank name stays blank. The [tender, pages 5–6](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=5) records the filing period and criterion. The historical count above remains the v15.5 baseline.
