# PGE · Public procurement records

[Open the bilingual report](https://probing.you/PGE/v15.7/) · [Compare agreements](https://probing.you/PGE/v15.7/#agreements) · [Download the comparison](./v15.7/agreements.csv)

[![Twenty award comparisons. Fourteen contract matches, four venture member matches and two unresolved differences.](./coverage.svg)](https://probing.you/PGE/v15.7/#agreements)

## What changed on 27 December 2026

Version 15.7 checks the 20 award differences flagged among the 217 lists added in [v15.6](./v15.6/). The comparison uses 29 contract rows. It preserves all nine earlier data tables byte for byte. The 20 are a defined follow-up set. Three unequal comparisons from earlier releases fall outside this set.

| What the records show | Projects | Interpretation |
|---|---:|---|
| Contract matches DGA | 14 | The earlier outcome differs from the contract value. The reason remains open. |
| One venture member matches DGA | 4 | Two component rows sum to the umbrella award. Adding the umbrella again doubles the total. |
| Contract and DGA differ | 2 | The project key, contract reference and date match. Both amounts remain visible. |

Start with **Unresolved** in the [comparison](https://probing.you/PGE/v15.7/#agreements). For the construction project with a replacement notice, the earlier and later awards show the same amount. A branch-level reduction note does not account for the difference. Neither record establishes a payment, loss or improper conduct.

## Interpreting the columns

Use the project number and procurement year at [e-GP](https://process5.gprocurement.go.th/egp-agpc01-web/announcement). The contract document number is in `doc`. `root_rows` counts displayed contract lines before grouping. Compare each reference and date with the corresponding [Government Spending](https://govspending.data.go.th/search) contract. The refreshed DGA values for these 20 projects and the two receipt cases agreed with the saved contract fields.

- `notice_satang` records the public notice. Sixteen values come from buyer documents linked by context and four from portal notices under the project key. Nineteen agree with the e-GP outcome. [One buyer notice](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471993.pdf) differs. Its annual and monthly records also differ from the contract. The four figures are preserved.
- `award_satang` is the v15.6 outcome value. `contract_satang` counts each contract once at project scope. `dga_satang` preserves the original DGA value. For ventures, the remaining member is shown in `other_member_satang`.
- The annual and monthly reports provide additional checks. Their column definitions and dates vary. Empty cells mean no usable value was established. The capture digest identifies a minimized transcription. It cannot authenticate the original record.

## Two blank filings

The Sa Kaeo register has eight dated entries and seven visible names. The [award](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/mzyx/~edisp/uatucm361057.pdf) supplies independent evidence for an eighth offer. Seven names match the 32 document recipients by name and collection date. That leaves 25 unmatched recipients.

The [toner procurement](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndk3/~edisp/uatucm497367.pdf) has two dated entries. One matches the nine recipients, leaving eight unmatched. The [issuer disclosure, page 303](https://hub.optiwise.io/storage/138/prospectus/2024/spreme-filing-th.pdf#page=303) dates a corporate conversion two days after bidding. It helps explain the distinct company labels.

Neither blank carries the collection date. Document recipients are not necessarily bidders. Neither identity has been assigned. A receipt-level key or an authenticated correction would be needed. The [earlier correction and source trail](https://probing.you/PGE/v15.6/#coverage) remain available.

## Scope and reproduction

The two tracked labels occur together on **45 of 695 lists** (6.47%). Excluding the two cross-document cases gives 45 of 693 (6.49%). These are descriptive counts in a fixed project frame. They cannot establish coordination.

[Benchmark](./v15.7/benchmark.csv) · [Details](./v15.7/verified.csv) · [Decisions](./v15.7/recovery.csv) · [Coded filings](./v15.7/bids.csv) · [Historical disputes](./v15.7/conflicts.csv) · [Price sources](./v15.7/context.csv) · [Open lists](./v15.7/gaps.csv) · [e-GP register](./v15.7/registers.csv) · [Annual comparison](./v15.7/annual.csv) · [Agreements](./v15.7/agreements.csv)

Save the ten CSV files with [check_snapshot.py](./v15.7/check_snapshot.py) in one folder and run `python3 check_snapshot.py` with Python 3.10 or later. The [checksums](./v15.7/SHA256SUMS.txt) cover the report, tables and verifier. All `_satang` fields use integer satang. Divide by 100 for baht.

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/)
