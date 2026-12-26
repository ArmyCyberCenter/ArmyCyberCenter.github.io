"""Run python3 check_snapshot.py next to all four CSVs. Python 3.9+ suffices.

Checks the published rows only. Source completeness and intent are outside scope.
THB totals use integer satang. A missing list stays unknown.
"""
from collections import Counter, defaultdict
import csv
from datetime import date
from decimal import Decimal
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
BUYER = "กรมสรรพสามิต"
METHODS = ("SEL", "EB")
YEARS = range(2561, 2570)
HEADERS = {
    "verified": "id fy previous_fy date buyer title method winner satang budget estimate "
                "scope stage listed pge peer dga_sha256 act_sha256 source",
    "benchmark": "id fy method winner satang stage listed pge peer pair act_sha256 source",
}


def check(label, observed, expected=True):
    if observed != expected:
        raise SystemExit(f"FAIL {label}  expected {expected!r}  observed {observed!r}")


def joint(row):
    return row["pge"] == row["peer"] == "True"


def load(name):
    full = name == "verified"
    data = {}
    with (HERE / f"{name}.csv").open(encoding="utf-8-sig", newline="") as source:
        table = csv.DictReader(source)
        check(name + " columns", table.fieldnames, HEADERS[name].split())
        for n, r in enumerate(table, 2):
            tag = f"{name} record {n}"
            check(tag + " shape", None not in r and None not in r.values())
            key = r["id"]
            check(tag + " key", bool(re.fullmatch("[0-9]{11}", key)) and key not in data)
            check(tag + " winner", r["winner"] in ("PGE", "B", "other"))
            check(tag + " method", r["method"] in (METHODS + ("SP", "SPEC") if full else METHODS))
            check(tag + " amount", bool(re.fullmatch("[1-9][0-9]*", r["satang"])))
            for f in (("act_sha256", "dga_sha256") if full else ("act_sha256",)):
                check(tag + " " + f, bool(re.fullmatch("[a-f0-9]{64}", r[f])))
            if full:
                d = date.fromisoformat(r["date"])
                check(tag + " date", d.isoformat(), r["date"])
                check(tag + " FY", r["fy"], str(d.year + 543 + (d.month >= 10)))
                check(tag + " details", bool(r["buyer"].strip() and r["title"].strip()))
                for f in ("budget", "estimate"):
                    check(tag + " " + f, bool(re.fullmatch(r"[0-9]+\.[0-9]{2}", r[f])))
                prior = r["scope"] == "prior"
                check(tag + " old FY", bool(r["previous_fy"]), prior)
                if prior:
                    check(tag + " old year", r["previous_fy"] in map(str, range(2558, 2570)))
            else:
                years = list(map(int, r["fy"].split("|")))
                check(tag + " FY labels", years, sorted(set(years).intersection(YEARS)))
            flags = ["pge", "peer"] + ([] if full else ["pair"])
            if r["stage"] == "listed":
                check(tag + " source", r["source"] in ("ACT", "XLSX", "INDEX"))
                check(tag + " flags", all(r[f] in ("True", "False") for f in flags))
                floor = (r["winner"] == "other") + sum(r[f] == "True" for f in ("pge", "peer"))
                check(tag + " list size", r["listed"].isdigit() and int(r["listed"]) >= max(1, floor))
                if r["winner"] != "other":
                    check(tag + " winner on list", r["pge" if r["winner"] == "PGE" else "peer"], "True")
                if not full:
                    check(tag + " joint flag", r["pair"], str(joint(r)))
            else:
                check(tag + " source", r["source"], "")
                check(tag + " stage", r["stage"] in ("empty", "other-stage"))
                check(tag + " unknown flags", all(r[f] == "" for f in ["listed"] + flags))
            data[key] = r
    return data


def totals(rows):
    return len(rows), sum(int(r["satang"]) for r in rows)


def share(n, d):
    return f"{Decimal(n) * 100 / d:.2f}%" if d else "undefined"


def stages(rows):
    return tuple(sum(r["stage"] == stage for r in rows) for stage in ("listed", "empty", "other-stage"))


def records(name, fields):
    with (HERE / f"{name}.csv").open(encoding="utf-8-sig", newline="") as source:
        table = csv.DictReader(source)
        columns = table.fieldnames or []
        check(name + " unique columns", len(columns), len(set(columns)))
        check(name + " required columns", set(fields.split()) <= set(columns))
        if name == "bids":
            check("only public bid fields", columns, fields.split())
        for row in table:
            check(name + " shape", None not in row and None not in row.values())
            yield row


