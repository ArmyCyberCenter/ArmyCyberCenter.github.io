# PGE · Public procurement records

[Open the bilingual report](https://probing.you/PGE/) · [Current release v15.6](./v15.6/) · [New and earlier e-GP records](./v15.6/registers.csv)

[![Filing coverage for 695 projects, with the latest additions distinguished](./coverage.svg)](https://probing.you/PGE/v15.6/)

## What changed on 27 December 2026

The review recovered **all 217 outstanding bidder lists**. These include 77 selection procedures and 140 electronic tenders. Of the 805 documented filings, 697 passed evaluation on at least one item and 108 passed on none. A rejected filing still counts as a submission. Unknown offer prices stay unknown.

| Measure | [v15.4](./v15.4/) | [v15.5](./v15.5/) | [v15.6](./v15.6/) |
|---|---:|---:|---:|
| Project IDs | 695 | 695 | 695 |
| Usable lists | 421 | 478 | 695 |
| Both supplier labels present | 31 | 45 | 45 |
| Share among usable lists | 7.36% | 9.41% | 6.47% |
| Unresolved | 274 | 217 | 0 |

All 217 earlier gaps were projects for which DGA lists a different awardee from the two focal suppliers. The earlier search prioritized awards to those suppliers. Changes in observed overlap can therefore reflect the choice of records searched. These counts alone cannot establish coordination, loss or intent.

Within the 217 additions PGE appears twice and B twice, always on separate projects. **215** lists match dated labels to results directly. **Two** use separate documents to corroborate submission counts and the focal labels. Both retain an unassigned blank field.

Including both gives 45 of 695 (6.47%). Excluding both gives 45 of 693 (6.49%). Treating both as unknown allows 45 to 47 of 695 if all other labels are correct. Coverage is for a fixed project frame. It does not certify the correctness of every field or cover all public procurement.

The procurement year differs from the DGA fiscal label on 34 additions. Both labels are preserved in the register file. There are 20 cases where the recorded agreement total and the frozen DGA amount differ. The comparison preserves both values. A difference does not measure loss.

## Correction to the eight-row case

[Follow the evidence](https://probing.you/PGE/v15.6/#coverage) in the report. The earlier review treated an empty name as a substring match. That was wrong. There are **eight dated rows, seven visible names and one blank name**. The blank is still unidentified.

1. The [tender](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=5) fixes the filing window. In [e-GP advanced search](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) use procurement year 2563, distinct from DGA fiscal year 2562. The preliminary price report dated 2019-09-06 counts eight bidders and states the minimum.
2. The seven named prices in the result table match the seven entries in the contract annex. All are higher than the opening minimum.
3. The [award dated 2019-09-10](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyx/~edisp/uatucm361057.pdf) explicitly states the lowest submitted price for a different bidder, equal to the opening minimum. The award scan is linked by buyer, subject, tender number and invitation date. This corroborates an eighth offer. Neither a contract amount nor an empty field was used to infer that price.

The case is coded `cross_document`. The opening count and the independent eighth offer support the filing total. The portal itself still displays only seven named price rows.

## Second reconstruction

For the [toner tender](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492336.pdf#page=2) the 10 May 2023 e-GP summary counts two bidders. The single named offer exceeds the opening minimum. The [award](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndk3/~edisp/uatucm497367.pdf) names a different winning bidder. The opening summary supplies that minimum independently of the award. The blank moves between rows in the filing and qualification panels. We preserve that uncertainty. Select **Cross-document** in the report for both cases.

## Reading the denominator

Explore the fiscal-year and method cells in the report. The 97 projects that DGA records as awarded to PGE or B all have usable lists. Within that outcome-defined group, 41 of 67 selection projects and four of 30 electronic tenders show both labels. This comparison cannot estimate an overall win rate or market prevalence. A consortium is one filing even when DGA identifies a member.

## Reproduction

[Benchmark](./v15.6/benchmark.csv) · [Detail file](./v15.6/verified.csv) · [Decisions](./v15.6/recovery.csv) · [Coded filings](./v15.6/bids.csv) · [Historical disputes](./v15.6/conflicts.csv) · [Price sources](./v15.6/context.csv) · [Unresolved projects](./v15.6/gaps.csv) · [e-GP index](./v15.6/registers.csv)

The [annual comparison](./v15.6/annual.csv) keeps buyer-reported labels distinct from direct e-GP filings. Of 17 linked e-bidding rows, 17 agree on count and focal labels, 0 differ and 0 have only buyer evidence. Names in this check are never added to the filing count. Two separate selection examples in the report show why the distinction matters.

Save the nine CSVs with [the verifier](./v15.6/check_snapshot.py) and run `python3 check_snapshot.py`. The [hash list](./v15.6/SHA256SUMS.txt) covers the released files. Register digests refer to captured evidence, minimized transcriptions or the original opening summary. File checks cannot authenticate live government sources. Search failures never count as zero bids. Prior project keys and DGA amounts remain frozen.

## Revision log

**2026-12-27 · Display check.** The completed project frame now uses a three-row sensitivity table in place of the missing-list slider. Open **Inspect both projects** to read the two evidence trails. The data and counts are unchanged.

**2026-12-27 · v15.6.** Reconciled the eight-row case, added the year and procedure explorer, and verified 217 additional filing lists. [Previous release and original six disputes](./v15.5/).

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/)

**2026-12-27 · Register correction.** The earlier guide withdrew the blank-name match. A subsequent update recorded the buyer’s independently named minimum offer. The current report supersedes the interpretation of the blank field in the frozen 15.5 page.
