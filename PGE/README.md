# PGE · Public procurement records

[Open the bilingual report](https://probing.you/PGE/v15.9/) · [Inspect the office accounts](https://probing.you/PGE/v15.9/#accounts) · [Monthly observations](./v15.9/office_periods.csv)

[![Two numerical matches in office accounts. The Bua Yai and Ban Phue contract changes still lack direct documentation.](./coverage.svg)](https://probing.you/PGE/v15.9/#accounts)

## What changed on 27 December 2026

Version 15.9 compares the two open e-GP amounts with construction-in-progress accounts. Both figures can be reproduced. The accounting rows identify an office, without a project reference. They cannot establish the cause of a change, an amount paid, a loss or coordination.

| Case | Evidence | What remains open |
|---|---|---|
| Bua Yai | The [May 2020 construction credit, p. 3](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408421.pdf#page=3) equals Bua Yai and Phimai combined. Subtracting Phimai reproduces the Bua Yai e-GP amount. The [annual return, PDF p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndew/~edisp/uatucm410940.pdf#page=4) reports the same credit. | The two projects share an office. The credit lacks a contract reference. |
| Ban Phue | The [September 2022 closing balance, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=4) agrees with e-GP. The earlier budget calculation gives the same figure. | The September opening differs from [August’s close, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndy5/~edisp/uatucm469099.pdf#page=4). The adjustment and effective date remain unverified. |
| Phuket comparison | Subtracting the reduction in the [same carryover note, PDF p. 159](https://webdev.excise.go.th/annual-reports/2022/files/extfile/DownloadURL.pdf#page=159) from the original award misses the printed contract figure. | The award and the annual appropriation are distinct starting values. The simple subtraction is not a general adjustment rule. |

The [contract comparison](https://probing.you/PGE/v15.9/#traces) retains both DGA differences. Twelve data files from [v15.8](./v15.8/) are unchanged.

## Check the arithmetic

- In Bua Yai, 30% of the award less the [October debit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=3) equals the DGA difference. In Ban Phue, 26% of the award less the [June gross debit](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndyz/~edisp/uatucm463600.pdf#page=4) equals the other difference. June also contains a larger credit.
- These percentages were selected after examining the figures. The two draft schedules permit multiple subsets with those totals. The checks overlap with the underlying account identities and cannot verify a payment schedule.
- The [53 monthly observations](./v15.9/office_periods.csv) contain 51 usable rows. Of 47 comparable openings, 41 match the previous close and six differ. Two reports have no identified account row. Missing entries remain empty. A September 2021 link leading to another province was excluded.
- The monthly file uses positive magnitudes for credits. Subtract credits from opening balances plus debits. Each row refers to an office and a reporting period. Do not join an office row to a specific project without further evidence.

## Two receipt checks

Open the [e-GP announcement search](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) and use the project ID, procurement year and contract entry in [report_check.csv](./v15.9/report_check.csv). In the generated report, section 6 lists offers and section 7 identifies the selected party.

The selected key occurs in section 6 in each of the four construction reports. It is absent from section 6 in both the housing and toner reports. The printed reports contain seven and one priced offers respectively, against eight and two dated submissions. No receipt identifier links the selected party to an unnamed row. Both blanks remain unassigned.

The [earlier evidence assessment](https://probing.you/PGE/v15.8/#receipts8) explains what was counted. The two tracked labels appear together in 45 of 695 projects, or 45 of 693 excluding both cross-document cases. These counts do not establish conduct.

## Reproduction

New files include [printed report checks](./v15.9/report_check.csv), [draft schedules](./v15.9/drafts.csv) and [monthly observations](./v15.9/office_periods.csv). Report hashes identify the copies reviewed. Reprinting may change the PDF metadata. No supplier keys or raw reports are included.

[Benchmark](./v15.9/benchmark.csv) · [Details](./v15.9/verified.csv) · [Decisions](./v15.9/recovery.csv) · [Coded filings](./v15.9/bids.csv) · [Disputes](./v15.9/conflicts.csv) · [Context](./v15.9/context.csv) · [List gaps](./v15.9/gaps.csv) · [Register](./v15.9/registers.csv) · [Annual comparison](./v15.9/annual.csv) · [Agreements](./v15.9/agreements.csv) · [Four open cases](./v15.9/followup.csv) · [Archive comparison](./v15.9/field_audit.csv)

Save the fifteen CSV files with [check_snapshot.py](./v15.9/check_snapshot.py). Run `python3 check_snapshot.py` with Python 3.10 or later. The [hash list](./v15.9/SHA256SUMS.txt) covers the released report, tables and verifier. The checks validate transcriptions and arithmetic. Source authentication requires the original records.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/)
