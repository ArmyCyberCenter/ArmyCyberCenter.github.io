# PGE · Public procurement records

[Open v15.11 in Thai or English](https://probing.you/PGE/v15.11/) · [Compare contract charts](https://probing.you/PGE/v15.11/#administration) · [Check the filing evidence](https://probing.you/PGE/v15.11/#links11)

[![Contract prices and disbursement progress. The office entries match the chart remainders by amount alone.](./coverage.svg)](https://probing.you/PGE/v15.11/#administration)

## What changed on 27 December 2026

**The two amounts left on the e-GP progress charts have matching office entries. The two differences between DGA and e-GP remain unexplained.** These are distinct comparisons. No conclusion about a payment, loss, misconduct or coordination follows.

| Project | What the new check establishes | What the record does not show |
|---|---|---|
| Bua Yai | The portal shows delivery 33 days after the displayed due date. Applying the draft daily rate to the e-GP price, rounding each day and multiplying by 33 reproduces the chart remainder. A [November 2019 credit for other fines, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408424.pdf#page=5) matches it. | Rounding once at the end gives ten satang more. The office report lacks the contract reference. The signed changes, actual rate, chargeable days and accounting voucher remain unverified. |
| Ban Phue | The chart remainder matches the rounded 10% draft retention comparison, a [September 2022 guarantee debit, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=5) and an equal [asset credit, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=4). | Applying the daily rate to all 137 displayed days fails. The [other-fines credit, p. 6](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=6) differs. No signed retention, extension, relief or release record was established. |

The six project checks use the same [printed report sample](./v15.11/report_check.csv) as the prior version. All six fresh DGA responses matched the retained copies. Phimai shows full progress. The DGA and e-GP end dates for Phuket differ by two days. Sa Kaeo’s remainder matches 28 days in an illustrative test while the screen shows 29. For toner, e-GP reports delivery and displays a text label indicating no recorded disbursement. The numeric progress field stays blank.

## Recheck the evidence

1. Open the [public e-GP search](https://process5.gprocurement.go.th/egp-agpc01-web/announcement). Use the project number and procurement year from the [report index](./v15.11/report_check.csv). Choose **ข้อมูลสัญญา** and read **ความคืบหน้าการเบิกจ่ายเงิน**. Compare [progress.csv](./v15.11/progress.csv) against the chart. This is a dated transcription. A delivery label does not certify payment or settlement.
2. Compare the [office entries](./v15.11/office_trace.csv). They store nonnegative magnitudes. Construction and other assets carry debit balances. The remaining series use credit balances. One absent line stays empty. For Udon, add gross capital transfer credits for FY2022 to opening construction less other assets. The result equals the e-GP contract display. Substituting the final credit balance fails because three monthly openings differ from the prior closes. The reports do not identify a project journal.
3. Review [the draft evidence](./v15.11/drafts.csv). The daily rate comparison uses clause 9.2 of the two construction drafts. The retention comparison uses clause 11 in the Ban Phue draft. Neither establishes the signed terms, actual chargeable days or how amounts were rounded. The [official relief example, p. 5](https://cloud.forest.go.th/s/WAdRgexJ2qfX5mi/download#page=5) illustrates why the dates alone are insufficient.

## Two filing identities remain open

The fourth link in the toner row of the [buyer’s FY2566 index](https://www.excise.go.th/excise2017/NEWS/BID_NEWS/AUCTION_NEWS/2566/index.htm) opens a [30-vehicle lease](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndg5/~edisp/uatucm489980.pdf). The next row links to that same file. The separate e-GP draft archive for the toner project contains a six-page scope for four toner items. This establishes a mismatch in the observed links. It does not establish which document was served in 2023.

- The [final toner tender, pp. 4–6](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndky/~edisp/uatucm492335.pdf#page=4) separates e-filing, sample delivery and originals for certain forms of security. Those windows are search leads. No individual receipt was identified.
- The [Sa Kaeo tender, pp. 2–4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyw/~edisp/uatucm360317.pdf#page=2) calls for registration, work history and pricing documents. A reference linking the successful filing to the quotation and evaluation would resolve the remaining ambiguity.

[Attachment checks](./v15.11/attachment_checks.csv) retain the reviewed document hashes. For the e-GP scope, the hash identifies the PDF inside the draft archive. [Filing order](./v15.11/row_checks.csv) records only permutations and blank markers. The [earlier comparison](https://probing.you/PGE/v15.11/#order10) found only two unchanged row positions among 21 named comparison filings. Neither order nor a winning amount supplies a receipt identity.

## Which monthly matches survive?

The [previous analysis](https://probing.you/PGE/v15.11/#evidence10) found 28,507 sets of signed changes cancelling six construction differences. Many matches add entries that cancel each other. Removing every match that contains a smaller exact match leaves **1,065** sets. Of those, only six use changes all opposite in sign to the construction difference, one per month. This direction restriction is a sensitivity test. It cannot identify the transaction.

The [offset summary](./v15.11/offset_limits.csv) gives the number remaining by month. The last column measures the smallest total moving in the same direction as the construction difference among the remaining alternatives. A blank means there is no such alternative. [Account changes](./v15.11/account_checks.csv) contain 190 nonzero changes on codes present in both months, ordered by account code, and 68 selected balance and movement fields. Apply the sign in `direction` to the magnitude. Match office and month to the [monthly sources](./v15.11/office_periods.csv).

## Reproduction

Keep all 21 CSV files with [check_snapshot.py](./v15.11/check_snapshot.py). The first command verifies the extract and short matches. The second reconstructs the complete matching sets, including every minimality check. Both run offline with Python 3.10 or later.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --all-subsets
```

[Hashes](./v15.11/SHA256SUMS.txt) · [Benchmark](./v15.11/benchmark.csv) · [Details](./v15.11/verified.csv) · [Decisions](./v15.11/recovery.csv) · [Coded filings](./v15.11/bids.csv) · [Disputes](./v15.11/conflicts.csv) · [Context](./v15.11/context.csv) · [List gaps](./v15.11/gaps.csv) · [Register](./v15.11/registers.csv) · [Annual comparison](./v15.11/annual.csv) · [Agreements](./v15.11/agreements.csv) · [Four open cases](./v15.11/followup.csv) · [Archive comparison](./v15.11/field_audit.csv)

All seventeen earlier CSVs are unchanged. The verifier checks internal consistency. Independent source verification requires the original documents.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/) · [15.11](./v15.11/)
