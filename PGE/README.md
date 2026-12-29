# PGE · Public procurement records

[Thai and English report](https://probing.you/PGE/v15.33/) · [Pair two debits](https://probing.you/PGE/v15.33/#review33) · [Test the Udon balance](https://probing.you/PGE/v15.33/#accounts33) · [Compare company records](https://probing.you/PGE/v15.33/#records33)

## What changed in v15.33 · 29 December 2026

**Two Khorat debit totals produce 470 possible pairings. Only 86 avoid counting a contract twice.** If goods must explain equipment and services must explain external services, one pairing remains in the fiscal 2019 office sample. Both assumptions are testable. Neither establishes how the office posted a transaction. All amounts below are in baht.

[![Each square pairs an equipment set with a service set. Of 470 pairings, 86 have no common contract and one also matches the procurement types.](./coverage.svg)](https://probing.you/PGE/v15.33/#review33)

### Bua Yai and the two Khorat debits

The [October 2019 trial balance, p. 2](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=2) gives an office equipment debit of **913,783.50**. The [external-service debit on p. 7](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/nda4/~edisp/uatucm408430.pdf#page=7) is **182,200**. We used the 35 exact office-label matches in the [earlier contract list](./v15.33/amount_contracts32.csv). The exercise takes each contract in full or omits it. Instalments and split entries can change the result.

| Test | Result |
| --- | ---: |
| Equipment sets | 47 |
| Service sets | 10 |
| All pairings | 470 |
| Pairings using a contract twice | 384 |
| Pairings with no shared contract | 86 |
| Of these, equipment sets containing the curtains purchase, counted once per pairing | 24 |
| Disjoint pairings also respecting both type constraints | 1 |

The [47 equipment sets](./v15.33/equipment_sets32.csv), [10 service sets](./v15.33/service_sets33.csv) and [86 pairings](./v15.33/joint_sets33.csv) let readers trace every match. P1R501448 means data row 501448 of part 1 after the header. Pair numbers in the no-reuse selector follow the pairing file. The all-pairs selector lists all 470 by service set, then equipment set.

The one type-consistent pairing combines four Phimai purchases with Si Khio office repairs of 166,000 and Phimai signs of 16,200. [Four service contracts](./v15.33/korat_services33.csv) had October end dates. The other two were signs at Si Khio, 41,340, and removal work at Phimai, 20,000. DGA and ACT agree on all four amounts and signature dates. Listed end dates come from CGD and DGA. A public ACT document index supplies an award and a contract summary for the repairs. The [source ledger](./v15.33/korat_sources33.csv) pins those two documents by their own hashes.

#### The calendar matters

All ten CGD files for the following fiscal year contain 4,947,686 records. The same trimmed office label gives [30 additional contracts](./v15.33/korat_contracts33.csv). The earliest signature is November 15, 2019. No new October signature appears within this scope.

| Contracts included | Rows | Disjoint pairs | Also match type |
| --- | ---: | ---: | ---: |
| Listed end in October 2019 | 13 | 1 | 1 |
| September signature or October end | 15 | 1 | 1 |
| Fiscal 2019 file set | 35 | 86 | 1 |
| Adding signatures through November | 37 | 91 | 1 |
| Deliberately including all later records | 65 | 43,875,983,510 | 180 |

The [last two rows](./v15.33/korat_groups33.csv) illustrate the effect of using later observations to explain an earlier balance. They supply no contemporaneous posting evidence. Multiplying the two marginal counts includes overlapping contracts. The joint count removes all such overlaps. The final row leaves the redundant product and the curtains breakdown blank. Its joint count was computed twice using separate integer partitions and checked with a third implementation.

**The contract difference of 85,926.83 remains open.** Assuming 6,840,530 through September, the [previous comparison](./v15.33/clearing_flows.csv) left 118,800 under the e-GP figure or 32,873.17 under DGA. The type-consistent equipment set includes curtains of 118,800. Their presence in a set cannot determine whether their charge remained in clearing. Split entries remain an alternative. The two service amounts explain an arithmetic total, with no verified journal key.

### Ban Phue and the September 2022 opening

The [FY 2565 CGD archive](https://data.go.th/dataset/cdg-contract-2565) was extended from one part to all ten. Of 4,762,677 records, 2,075 matched the Excise screen and [22 matched the area office](./v15.33/amount_contracts33.csv). Twenty regional-office records were excluded. All 22 list Mueang Udon Thani district. The historical construction project number did not appear. A contract signed in a different year need not be listed again.

The [August](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndy5/~edisp/uatucm469099.pdf#page=3) other-equipment account closes at zero and [September](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=3) opens at 340,680. Two of 4,194,304 subsets of the 22 contracts give that amount. Each requires twelve purchases and five services. All fourteen goods rows together total only 242,740.

* One combination includes three contracts signed during September. Requiring signatures before the opening removes it.
* The remaining combination uses the April shredder. The [April equipment account and clearing entries](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndu2/~edisp/uatucm456822.pdf#page=2) both match its price of 15,500. Reserving that contract for April leaves zero matches among 262,144 subsets. The nearest is 338,866, short by 1,814. Reserving it is an assumption.
* The [September equipment clearing account](https://www.excise.go.th/cs/groups/public/documents/document/dwnt/ndcx/~edisp/uatucm471028.pdf#page=2) carries 12,000 on both sides. An office purchase signed September 22 matches that amount. It comes too late to explain the opening. The 14,700 July comparison matches neither July equipment account.

The [54 office reports](./v15.33/amount_sources33.csv) also differ in coverage. From September 2022 through October 2026, 22 reports with zero signed totals show office buildings of 40,143,637.94. The 27 with nonzero totals show 10,350,000. There is no turnover on that line in this comparison. October 2025 names another office and is excluded. These balances alone cannot establish a transfer. [Asset lines](./v15.33/amount_assets33.csv) · [Subset and timing tests](./v15.33/amount_tests33.csv)

**The 574,613.72 contract difference remains open.** Both construction cases still require signed changes or a project reference connecting the actual settlement, reversal, deduction or capitalization entries.

### Can a company register identify a blank receipt?

[Fourteen ACT company files](https://opendata.actai.co/dataset/ds_002_001) contain 185,667 distinct keys. All eight printed offers from the two projects have the same company row by literal label and key. In the [record lookup](./v15.33/filing_lookup33.csv), S3R9372 means split 3, data record 9372. Positions are public-source locators. We omit direct names and business keys. The underlying public records remain identifiable.

* **Sa Kaeo.** Offers 4 and 5 match S3R9372 and S10R7037. The corresponding long qualification strings do not appear as company keys. For the contract entry, the printed key points to the earlier legal form at S6R2328. The printed label points to S6R6669, registered November 14, 2019, 55 days after the contract date. This distinction cannot assign the eighth receipt.
* **Toner.** The one printed offer matches S2R3208. The latest pull date in the inspected company files is February 10, 2023, before the May 10 filing and the May 12 registration of the later form. Neither the printed contract key nor name has a hit in these files. That absence cannot settle the missing filing.

The [DBD registration snapshots](https://opendata.dbd.go.th/th/dataset/dataset_11_03) and ACT observations have different vintages. Earlier forms show active in ACT and converted in the later register. An observed status does not date a conversion. [Registration checks](./v15.33/filing_forms33.csv) · [Source versions](./v15.33/filing_sources33.csv)

Among 37,576 qualification rows, 12,182 have a 13-digit key. In 8,915 of those, the literal label has exactly one company match. Of those 8,915, the key agrees in 8,725, points elsewhere in 185 and is absent in five. Thus a unique name lookup can disagree with a key lookup. [Control counts](./v15.33/filing_controls33.csv)

On December 29, all [27 previously checked case records and four monthly reports](./v15.33/case_sources33.csv) matched their retained bytes. The [four historical questions](./v15.33/followup.csv) remain open. Opening minima remain 71,400 and 2,450 below the lowest printed offers. Both receipt cases still require a shared reference linking the filing, quotation and committee entry. The discrepancies do not establish wrongdoing or loss.

## What changed in v15.32 · 28 December 2026

The [previous report](https://probing.you/PGE/v15.32/) checked the original offer table for order 88, method spellings and the four Phimai purchases.


## Scope and reproduction

In the [wider historical Excise sample](./v15.33/overlap_checks.csv), 631 of 695 projects list at least two entries. The labels PGE and B appear together on 45 lists. These name matches cannot establish list completeness or explain bidder conduct.

The first three groups below contain fifteen new tables. The 218 tables from v15.32 are unchanged. Fields ending in `_satang` use integer satang. Keep all 233 CSVs, the [verification script](./v15.33/check_snapshot.py) and the [hash list](./v15.33/SHA256SUMS.txt) in the version folder. Use Python 3.10 or later and run the first command there for an offline check. The second adds finer quantity grids, sensitivity checks and the exhaustive search over subsets.

```sh
python3 check_snapshot.py
python3 check_snapshot.py --quantities --controls --all-subsets
```

A successful replay checks consistency with the recorded inputs. Verifying source readings requires the originals. Two optional checks compare local copies against recorded hashes.

* Place the 20 files from the [ACT file index](./v15.33/source_files.csv) in a folder named `ACT` and run `python3 check_snapshot.py --act-dir ACT`. Record numbers start at one after the header.
* Place the 12 [fiscal 2566 files](https://data.go.th/dataset/cdg-contract-2566) in `FY2566` with the names in the [annual file index](./v15.33/annual_parts.csv). Run `python3 check_snapshot.py --fiscal-dir FY2566`.

To replay the two-year future-inclusive stress count as well, run this optional slower check in the version folder. It uses integer satang and only the Python standard library.

```sh
python3 -B -c "import check_snapshot as c; c.verify_joint33('.', True)"
```

## Table index

### Khorat contracts, two debit totals and date windows

[korat services33](./v15.33/korat_services33.csv) · [service sets33](./v15.33/service_sets33.csv) · [joint sets33](./v15.33/joint_sets33.csv) · [korat groups33](./v15.33/korat_groups33.csv)

[korat contracts33](./v15.33/korat_contracts33.csv) · [korat sources33](./v15.33/korat_sources33.csv)

### Udon office, asset lines and timing tests

[amount contracts33](./v15.33/amount_contracts33.csv) · [amount assets33](./v15.33/amount_assets33.csv) · [amount sources33](./v15.33/amount_sources33.csv) · [amount tests33](./v15.33/amount_tests33.csv)

### Filing labels and source versions

[filing sources33](./v15.33/filing_sources33.csv) · [filing forms33](./v15.33/filing_forms33.csv) · [filing lookup33](./v15.33/filing_lookup33.csv) · [filing controls33](./v15.33/filing_controls33.csv)

[case sources33](./v15.33/case_sources33.csv)

### Office accounts and contract combinations

[amount sources32](./v15.33/amount_sources32.csv) · [amount contracts32](./v15.33/amount_contracts32.csv) · [amount ledger32](./v15.33/amount_ledger32.csv) · [amount tests32](./v15.33/amount_tests32.csv)

[equipment sets32](./v15.33/equipment_sets32.csv)

### Printed offers and archiving

[filing panels32](./v15.33/filing_panels32.csv) · [filing repeats32](./v15.33/filing_repeats32.csv) · [filing groups32](./v15.33/filing_groups32.csv) · [filing sources32](./v15.33/filing_sources32.csv)

### Contract references and portal checks

[order links32](./v15.33/order_links32.csv) · [method counts32](./v15.33/method_counts32.csv) · [buyer sources32](./v15.33/buyer_sources32.csv) · [offer rows32](./v15.33/offer_rows32.csv)

[portal lines32](./v15.33/portal_lines32.csv) · [portal files32](./v15.33/portal_files32.csv)

### Workbook months and the April form

[calendar31](./v15.33/calendar31.csv) · [sheets31](./v15.33/sheets31.csv) · [repeats31](./v15.33/repeats31.csv) · [april31](./v15.33/april31.csv)

[monthly sources31](./v15.33/monthly_sources31.csv)

### Filing records and record types

[filing types31](./v15.33/filing_types31.csv) · [filing links31](./v15.33/filing_links31.csv) · [filing sources31](./v15.33/filing_sources31.csv)

### Office accounting scenarios

[amount sources31](./v15.33/amount_sources31.csv) · [amount tests31](./v15.33/amount_tests31.csv)

### Portal results and monthly contracts

[offer checks30](./v15.33/offer_checks30.csv) · [offer rows30](./v15.33/offer_rows30.csv) · [award notes30](./v15.33/award_notes30.csv) · [buyer files30](./v15.33/buyer_files30.csv)

[matched orders30](./v15.33/matched_orders30.csv) · [comparison tests30](./v15.33/comparison_tests30.csv) · [contract lines30](./v15.33/contract_lines30.csv)

### Historical filing lists and auction rows

[filing tests30](./v15.33/filing_tests30.csv) · [filing evidence30](./v15.33/filing_evidence30.csv) · [filing sources30](./v15.33/filing_sources30.csv)

### Udon and Khorat office accounts

[source lines30](./v15.33/source_lines30.csv) · [posting tests30](./v15.33/posting_tests30.csv)

### Udon guarantees and Bua Yai fine comparisons

[security sources29](./v15.33/security_sources29.csv) · [security bridge29](./v15.33/security_bridge29.csv) · [guarantee cohorts29](./v15.33/guarantee_cohorts29.csv) · [fine controls29](./v15.33/fine_controls29.csv)

### Filing order and repeated contract summaries

[filing tests29](./v15.33/filing_tests29.csv) · [filing examples29](./v15.33/filing_examples29.csv) · [filing cells29](./v15.33/filing_cells29.csv) · [document views29](./v15.33/document_views29.csv)

### Seven awards and their reference prices

[order chain29](./v15.33/order_chain29.csv) · [reference totals29](./v15.33/reference_totals29.csv) · [prior orders29](./v15.33/prior_orders29.csv) · [ebid terms29](./v15.33/ebid_terms29.csv)

[tender objects29](./v15.33/tender_objects29.csv) · [buyer files29](./v15.33/buyer_files29.csv)

### Service prices and buyer records

[buyer files28](./v15.33/buyer_files28.csv) · [buyer scope28](./v15.33/buyer_scope28.csv) · [service terms28](./v15.33/service_terms28.csv) · [price steps28](./v15.33/price_steps28.csv)

[reference tests28](./v15.33/reference_tests28.csv) · [order review28](./v15.33/order_review28.csv) · [offer rows28](./v15.33/offer_rows28.csv)

### Detailed lists and flat fields

[filing fields28](./v15.33/filing_fields28.csv) · [filing shapes28](./v15.33/filing_shapes28.csv) · [filing tests28](./v15.33/filing_tests28.csv)

### Office totals and conditional bounds

[carryover28](./v15.33/carryover28.csv) · [fine limits28](./v15.33/fine_limits28.csv) · [later entries28](./v15.33/later_entries28.csv) · [release limits28](./v15.33/release_limits28.csv)

### Archive placement and comparison groups

[filing files27](./v15.33/filing_files27.csv) · [filing groups27](./v15.33/filing_groups27.csv) · [filing pairs27](./v15.33/filing_pairs27.csv) · [filing matches27](./v15.33/filing_matches27.csv)

### Contract prices and deductions

[price intervals](./v15.33/price_intervals.csv) · [deduction tests](./v15.33/deduction_tests.csv) · [deduction windows](./v15.33/deduction_windows.csv)

### Service terms and selected prices

[basis sources](./v15.33/basis_sources.csv) · [service basis](./v15.33/service_basis.csv) · [selection months](./v15.33/selection_months.csv) · [selection rows](./v15.33/selection_rows.csv)

[selection checks](./v15.33/selection_checks.csv)

### Blank names in filing and qualification lists

[filing controls26](./v15.33/filing_controls26.csv) · [filing views](./v15.33/filing_views.csv) · [filing alignment](./v15.33/filing_alignment.csv)

### Monthly accounts and possible deductions

[posting limits](./v15.33/posting_limits.csv) · [posting offsets](./v15.33/posting_offsets.csv) · [posting windows](./v15.33/posting_windows.csv)

### Monthly reports, contract dates and index links

[monthly crosswalk](./v15.33/monthly_crosswalk.csv) · [monthly pool](./v15.33/monthly_pool.csv) · [order sources](./v15.33/order_sources.csv) · [project checks](./v15.33/project_checks.csv)

[candidate checks](./v15.33/candidate_checks.csv)

### Filing links and disclosure circulars

[filing replay](./v15.33/filing_replay.csv) · [filing bounds](./v15.33/filing_bounds.csv) · [filing sources](./v15.33/filing_sources.csv)

### Construction balances and accounting assumptions

[clearing inputs](./v15.33/clearing_inputs.csv) · [clearing flows](./v15.33/clearing_flows.csv) · [paired balances](./v15.33/paired_balances.csv) · [paired paths](./v15.33/paired_paths.csv)

### Award index, shared documents and dates

[award rows](./v15.33/award_rows.csv) · [document times](./v15.33/document_times.csv) · [link review](./v15.33/link_review.csv) · [archive checks](./v15.33/archive_checks.csv)

[date audit](./v15.33/date_audit.csv)

### Opening prices, omissions and supplier guides

[opening floor](./v15.33/opening_floor.csv) · [mask tests](./v15.33/mask_tests.csv) · [mask cases](./v15.33/mask_cases.csv) · [filing guides](./v15.33/filing_guides.csv)

### Ledger comparisons and stage allocations

[line tests](./v15.33/line_tests.csv) · [line matches](./v15.33/line_matches.csv) · [opening tests](./v15.33/opening_tests.csv) · [opening matches](./v15.33/opening_matches.csv)

### Publication dates and procedural changes

[date checks](./v15.33/date_checks.csv) · [outage index](./v15.33/outage_index.csv) · [source clocks](./v15.33/source_clocks.csv) · [package clocks](./v15.33/package_clocks.csv)

[transition sources](./v15.33/transition_sources.csv)

### Filing and appeal procedures

[instruments](./v15.33/instruments.csv) · [excise notices](./v15.33/excise_notices.csv) · [calendar windows](./v15.33/calendar_windows.csv) · [event routes](./v15.33/event_routes.csv)

[comparison sets](./v15.33/comparison_sets.csv) · [goods manual](./v15.33/goods_manual.csv)

### Project lists and recovery decisions

[benchmark](./v15.33/benchmark.csv) · [verified](./v15.33/verified.csv) · [recovery](./v15.33/recovery.csv) · [bids](./v15.33/bids.csv)

[gaps](./v15.33/gaps.csv) · [conflicts](./v15.33/conflicts.csv) · [context](./v15.33/context.csv) · [registers](./v15.33/registers.csv)

[annual](./v15.33/annual.csv) · [agreements](./v15.33/agreements.csv) · [followup](./v15.33/followup.csv) · [field audit](./v15.33/field_audit.csv)

### Comparisons of bidder lists

[overlap inputs](./v15.33/overlap_inputs.csv) · [overlap checks](./v15.33/overlap_checks.csv) · [overlap stress](./v15.33/overlap_stress.csv)

### Row positions and selected prices

[report check](./v15.33/report_check.csv) · [row checks](./v15.33/row_checks.csv) · [row order](./v15.33/row_order.csv) · [collector checks](./v15.33/collector_checks.csv)

[position checks](./v15.33/position_checks.csv) · [hidden prices](./v15.33/hidden_prices.csv) · [filing controls](./v15.33/filing_controls.csv) · [archived roles](./v15.33/archived_roles.csv)

[archived slots](./v15.33/archived_slots.csv)

### Archived sources and repeat checks

[source files](./v15.33/source_files.csv) · [source parts](./v15.33/source_parts.csv) · [archive coverage](./v15.33/archive_coverage.csv) · [source checks](./v15.33/source_checks.csv)

[document checks](./v15.33/document_checks.csv) · [attachment checks](./v15.33/attachment_checks.csv) · [search refresh](./v15.33/search_refresh.csv) · [case refresh](./v15.33/case_refresh.csv)

### Annual files and contract references

[service contracts](./v15.33/service_contracts.csv) · [service returns](./v15.33/service_returns.csv) · [service sample](./v15.33/service_sample.csv) · [annual lines](./v15.33/annual_lines.csv)

[annual parts](./v15.33/annual_parts.csv) · [agency scan](./v15.33/agency_scan.csv) · [agency parts](./v15.33/agency_parts.csv) · [fiscal review](./v15.33/fiscal_review.csv)

[construction files](./v15.33/construction_files.csv) · [cost bids](./v15.33/cost_bids.csv) · [contract fields](./v15.33/contract_fields.csv)

### Buyer records and matching choices

[buyer review](./v15.33/buyer_review.csv) · [buyer pairs](./v15.33/buyer_pairs.csv) · [buyer sources](./v15.33/buyer_sources.csv) · [selection log](./v15.33/selection_log.csv)

[selection controls](./v15.33/selection_controls.csv) · [pair candidates](./v15.33/pair_candidates.csv) · [key checks](./v15.33/key_checks.csv) · [year window](./v15.33/year_window.csv)

[window controls](./v15.33/window_controls.csv)

### Dates, names and legal forms

[date fields](./v15.33/date_fields.csv) · [date pairs](./v15.33/date_pairs.csv) · [date rules](./v15.33/date_rules.csv) · [form timing](./v15.33/form_timing.csv)

[legal forms](./v15.33/legal_forms.csv) · [display groups](./v15.33/display_groups.csv)

### Monthly schedules and construction records

[monthly reading](./v15.33/monthly_reading.csv) · [schedule index](./v15.33/schedule_index.csv) · [progress](./v15.33/progress.csv) · [drafts](./v15.33/drafts.csv)

[stage check](./v15.33/stage_check.csv) · [stage inputs](./v15.33/stage_inputs.csv) · [stage blocks](./v15.33/stage_blocks.csv) · [stage order](./v15.33/stage_order.csv)

[direction checks](./v15.33/direction_checks.csv)

### Prices, quantities and adjustment formulas

[survey lines](./v15.33/survey_lines.csv) · [price models](./v15.33/price_models.csv) · [estimate lines](./v15.33/estimate_lines.csv) · [quantity tests](./v15.33/quantity_tests.csv)

[whole fits](./v15.33/whole_fits.csv) · [nearby](./v15.33/nearby.csv) · [k rules](./v15.33/k_rules.csv) · [k months](./v15.33/k_months.csv)

[k ranges](./v15.33/k_ranges.csv) · [candidate prices](./v15.33/candidate_prices.csv)

### Office accounts and posting periods

[office periods](./v15.33/office_periods.csv) · [office refresh](./v15.33/office_refresh.csv) · [office trace](./v15.33/office_trace.csv) · [office choices](./v15.33/office_choices.csv)

[office stocks](./v15.33/office_stocks.csv) · [account checks](./v15.33/account_checks.csv) · [offset limits](./v15.33/offset_limits.csv) · [opening pairs](./v15.33/opening_pairs.csv)

### Balance paths and credit allocations

[stock paths](./v15.33/stock_paths.csv) · [credit share](./v15.33/credit_share.csv) · [boundary tests](./v15.33/boundary_tests.csv) · [boundary paths](./v15.33/boundary_paths.csv)

[timing checks](./v15.33/timing_checks.csv) · [amount stocks](./v15.33/amount_stocks.csv) · [amount timing](./v15.33/amount_timing.csv)

### Sensitivity to amounts and omitted entries

[amount replay](./v15.33/amount_replay.csv) · [amount bounds](./v15.33/amount_bounds.csv) · [amount relaxation](./v15.33/amount_relaxation.csv) · [amount omissions](./v15.33/amount_omissions.csv)

[amount subsets](./v15.33/amount_subsets.csv) · [amount choices](./v15.33/amount_choices.csv) · [amount witnesses](./v15.33/amount_witnesses.csv)
