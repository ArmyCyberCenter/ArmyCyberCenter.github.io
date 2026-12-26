"""Run python3 check_snapshot.py next to both CSVs. Python 3.9+ suffices.

Checks the published rows only. Source completeness and intent are outside scope.
THB totals use integer satang. A missing list stays unknown.
"""
from collections import Counter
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
                "scope stage listed pge peer dga_sha256 act_sha256",
    "benchmark": "id fy method winner satang stage listed pge peer pair act_sha256",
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
                check(tag + " flags", all(r[f] in ("True", "False") for f in flags))
                floor = (r["winner"] == "other") + sum(r[f] == "True" for f in ("pge", "peer"))
                check(tag + " list size", r["listed"].isdigit() and int(r["listed"]) >= max(1, floor))
                if r["winner"] != "other":
                    check(tag + " winner on list", r["pge" if r["winner"] == "PGE" else "peer"], "True")
                if not full:
                    check(tag + " joint flag", r["pair"], str(joint(r)))
            else:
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


def audit():
    detail, base = load("verified"), load("benchmark")
    v, b = list(detail.values()), list(base.values())
    check("detail counts", (len(v), stages(v)), (157, (76, 78, 3)))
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

    check("buyer counts", (len(b), stages(b)), (695, (323, 368, 4)))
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

    pairs = [r for r in b if joint(r)]
    check("joint detail count across buyers", sum(map(joint, v)), 34)
    check("buyer joint IDs", {r["id"] for r in pairs},
          {r["id"] for r in v if r["buyer"] == BUYER and joint(r)})
    check("joint awards", Counter(r["winner"] for r in pairs), {"PGE": 20, "B": 9})
    check("joint awards to others on published lists", sum(r["winner"] == "other" for r in pairs), 0)
    check("PGE listed on buyer projects awarded to others",
          sum(r["pge"] == "True" and r["winner"] == "other" for r in b), 0)
    for method, expected_counts, expected_pairs, bands in [
        ("SEL", (291, (147, 140, 4), 116, 90, 35, 35), (26, 18, 8, 25), ((11, 17), (1, 22))),
        ("EB", (404, (176, 228, 0), 173, 53, 7, 17), (3, 2, 1, 0), ((0, 0), (0, 9))),
    ]:
        rows = [r for r in b if r["method"] == method]
        listed = [r for r in rows if r["stage"] == "listed"]
        both = list(filter(joint, listed))
        check(method + " coverage", (len(rows), stages(rows), sum(int(r["listed"]) >= 2 for r in listed),
              sum(r["listed"] == "3" for r in listed), sum(r["pge"] == "True" for r in listed),
              sum(r["peer"] == "True" for r in listed)), expected_counts)
        check(method + " joint cases", (len(both), sum(r["winner"] == "PGE" for r in both),
              sum(r["winner"] == "B" for r in both), sum(r["listed"] == "3" for r in both)), expected_pairs)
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
          [(28, 19), (17, 11), (27, 18), (25, 16), (28, 20), (27, 18), (23, 19), (29, 20), (28, 19)])
    print("PASS   Totals, keys, overlap, lists, missingness and period checks agree.")


if __name__ == "__main__":
    audit()
