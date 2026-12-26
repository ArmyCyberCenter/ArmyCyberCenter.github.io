"""Run python3 check_snapshot.py next to all six CSVs. Python 3.9+ suffices.

Checks the published rows only. Source completeness and intent are outside scope.
THB totals use integer satang. A missing list stays unknown.
"""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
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
                check(tag + " source", r["source"] in ("ACT", "DGA", "XLSX"))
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
        check(name + " required columns", set(columns), set(fields.split()))
        if name == "bids":
            check("only public bid fields", columns, fields.split())
        for row in table:
            check(name + " shape", None not in row and None not in row.values())
            yield row


def digest(field, value, required=False):
    if value or required:
        check(field, bool(re.fullmatch(r"[a-f0-9]{64}", value)))


def audit_recovery(detail, base):
    check("detail sources", Counter(r["source"] for r in detail.values()),
          {"ACT": 76, "DGA": 5, "XLSX": 3, "": 73})
    check("buyer sources", Counter(r["source"] for r in base.values()),
          {"ACT": 323, "DGA": 54, "XLSX": 44, "": 274})
    gaps = {}
    fields = ("id fy method title dga_date old_stage decision listed pge peer review buyer_url "
              "sheet_no sheet_row buyer_entries price_check index_url index_status index_entries "
              "month_document dga_sha256 buyer_sha256 index_sha256 previous_decision dga_result "
              "dga_entries dga_digest notice_url notice_sha256 case_note")
    for r in records("recovery", fields):
        k = r["id"]
        check("gap membership", k in base and k not in gaps)
        gaps[k] = r
        b = base[k]
        check(k + " old stage", r["old_stage"] in ("empty", "other-stage"))
        check(k + " earlier decision", r["previous_decision"] in ("XLSX", "INDEX", "HELD", "UNKNOWN"))
        check(k + " decision", r["decision"] in ("DGA", "XLSX", "HELD", "UNKNOWN"))
        for field in ("fy", "method", "listed", "pge", "peer"):
            check(k + " recovery " + field, r[field], b[field])
        d = date.fromisoformat(r["dga_date"])
        check(k + " date", d.isoformat(), r["dga_date"])
        check(k + " budget year", r["fy"], str(d.year + 543 + (d.month >= 10)))
        if k in detail:
            check(k + " detail date", detail[k]["date"], r["dga_date"])
        check(k + " DGA state", r["dga_result"] in ("returned", "empty"))
        check(k + " source priority", r["decision"] == "DGA", r["dga_result"] == "returned")
        check(k + " index status", r["index_status"] in ("priced", "no_bids", "unavailable"))
        check(k + " index count", bool(r["index_entries"]), r["index_status"] == "priced")
        if r["index_entries"]:
            check(k + " index also covered by DGA", r["decision"], "DGA")
        for col in ("listed", "index_entries", "buyer_entries", "sheet_no", "sheet_row"):
            if r[col]:
                check(k + " " + col, bool(re.fullmatch(r"[1-9][0-9]*", r[col])))
        for field in ("dga_sha256", "dga_digest", "buyer_sha256", "notice_sha256", "index_sha256"):
            digest(k + " " + field, r[field], field in ("dga_sha256", "dga_digest") or
                   (field == "buyer_sha256" and r["decision"] == "XLSX") or
                   (field == "index_sha256" and r["index_status"] != "unavailable"))
        for tag in ("buyer", "notice"):
            url = r[tag + "_url"]
            check(k + " " + tag + " URL and digest", bool(url), bool(r[tag + "_sha256"]))
            if url:
                check(k + " public " + tag + " link", url.startswith("https://www.excise.go.th/"))
        if r["decision"] == "DGA":
            check(k + " DGA bidder count", r["dga_entries"], r["listed"])
        else:
            check(k + " no returned list", r["dga_entries"] in ("", "0"))
        if r["decision"] == "XLSX":
            check(k + " buyer count", r["buyer_entries"], r["listed"])
            check(k + " buyer locator", bool(r["buyer_url"] and r["sheet_no"] and r["sheet_row"]))
        if r["decision"] in ("DGA", "XLSX"):
            check(k + " accepted list", (b["stage"], b["source"]), ("listed", r["decision"]))
        else:
            check(k + " unresolved", (b["stage"], b["source"]), (r["old_stage"], ""))
            check(k + " no unknown counts", (r["listed"], r["pge"], r["peer"]), ("", "", ""))
        if r["previous_decision"] == "HELD" and r["decision"] == "XLSX":
            check(k + " additional notice", bool(r["notice_url"] and r["case_note"].strip()))
    check("gap set", set(gaps), {k for k, r in base.items() if r["source"] != "ACT"})
    check("old gaps by method and stage", Counter((r["method"], r["old_stage"]) for r in gaps.values()),
          {("SEL", "empty"): 140, ("SEL", "other-stage"): 4, ("EB", "empty"): 228})
    check("previous to current decisions",
          Counter((r["previous_decision"], r["decision"]) for r in gaps.values()), {
              ("XLSX", "DGA"): 34, ("XLSX", "XLSX"): 39, ("INDEX", "DGA"): 10,
              ("HELD", "DGA"): 5, ("HELD", "XLSX"): 5, ("HELD", "HELD"): 6,
              ("UNKNOWN", "DGA"): 5, ("UNKNOWN", "UNKNOWN"): 268,
          })
    check("DGA outcomes", Counter(r["dga_result"] for r in gaps.values()), {"returned": 54, "empty": 318})
    check("index coverage", Counter(r["index_status"] for r in gaps.values()),
          {"priced": 25, "no_bids": 345, "unavailable": 2})
    recovered = {k for k, r in gaps.items() if r["decision"] in ("DGA", "XLSX")}
    check("new coverage by earlier stage", Counter(gaps[k]["old_stage"] for k in recovered),
          {"other-stage": 4, "empty": 94})
    check("distinct project detail digests", len({r["dga_sha256"] for r in gaps.values()}), len(gaps))
    check("index vs DGA list size differences", {k for k, r in gaps.items() if r["index_entries"]
                                   and r["index_entries"] != r["dga_entries"]}, {"68109283386"})
    check("new DGA rows in prior buyer count differences",
          {k: gaps[k]["listed"] for k in ("68099573628", "68109222637", "68109223410")},
          {"68099573628": "3", "68109222637": "3", "68109223410": "3"})
    check("source by year and method", Counter(
        (base[k]["source"], base[k]["fy"], base[k]["method"]) for k in recovered), {
            ("DGA", "2569", "SEL"): 16, ("DGA", "2569", "EB"): 38,
            ("XLSX", "2568", "SEL"): 10, ("XLSX", "2568", "EB"): 21,
            ("XLSX", "2569", "SEL"): 13,
        })
    check("new buyer listings", {k for k in recovered if gaps[k]["previous_decision"] == "HELD"
                                  and gaps[k]["decision"] == "XLSX"},
          {"67099651126", "67119102563", "67129108270", "67129514936", "68099386066"})
    check("held projects now covered by DGA", {k for k in recovered if gaps[k]["previous_decision"] == "HELD"
                                                and gaps[k]["decision"] == "DGA"},
          {"68099521729", "68099674396", "68109133081", "68109195150", "68109283386"})
    check("new joint projects since original", {k for k in recovered if joint(base[k])},
          {"67099427294", "68119013523"})
    for k, target in {
        "67099427294": ("2568", "SEL", "comparison", "B", "3", "XLSX"),
        "68119013523": ("2569", "EB", "new", "PGE", "2", "DGA"),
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
    check("bid slots", counts, {"DGA": 151, "XLSX": 113})
    check("slot labels by source", Counter((base[k]["source"], value)
          for k, group in slots.items() for value in group.values()), {
              ("DGA", "PGE"): 2, ("DGA", "B"): 6, ("DGA", "other"): 143,
              ("XLSX", "PGE"): 2, ("XLSX", "B"): 2, ("XLSX", "other"): 109,
          })
    for k, group in slots.items():
        row = base[k]
        check(k + " slot sequence", sorted(group), list(range(1, int(row["listed"]) + 1)))
        aliases = Counter(group.values())
        for label, field in (("PGE", "pge"), ("B", "peer")):
            check(k + " alias count " + label, aliases[label], int(row[field] == "True"))
        check(k + " award alias present", aliases[row["winner"]] >= 1)
    print(f"Original gaps {len(gaps)}   recovered {len(recovered)}   slots {sum(counts.values())}")
    print("DGA returned 54 lists. Another 44 projects use buyer lists. There are 274 remaining gaps.")
    for sources, expected in [
        ({"ACT"}, (323, 29)), ({"ACT", "DGA"}, (377, 30)), ({"ACT", "DGA", "XLSX"}, (421, 31)),
    ]:
        subset = [r for r in base.values() if r["source"] in sources]
        observed = (len(subset), sum(map(joint, subset)))
        check("source sensitivity", observed, expected)
        labels = "+".join(t for t in ("ACT", "DGA", "XLSX") if t in sources)
        print(f"  {labels}   {observed[1]} joint among {observed[0]} lists")


# Fixed project-level controls independent of row order and line endings.
# The digests cover amounts, classifications and stage fields in these public files.
def verify_baseline(table, dataset):
    expected = {
        "verified": "29426a63eb808ed4741ac9fa723b1fefab0175f154812da9f1eae72466e82ab1",
        "benchmark": "f2c212fda08d49079cb1dcc0c4d402bd2021c3657ff2886c38348b6a4de21477",
    }
    fields = "id fy method winner satang stage listed pge peer source".split()
    if table == "verified":
        fields.extend("date scope buyer previous_fy budget estimate".split())
    payload = "\n".join("\t".join(dataset[key][f] for f in fields) for key in sorted(dataset))
    check(table + " project controls", sha256(payload.encode("utf-8")).hexdigest(), expected[table])


def audit():
    detail, base = load("verified"), load("benchmark")
    v, b = list(detail.values()), list(base.values())
    for table, dataset in (("verified", detail), ("benchmark", base)):
        verify_baseline(table, dataset)
    check("detail counts", (len(v), stages(v)), (157, (84, 71, 2)))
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

    check("buyer counts", (len(b), stages(b)), (695, (421, 274, 0)))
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
        ("SEL", (291, (186, 105, 0), 147, 109, 36, 37), (27, 18, 9, 26), ((11, 17), (1, 22))),
        ("EB", (404, (235, 169, 0), 230, 71, 10, 23), (4, 3, 1, 0), ((0, 0), (0, 9))),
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
              [(54, 13), (132, 14)] if method == "SEL" else [(50, 0), (185, 4)])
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