def audit_recovery(detail, base):
    # Existing lists and recovered lists are disjoint by project.
    check("detail sources", Counter(r["source"] for r in detail.values()),
          {"ACT": 76, "XLSX": 6, "": 75})
    check("buyer sources", Counter(r["source"] for r in base.values()),
          {"ACT": 323, "XLSX": 73, "INDEX": 10, "": 289})
    gaps = {}
    for r in records("recovery", "id fy method old_stage decision listed pge peer price_check review "
                     "buyer_entries index_status index_entries dga_sha256 buyer_sha256 index_sha256"):
        k = r["id"]
        check("gap membership", k in base and k not in gaps)
        gaps[k] = r
        b = base[k]
        check(k + " old stage", r["old_stage"] in ("empty", "other-stage"))
        check(k + " decision", r["decision"] in ("XLSX", "INDEX", "HELD", "UNKNOWN"))
        for field in ("fy", "method", "listed", "pge", "peer"):
            check(k + " recovery " + field, r[field], b[field])
        buyer = r["decision"] == "XLSX"
        indexed = r["index_status"] == "priced"
        check(k + " reference count", bool(r["index_entries"]), indexed)
        check(k + " buyer count", r["buyer_entries"], r["listed"] if buyer else "")
        check(k + " price field", r["price_check"] in (("structured", "hold") if buyer else ("",)))
        check(k + " count review", r["review"] == "different_count",
              buyer and indexed and r["buyer_entries"] != r["index_entries"])
        for tag in ("dga", "buyer", "index"):
            digest = r[tag + "_sha256"]
            required = tag == "dga" or (tag == "buyer" and buyer) or (
                tag == "index" and r["index_status"] != "unavailable")
            if digest or required:
                check(k + " " + tag + " digest format", bool(re.fullmatch("[a-f0-9]{64}", digest)))
        if r["decision"] == "INDEX":
            check(k + " index list", (indexed, r["index_entries"]), (True, r["listed"]))
        if r["decision"] in ("XLSX", "INDEX"):
            check(k + " accepted", (b["stage"], b["source"]), ("listed", r["decision"]))
        else:
            check(k + " unresolved", (b["stage"], b["source"]), (r["old_stage"], ""))
    check("gap set", set(gaps), {k for k, r in base.items() if r["source"] != "ACT"})
    check("old missing by method and stage", Counter((r["method"], r["old_stage"]) for r in gaps.values()),
          {("SEL", "empty"): 140, ("SEL", "other-stage"): 4, ("EB", "empty"): 228})
    check("decisions", Counter(r["decision"] for r in gaps.values()),
          {"XLSX": 73, "INDEX": 10, "HELD": 16, "UNKNOWN": 273})
    check("price checks", Counter(r["price_check"] for r in gaps.values()),
          {"structured": 66, "hold": 7, "": 299})
    check("index coverage", Counter(r["index_status"] for r in gaps.values()),
          {"priced": 25, "no_bids": 345, "unavailable": 2})
    differing = {k for k, r in gaps.items() if r["review"] == "different_count"}
    check("buyer and index count differences", differing, {"68109223410", "68109222637"})
    for k in differing:
        check(k + " buyer count retained", (gaps[k]["listed"], gaps[k]["index_entries"]), ("2", "3"))
    check("both sources", sum(bool(r["buyer_entries"] and r["index_entries"]) for r in gaps.values()), 13)
    check("held price fields", {k for k, r in gaps.items() if r["price_check"] == "hold"},
          {"68069613513", "67119077086", "69049020291", "69029446362", "68119006172", "68069335890", "68119013523"})
    check("held index projects", {k for k, r in gaps.items() if r["decision"] == "HELD" and r["index_entries"]},
          {"68109195150", "68109283386"})
    check("amount discrepancy excluded", gaps["68099386066"]["decision"], "HELD")
    recovered = {k for k, r in gaps.items() if r["decision"] in ("XLSX", "INDEX")}
    check("recovery method and source", Counter((base[k]["method"], base[k]["source"]) for k in recovered),
          {("SEL", "XLSX"): 31, ("EB", "XLSX"): 42, ("EB", "INDEX"): 10})
    check("new joint projects", {k for k in recovered if joint(base[k])}, {"67099427294", "68119013523"})
    for k, target in {
        "67099427294": ("2568", "SEL", "comparison", "B", "3", "XLSX"),
        "68119013523": ("2569", "EB", "new", "PGE", "2", "XLSX"),
    }.items():
        r = detail[k]
        check(k + " joint appearance", joint(r))
        check(k + " scope retained", tuple(r[f] for f in ("fy", "method", "scope", "winner", "listed", "source")), target)

    slots = defaultdict(dict)
    counts = Counter()
    for r in records("bids", "id slot alias source"):
        k, slot, alias = r["id"], r["slot"], r["alias"]
        check("accepted list only", k in recovered)
        check(k + " slot", bool(re.fullmatch("[1-9][0-9]*", slot)) and int(slot) not in slots[k])
        check(k + " alias", alias in ("PGE", "B", "other"))
        check(k + " bid source", r["source"], base[k]["source"])
        slots[k][int(slot)] = alias
        counts[r["source"]] += 1
    check("accepted projects represented once per list", set(slots), recovered)
    check("bid slots", counts, {"XLSX": 179, "INDEX": 42})
    for k, group in slots.items():
        row = base[k]
        check(k + " slot sequence", sorted(group), list(range(1, int(row["listed"]) + 1)))
        aliases = Counter(group.values())
        for label, field in (("PGE", "pge"), ("B", "peer")):
            check(k + " alias count " + label, aliases[label], int(row[field] == "True"))
        check(k + " award alias present", aliases[row["winner"]] >= 1)
    check("structured-price slots", sum(len(slots[k]) for k in recovered if gaps[k]["price_check"] == "structured"), 155)
    print("Price checks   66 structured   7 held for prices only   2 list count differences")
    print("Excluded from recovered lists   16 held   273 unknown")
    print(f"Original gaps {len(gaps)}   recovered {len(recovered)}   slots {sum(counts.values())}")
    # A project can have multiple contracts. These counts describe observed project lists.
    for sources, expected in [
        ({"ACT"}, (323, 29)), ({"ACT", "XLSX"}, (396, 31)), ({"ACT", "XLSX", "INDEX"}, (406, 31)),
    ]:
        subset = [r for r in base.values() if r["source"] in sources]
        observed = (len(subset), sum(map(joint, subset)))
        check("source sensitivity", observed, expected)
        labels = "+".join(t for t in ("ACT", "XLSX", "INDEX") if t in sources)
        print(f"  {labels}   {observed[1]} joint among {observed[0]} lists")


