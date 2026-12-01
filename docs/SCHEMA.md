# Schema
| Column | Meaning |
|---|---|
| id | Stable ID, `SGX-###`. Never reuse. |
| theme | Grouping (Governance, Access control, ...) |
| mas_trm_ref | MAS TRM section number(s), Jan 2021 edition |
| control_summary | One-sentence paraphrase of the expectation |
| pdpa_ref | Relevant PDPA obligation (e.g. s24 Protection, s25 Retention, s26 Transfer, breach notification) or blank |
| csa_ccop_topic | CSA CCoP topic area (topic level in v0.1) |
| iso27001_2022_ref | Annex A control IDs, or `clause N` for management-system clauses |
| nist_csf_2_ref | NIST CSF 2.0 subcategory IDs |
| mapping_strength | Full: meeting the source control would normally meet the target. Partial: overlaps, gaps remain. Related: same area, different intent. |
| evidence_bank / evidence_telco | Example artefacts an auditor would request |
| typical_owner | Role that usually owns the control |
| review_frequency | Typical review or testing cadence |
| notes | Caveats, links to other controls |
