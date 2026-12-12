"""Check the crosswalk CSV.

Checks: required columns, ID format and uniqueness, allowed mapping_strength
values, non-empty key fields, and that every ISO/IEC 27001:2022 Annex A ID,
ISO clause, NIST CSF 2.0 subcategory and MAS Cyber Hygiene paragraph is a
real identifier.

Usage: python scripts/validate_mapping.py [path/to/crosswalk.csv]
"""
import csv
import re
import sys

REQUIRED = ["id", "theme", "mas_trm_ref", "control_summary", "pdpa_ref", "csa_ccop_topic",
            "iso27001_2022_ref", "nist_csf_2_ref", "mapping_strength", "evidence_bank",
            "evidence_telco", "typical_owner", "review_frequency", "notes"]
OPTIONAL = ["mas_trm_paragraphs", "mas_cyber_hygiene_ref"]
ALLOWED = {"Full", "Partial", "Related"}

# ISO/IEC 27001:2022 Annex A: 5.1-5.37, 6.1-6.8, 7.1-7.14, 8.1-8.34 (93 controls)
ISO_ANNEX_A = {f"{t}.{n}" for t, last in ((5, 37), (6, 8), (7, 14), (8, 34))
               for n in range(1, last + 1)}
ISO_CLAUSE = re.compile(r"^clause (4|5|6|7|8|9|10)(\.\d+){0,2}$")

# NIST CSF 2.0 subcategories (106)
CSF = {
    "GV.OC": range(1, 6), "GV.RM": range(1, 8), "GV.RR": range(1, 5), "GV.PO": range(1, 3),
    "GV.OV": range(1, 4), "GV.SC": range(1, 11),
    "ID.AM": [1, 2, 3, 4, 5, 7, 8], "ID.RA": range(1, 11), "ID.IM": range(1, 5),
    "PR.AA": range(1, 7), "PR.AT": range(1, 3), "PR.DS": [1, 2, 10, 11],
    "PR.PS": range(1, 7), "PR.IR": range(1, 5),
    "DE.CM": [1, 2, 3, 6, 9], "DE.AE": [2, 3, 4, 6, 7, 8],
    "RS.MA": range(1, 6), "RS.AN": [3, 6, 7, 8], "RS.CO": [2, 3], "RS.MI": [1, 2],
    "RC.RP": range(1, 7), "RC.CO": [3, 4],
}
NIST_CSF_2 = {f"{cat}-{n:02d}" for cat, nums in CSF.items() for n in nums}

# MAS Notice on Cyber Hygiene (FSM-N06 and sister notices), paragraph 4
CYBER_HYGIENE = {"4.1", "4.2", "4.2(a)", "4.2(b)", "4.3", "4.3(a)", "4.3(b)", "4.3(c)",
                 "4.4", "4.5", "4.6", "4.6(a)", "4.6(b)"}
ID_FORMAT = re.compile(r"^SGX-\d{3}$")


def split(value):
    return [v.strip() for v in value.split(",") if v.strip()]


def main(path):
    errors, seen = [], set()
    with open(path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (r.fieldnames or [])]
        if missing:
            sys.exit(f"Missing columns: {missing}")
        for n, row in enumerate(r, start=2):
            rid = row["id"]
            if not ID_FORMAT.match(rid):
                errors.append(f"line {n}: id {rid!r} is not SGX-###")
            if rid in seen:
                errors.append(f"line {n}: duplicate id {rid}")
            seen.add(rid)
            if row["mapping_strength"] not in ALLOWED:
                errors.append(f"line {n}: bad mapping_strength {row['mapping_strength']!r}")
            for c in ("control_summary", "iso27001_2022_ref", "nist_csf_2_ref", "evidence_bank"):
                if not row[c].strip():
                    errors.append(f"line {n}: empty {c}")
            for ref in split(row["iso27001_2022_ref"]):
                if ref not in ISO_ANNEX_A and not ISO_CLAUSE.match(ref):
                    errors.append(f"line {n}: unknown ISO 27001:2022 ref {ref!r}")
            for ref in split(row["nist_csf_2_ref"]):
                if ref not in NIST_CSF_2:
                    errors.append(f"line {n}: unknown NIST CSF 2.0 subcategory {ref!r}")
            for ref in split(row.get("mas_cyber_hygiene_ref") or ""):
                if ref not in CYBER_HYGIENE:
                    errors.append(f"line {n}: unknown Cyber Hygiene paragraph {ref!r}")
    print("\n".join(errors) if errors else f"OK: {len(seen)} controls")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "mappings/sg-control-crosswalk.csv"))
