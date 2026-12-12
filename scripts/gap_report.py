"""Gap report: compare the controls you have with the crosswalk.

Give it a plain-text file listing what you already have, one item per line.
An item can be an ISO/IEC 27001:2022 Annex A ID (8.8), an ISO clause
(clause 6.1.2), a NIST CSF 2.0 subcategory (PR.PS-02) or a crosswalk ID
(SGX-015). Lines starting with # are ignored.

For each crosswalk row the report says:
  Covered  - you listed the SGX ID, or every ISO and NIST ref on the row
  Partial  - you listed some of the row's ISO or NIST refs
  Gap      - none of the row's refs are on your list

Usage:
  python scripts/gap_report.py examples/controls-we-have.sample.txt
  python scripts/gap_report.py my-controls.txt --csv mappings/sg-control-crosswalk.csv --out gap.md
"""
import argparse
import collections
import csv
import sys


def split(value):
    return [v.strip() for v in value.split(",") if v.strip()]


def load_have(path):
    have = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            item = line.split("#", 1)[0].strip()
            if item:
                have.add(item)
    return have


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def status(row, have):
    if row["id"] in have:
        return "Covered", []
    refs = split(row["iso27001_2022_ref"]) + split(row["nist_csf_2_ref"])
    missing = [r for r in refs if r not in have]
    if not missing:
        return "Covered", []
    if len(missing) < len(refs):
        return "Partial", missing
    return "Gap", missing


def build(rows, have):
    out, counts = [], collections.Counter()
    by_theme = collections.defaultdict(collections.Counter)
    detail = []
    for row in rows:
        s, missing = status(row, have)
        counts[s] += 1
        by_theme[row["theme"]][s] += 1
        if s != "Covered":
            detail.append((row, s, missing))
    total = len(rows)
    out.append("# Gap report\n")
    out.append(f"{counts['Covered']} of {total} crosswalk controls covered, "
               f"{counts['Partial']} partial, {counts['Gap']} gaps.\n")
    out.append("## By theme\n")
    out.append("| Theme | Covered | Partial | Gap |")
    out.append("|---|---|---|---|")
    for theme in sorted(by_theme):
        c = by_theme[theme]
        out.append(f"| {theme} | {c['Covered']} | {c['Partial']} | {c['Gap']} |")
    out.append("\n## Rows to look at\n")
    if not detail:
        out.append("None. Every row is covered by your list.")
    else:
        out.append("| ID | Status | MAS TRM | Control | Missing refs | Evidence to prepare (bank) |")
        out.append("|---|---|---|---|---|---|")
        order = {"Gap": 0, "Partial": 1}
        for row, s, missing in sorted(detail, key=lambda d: (order[d[1]], d[0]["id"])):
            out.append(f"| {row['id']} | {s} | {cell(row['mas_trm_ref'])} | {cell(row['control_summary'])} | "
                       f"{cell(', '.join(missing))} | {cell(row['evidence_bank'])} |")
    return "\n".join(out) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("have", help="text file listing the controls you have")
    p.add_argument("--csv", default="mappings/sg-control-crosswalk.csv")
    p.add_argument("--out", help="write the Markdown report here instead of printing it")
    a = p.parse_args(argv)
    with open(a.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    report = build(rows, load_have(a.have))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(report)
        print(f"Wrote {a.out}")
    else:
        sys.stdout.write(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