def audit():
    detail, base = load("verified"), load("benchmark")
    v, b = list(detail.values()), list(base.values())
    check("detail counts", (len(v), stages(v)), (157, (82, 72, 3)))
    check("scope and winner", Counter((r["scope"], r["winner"]) for r in v), {
        ("prior", "PGE"): 75, ("prior", "B"): 11, ("prior", "other"): 5,
        ("new", "PGE"): 7, ("comparison", "B"): 59,
    })
    shifts = [r for r in v if r["previous_fy"] and r["previous_fy"] != r["fy"]]
    check("FY differences", Counter(r["winner"] for r in shifts), {"PGE": 6, "B": 2, "other": 3})
    awards = [r for r in v if r["winner"] == "PGE"]
    previous = [r for r in awards if r["scope"] == "prior"]
    added = [r for r in awards if r["scope"] == "new"]
    check("prior awards", totals(previous), (75, 207812160000))
    check("added awards", totals(added), (7, 26230000000))
    check("all awards", totals(awards), (82, 234042160000))
    check("net change", tuple(a - p for a, p in zip(totals(awards), totals(previous))), totals(added))
    check("new FY", {r["fy"] for r in added}, {"2569"})
    check("award buyers", len({r["buyer"] for r in awards}), 5)
    for label, group, target in [
        ("prior", previous, (72, 206028160000)), ("added", added, (6, 25355000000)),
        ("all", awards, (78, 231383160000)),
    ]:
        count, amount = totals(group)
        n, value = totals([r for r in group if r["buyer"] == BUYER])
        check(label + " buyer subset", (n, value), target)
        print(f"PGE {label}   {count} awards   {Decimal(amount)/100:,.2f} THB   "
              f"buyer shares by count {share(n, count)} and by value {share(value, amount)}")

    check("buyer counts", (len(b), stages(b)), (695, (406, 288, 1)))
    hits = Counter(int(y) for r in b for y in r["fy"].split("|"))
    check("FY hits", tuple(hits[y] for y in YEARS), (71, 93, 104, 95, 63, 69, 67, 50, 84))
    repeated = [(r["fy"], r["method"], r["pair"]) for r in b if "|" in r["fy"]]
    check("cross-year project counted once", repeated, [("2563|2564", "EB", "False")])
    same = detail.keys() & base.keys()
    expected = {r["id"] for r in v if r["buyer"] == BUYER and r["method"] in METHODS
                and int(r["fy"]) in YEARS}
    check("overlap from details", same, expected)
    check("overlap from buyer", same, {r["id"] for r in b if r["winner"] in ("PGE", "B")})
    check("overlap and union", (len(same), len(detail.keys() | base.keys())), (97, 755))
    for key in same:
        for field in detail[key].keys() & base[key].keys():
            check(f"overlap {key} {field}", detail[key][field], base[key][field])
    print(f"FY hits {sum(hits.values())}   unique buyer projects {len(b)}   overlap {len(same)}")

    audit_recovery(detail, base)
    pairs = [r for r in b if joint(r)]
    check("joint detail count across buyers", sum(map(joint, v)), 36)
    check("buyer joint IDs", {r["id"] for r in pairs},
          {r["id"] for r in v if r["buyer"] == BUYER and joint(r)})
    check("joint awards", Counter(r["winner"] for r in pairs), {"PGE": 21, "B": 10})
    check("joint awards to others on published lists", sum(r["winner"] == "other" for r in pairs), 0)
    check("PGE listed on buyer projects awarded to others",
          sum(r["pge"] == "True" and r["winner"] == "other" for r in b), 0)
    for method, expected_counts, expected_pairs, bands in [
        ("SEL", (291, (178, 112, 1), 139, 102, 36, 36), (27, 18, 9, 26), ((11, 17), (1, 22))),
        ("EB", (404, (228, 176, 0), 223, 65, 9, 23), (4, 3, 1, 0), ((0, 0), (0, 9))),
    ]:
        rows = [r for r in b if r["method"] == method]
        listed = [r for r in rows if r["stage"] == "listed"]
        both = list(filter(joint, listed))
        check(method + " coverage", (len(rows), stages(rows), sum(int(r["listed"]) >= 2 for r in listed),
              sum(r["listed"] == "3" for r in listed), sum(r["pge"] == "True" for r in listed),
              sum(r["peer"] == "True" for r in listed)), expected_counts)
        check(method + " joint cases", (len(both), sum(r["winner"] == "PGE" for r in both),
              sum(r["winner"] == "B" for r in both), sum(r["listed"] == "3" for r in both)), expected_pairs)
        periods = []
        for early in (True, False):
            period_lists = [r for r in listed if (int(r["fy"].split("|")[0]) <= 2562) == early]
            periods.append((len(period_lists), sum(map(joint, period_lists))))
        check(method + " joint cases by period", periods,
              [(54, 13), (124, 14)] if method == "SEL" else [(50, 0), (178, 4)])
        print(f"{method}   {len(both)} joint among {len(listed)} lists   "
              f"{len(rows)-len(listed)} unknown   joint share among lists {share(len(both), len(listed))}")
        for early, target in zip((True, False), bands):
            wins = [r for r in rows if r["winner"] == "PGE" and (int(r["fy"]) <= 2562) == early]
            in_band = sum(2300000000 <= int(r["satang"]) < 2500000000 for r in wins)
            check(method + " band", (in_band, len(wins)), target)
            period = "2561-2562" if early else "2563-2569"
            print(f"  FY {period}   PGE in [23,25) million THB   {in_band}/{len(wins)}   "
                  f"{share(in_band, len(wins))}")
    omitted = []
    for year in YEARS:
        kept = [r for r in pairs if int(r["fy"]) != year]
        omitted.append((len(kept), sum(r["winner"] == "PGE" for r in kept)))
    check("omit each FY from joint cases", omitted,
          [(30, 20), (19, 12), (29, 19), (27, 17), (30, 21), (29, 19), (25, 20), (30, 21), (29, 19)])
    print("PASS   Totals, keys, overlap, sources, lists, missingness and period checks agree.")


if __name__ == "__main__":
    audit()
