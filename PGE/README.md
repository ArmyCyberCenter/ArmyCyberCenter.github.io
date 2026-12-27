# PGE · Public procurement records

[Open the bilingual review](https://probing.you/PGE/v15.10/) · [Compare monthly offsets](https://probing.you/PGE/v15.10/#evidence10) · [Check filing order](https://probing.you/PGE/v15.10/#order10)

[![All six monthly differences have offsets. Only the July and August 2022 offsets can omit a member of the shortest set.](./coverage.svg)](https://probing.you/PGE/v15.10/#evidence10)

## What changed on 27 December 2026

**Version 15.10 reproduces both differences in the office accounts. The reasons for the contract changes and two receipt identities remain open.** An exact total does not establish a payment, loss, amendment or coordination. The fifteen tables from [15.9](./v15.9/) are unchanged.

| Case | New check | Record still needed |
|---|---|---|
| Bua Yai | Start with FY2019 gross structures clearing debits. Add the [October 2019 construction debit, p. 3](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=3) for e-GP. Add the remainder of the [October clearing debit, p. 2](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=2) instead for DGA. Gross debits and credits on the clearing account are equal. | A project-linked journal showing both directions and any reversals, plus the signed change history. |
| Ban Phue | The [September 2022 closing balance, p. 4](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=4) agrees with e-GP. The [guarantees debit, p. 5](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=5) equals the draft rate applied to that balance after rounding. The DGA reconstruction uses a percentage selected after inspecting the figures. | Purchase order, inspection, guarantee and amendment records tied to the contract. Neither numerical match proves withholding. |
| Sa Kaeo and toner | Eight and two dated filings have seven and one visible price rows respectively. Five other projects with matching selected seller keys show that filing and offer order differ. | A receipt reference tied to the filing event. The two date-only rows remain unnamed. |

## Why test more than the shortest match?

In six of 22 adjacent monthly comparisons, construction in progress opened at a different balance from the prior close. The comparisons cover FY2019 in Nakhon Ratchasima and FY2022 in Udon Thani. For each break, hold the construction difference fixed and add signed changes from other accounts, at most once per code. Retain only codes observed in both reports. Test for an exact zero in satang.

- Each month has one shortest match. Among 3,441 one- or two-account sets, six match. Through five accounts, 215 of 3,433,851 sets match. Every one contains its month’s shortest match.
- Across all sizes, 28,507 sets match. Of these, 5,852 omit at least one member of the shortest match. That happens only in July and August 2022. The smallest examples use ten other accounts.
- Many other matches simply add a group that sums to zero. Ordinary double-entry relationships and the selected windows make these counts unsuitable as probabilities. The figures describe office reports, without a project allocation.

The [account extract](./v15.10/account_checks.csv) contains 190 nonzero changes and 68 selected balance and movement fields. A boundary is the current opening less the previous closing. Order the changed common codes numerically within each month to reproduce `change_rank`, including construction. `offset_member` marks the shortest match and construction. For each measure, apply the sign in `direction` to `magnitude_satang`. For sources, match office and month to [monthly reports](./v15.10/office_periods.csv). The monthly table stores credits as positive magnitudes.

## Why row order cannot supply a name

The check covered 713 contract lines from 696 project-year records across the 695-project comparison set. It used 428 retained responses and 268 new checks, including a fresh check of each open project. The five additional projects were selected by recurring seller key. All 21 displayed names in their filing lists matched offer names within the same project. Only two occupied the same position. None of the five selected sellers kept its position.

In [row_checks.csv](./v15.10/row_checks.csv), read each sequence left to right in filing order. The values are one-based offer positions. Zero marks a blank name. C1 to C5 are comparison labels. Names, supplier keys and the comparison crosswalk are omitted. The verifier tests the supplied permutations. It cannot independently authenticate the underlying name comparisons.

Use the [e-GP announcement search](https://process5.gprocurement.go.th/egp-agpc01-web/announcement) and the [report index](./v15.10/report_check.csv) for the two cases. Compare the filing entry with sections 6 and 7 of the contract report. A selected seller elsewhere in the project does not identify a blank filing. The [earlier assessment](https://probing.you/PGE/v15.10/#receipts8) explains why 45 of 695 projects show both tracked labels, or 45 of 693 excluding both cross-document cases.

## Reproduce the checks

Save all seventeen CSVs and [check_snapshot.py](./v15.10/check_snapshot.py) in one folder. Use Python 3.10 or later. The first command verifies the tables, short sets and two ten-account examples. The second counts every subset size by combining complementary sums. Both run offline.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --all-subsets
```

[Hashes](./v15.10/SHA256SUMS.txt) · [Account comparisons](./v15.10/account_checks.csv) · [Filing order](./v15.10/row_checks.csv) · [Printed reports](./v15.10/report_check.csv) · [Draft schedules](./v15.10/drafts.csv) · [Monthly observations](./v15.10/office_periods.csv)

[Benchmark](./v15.10/benchmark.csv) · [Details](./v15.10/verified.csv) · [Decisions](./v15.10/recovery.csv) · [Coded filings](./v15.10/bids.csv) · [Disputes](./v15.10/conflicts.csv) · [Context](./v15.10/context.csv) · [List gaps](./v15.10/gaps.csv) · [Register](./v15.10/registers.csv) · [Annual comparison](./v15.10/annual.csv) · [Agreements](./v15.10/agreements.csv) · [Four open cases](./v15.10/followup.csv) · [Archive comparison](./v15.10/field_audit.csv)

## Versions

[15.0](./v15.0/) · [15.1](./v15.1/) · [15.2](./v15.2/) · [15.3](./v15.3/) · [15.4](./v15.4/) · [15.5](./v15.5/) · [15.6](./v15.6/) · [15.7](./v15.7/) · [15.8](./v15.8/) · [15.9](./v15.9/) · [15.10](./v15.10/)
