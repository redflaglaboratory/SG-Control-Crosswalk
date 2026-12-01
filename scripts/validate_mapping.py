"""Check the crosswalk CSV: required columns, unique IDs, allowed mapping_strength values."""
import csv, sys
REQUIRED = ["id","theme","mas_trm_ref","control_summary","pdpa_ref","csa_ccop_topic",
            "iso27001_2022_ref","nist_csf_2_ref","mapping_strength","evidence_bank",
            "evidence_telco","typical_owner","review_frequency","notes"]
ALLOWED = {"Full","Partial","Related"}
path = sys.argv[1] if len(sys.argv) > 1 else "mappings/sg-control-crosswalk.csv"
errors, seen = [], set()
with open(path, newline="", encoding="utf-8") as f:
    r = csv.DictReader(f)
    missing = [c for c in REQUIRED if c not in (r.fieldnames or [])]
    if missing:
        sys.exit(f"Missing columns: {missing}")
    for n, row in enumerate(r, start=2):
        if row["id"] in seen: errors.append(f"line {n}: duplicate id {row['id']}")
        seen.add(row["id"])
        if row["mapping_strength"] not in ALLOWED: errors.append(f"line {n}: bad mapping_strength")
        for c in ("control_summary","iso27001_2022_ref","nist_csf_2_ref","evidence_bank"):
            if not row[c].strip(): errors.append(f"line {n}: empty {c}")
print("\n".join(errors) if errors else f"OK: {len(seen)} controls")
sys.exit(1 if errors else 0)
