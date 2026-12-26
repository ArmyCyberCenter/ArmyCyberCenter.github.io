# PGE · Public procurement records

[Open the bilingual report](https://probing.you/PGE/v15.8/) · [Trace the differences](https://probing.you/PGE/v15.8/#traces) · [Four case records](./v15.8/followup.csv)

[![Bua Yai and Ban Phue. DGA exceeds the corresponding e-GP contract figures for both projects.](./coverage.svg)](https://probing.you/PGE/v15.8/#traces)

## What changed on 27 December 2026

The [previous review](./v15.7/) found fourteen contract matches, four venture allocations and two unresolved differences. Version 15.8 follows the two open balances and two blank receipt names. It adds an archive comparison across four fiscal years. The ten earlier tables remain byte-identical.

| Case | New evidence | What remains open |
|---|---|---|
| Ban Phue construction | The annual appropriation less a reported branch reduction equals the e-GP figure exactly. | The note has no project key. The DGA figure still differs. |
| Bua Yai construction | The archive confirms the DGA figure. A nearby appropriation is for Phimai. | The dates match, but no signed change links the differing amounts. |
| Sa Kaeo housing | The archives preserve the awardee label. The tender specifies a system quotation. | The filing view has seven names on eight dated rows. |
| Toner procurement | The archive preserves the corporate awardee. The tender also specifies an electronic quotation. | One name is visible on two dated rows. Their order differs across panels. |

## How to read the two balances

The [FY 2563 budget, PDF p. 112](https://www.bb.go.th/download.php?id=19724#page=112) and [FY 2564 budget, PDF p. 111](https://www.bb.go.th/download.php?id=22109#page=111) identify the Ban Phue office, site and two-year budget. The [2022 Excise report, PDF p. 159](https://webdev.excise.go.th/annual-reports/2022/files/extfile/DownloadURL.pdf#page=159) identifies a branch-level reduction. Later reports repeat that note. Count it once.

The arithmetic reproduces one figure. The sources do not establish a payment, loss, transfer of a specific appropriation or the effective dates of contract changes. A signed schedule and dated change history would permit a stronger conclusion. For Bua Yai, the [provincial comparison, PDF p. 92](https://www.bb.go.th/download.php?id=9851#page=92) names another branch. The difference remains unexplained.

## Archive check

The [project checks](./v15.8/field_audit.csv) cover the 328 distinct projects with at least one of the four fiscal labels in the fixed 695-project frame. These years were chosen because of the four open cases. The first CSV part in each catalogue supplied all 328 keys. The detail comparisons use 168 retained responses, 156 newly obtained responses and four refreshed records. The archive and DGA detail service share a publication lineage.

| Fiscal label | Projects | Contract rows | Exact references | Month-like strings | Leading zero lost | Multiple rows |
|---|---:|---:|---:|---:|---:|---:|
| [2561](https://data.go.th/dataset/cgd-contract-2561) | 71 | 72 | 47 | 23 | 0 | 1 |
| [2562](https://data.go.th/dataset/cgd-contract-2562) | 93 | 99 | 63 | 28 | 0 | 2 |
| [2564](https://data.go.th/dataset/cdg-contract-2564) | 95 | 95 | 68 | 26 | 1 | 0 |
| [2566](https://data.go.th/dataset/cdg-contract-2566) | 69 | 70 | 53 | 15 | 0 | 1 |
| **Total** | **328** | **336** | **231** | **92** | **1** | **4** |

Contract date and amount pairs agree within each project, retaining multiplicity. Among the 324 single-row projects, 93 references differ as text. Two pairs of distinct reference strings collapse to the same displayed month. No attempt was made to infer identity by reversing that representation. One cross-year project has a different project total. Its [FY 2563 contracts](https://data.go.th/dataset/cgd-contract-2563) and the FY 2564 line sum to the full amount.

## What would identify a receipt?

The [Sa Kaeo terms](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=4) and [toner terms](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492335.pdf#page=4) distinguish electronic quotation from document collection. A later blank display is insufficient to determine what was entered in the original form. The most useful evidence would be an authenticated system record or the [committee’s comparison report](https://audit.ops.moc.go.th/file/get/26.20210730e76953b8941d0956b5ee03c1984095854.pdf#page=19) with a reference to the specific filing. Neither blank has been assigned.

The count remains 45 joint appearances among 695 projects, or 45 of 693 excluding the two reconstructions. Co-occurrence alone cannot establish coordination.

## Verification and earlier versions

[Project frame](./v15.8/benchmark.csv) · [Details](./v15.8/verified.csv) · [Decisions](./v15.8/recovery.csv) · [Filings](./v15.8/bids.csv) · [Previous disputes](./v15.8/conflicts.csv) · [Context](./v15.8/context.csv) · [List gaps](./v15.8/gaps.csv) · [Register](./v15.8/registers.csv) · [Annual check](./v15.8/annual.csv) · [Agreements](./v15.8/agreements.csv) · [Four cases](./v15.8/followup.csv) · [Field audit](./v15.8/field_audit.csv)

Save all twelve CSV files together with [check_snapshot.py](./v15.8/check_snapshot.py). Run `python3 check_snapshot.py` with Python 3.10 or later. The [checksums](./v15.8/SHA256SUMS.txt) identify the released files. Fields ending in `_satang` are integer satang. Empty cells mean unavailable or inapplicable. The verifier checks the released transcriptions and arithmetic. It cannot authenticate live records.

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/)