def check_gaps():
    source=load("benchmark")
    r={row["id"]:row for row in records("recovery","id fy method title dga_date old_stage decision listed pge peer review buyer_url sheet_no sheet_row buyer_entries price_check index_url index_status index_entries month_document dga_sha256 buyer_sha256 index_sha256 previous_decision dga_result dga_entries dga_digest notice_url notice_sha256 case_note")}
    g={}
    for row in records("gaps","id fy method stage unit archive_count archive_readable archive_missing monthly_status reason_code next_record"):
        key=row["id"]
        check(key+" new gap row",key in source and key not in g and key in r)
        g[key]=row
        for k in ("fy","method"):
            check(key+" "+k,row[k],source[key][k])
        check(key+" unresolved",row["stage"],r[key]["decision"])
        check(key+" prior list",source[key]["listed"],"")
        check(key+" empty response",r[key]["dga_result"],"empty")
        check(key+" month",row["monthly_status"],r[key]["month_document"])
        check(key+" next record",len(row["next_record"])>24)
        total,read,missing=(int(row[k])for k in ("archive_count","archive_readable","archive_missing"))
        check(key+" archive",min(read,missing)>=0 and read+missing==total)
        if row["stage"]=="UNKNOWN":
            check(key+" custody",row["reason_code"],row["unit"].upper()+"_REGISTER")
    check("gap coverage",set(g),{k for k in source if not source[k]["listed"]})
    check("gap units",Counter((x["unit"],x["stage"]) for x in g.values()),
          {("central","HELD"):6,("central","UNKNOWN"):177,("regional","UNKNOWN"):91})
    check("gap availability",Counter(x["monthly_status"] for x in g.values()),
          {"text":136,"scan":122,"no_index_entry":15,"unavailable":1})
    check("link-bearing projects",sum(int(a["archive_count"])>0 for a in g.values()),11)
    check("archive counts",[sum(int(v[c])for v in g.values()) for c in ("archive_count","archive_readable","archive_missing")],[31,28,3])
    conflicts={}
    for a in records("conflicts","id fy method reason_code reason request monthly_url monthly_pdf_url notice_url sheet_no row monthly_pdf_page monthly_pdf_line"):
        k=a["id"]
        check("conflict membership",k not in conflicts and k in g)
        conflicts[k]=a
        for tag in ("fy","method","reason_code"):
            check("conflict tag "+tag,a[tag],g[k][tag])
        for tag,key in [("notice_url","notice_url"),("monthly_url","buyer_url"),("sheet_no","sheet_no"),("row","sheet_row")]:
            check("consistent "+tag,a[tag],r[k][key])
        check("document request",a["request"],g[k]["next_record"])
        check("reason given",len(a["reason"])>30)
        check("PDF locator",a["monthly_pdf_url"].startswith("https://www.excise.go.th/") and int(a["monthly_pdf_page"])>0)
    check("conflict set",set(conflicts),{k for k,v in r.items() if v["decision"]=="HELD"})
    check("conflict reasons",Counter(v["reason_code"]for v in conflicts.values()),
          {"METHOD_IN_NAME_FIELD":1,"WINNER_ECHO":2,"REPEATED_BLOCK":1,"CONFLICTING_AWARD":1,"MALFORMED_OFFER":1})
    print("PASS   All 274 unresolved IDs, six dispositions, sources, next records and 31 attachment outcomes reconcile.")

if __name__ == "__main__":
    audit()
    check_gaps()

    context=list(records("context","id role page section match explicit_id url sha256 listed pair"))
    check("eight contextual forms",len(context),8)
    check("eight distinct sources",len(set(r["sha256"]for r in context)),8)
    check("six provisional inquiries",sorted(r["id"]for r in context if r["role"]=="market_inquiry"),sorted(r["id"]for r in csv.DictReader(open(HERE/"conflicts.csv"))))
    check("row 21 comparisons",sorted((r["id"],r["role"])for r in context if r["role"]!="market_inquiry"),[("67099551533","other_announcement"),("67099551533","other_reference")])
    for r in context:
        check("no bidder inference",(r["listed"],r["pair"]),("",""))
        check("source and page",r["url"].startswith("https://www.excise.go.th/") and r["page"]=="1")
        digest("context digest",r["sha256"],True)
    print("PASS   Six preliminary price forms and two other-project controls remain outside bidder totals.")
