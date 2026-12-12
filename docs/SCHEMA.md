# Schema

One row per control objective. A row links the Singapore expectation to the ISO and NIST controls that meet it, and to the evidence that proves it.

| Column | Meaning |
|---|---|
| id | Stable ID, `SGX-###`. Never reuse or renumber. |
| theme | Grouping (Governance, Access control, ...) |
| mas_trm_ref | MAS TRM Guidelines (January 2021) section number(s), or `Annex B` / `Annex C`. `n/a (PDPA)` for PDPA-only rows. |
| mas_trm_paragraphs | Paragraph-level TRM references (e.g. `9.1.6`). Filled where checked against the source; blank means not yet done. |
| mas_cyber_hygiene_ref | Paragraph of the MAS Notice on Cyber Hygiene (FSM-N06 numbering, e.g. `4.6(a)`) met by this control. See docs/MAS-CYBER-HYGIENE.md. |
| control_summary | One-sentence paraphrase of the expectation |
| pdpa_ref | Relevant PDPA provision (e.g. s24 protection, s25 retention, s26 transfer, Part 6A breach notification) or blank |
| csa_ccop_topic | CSA CCoP topic area (topic level for now) |
| iso27001_2022_ref | Annex A control IDs (`5.1` to `8.34`), or `clause N` for management-system clauses. Write `clause` before every clause number so it is not read as an Annex A ID. |
| nist_csf_2_ref | NIST CSF 2.0 subcategory IDs |
| mapping_strength | Full: meeting the source control would normally meet the target. Partial: overlaps, gaps remain. Related: same area, different intent. |
| evidence_bank / evidence_telco | Example artefacts an auditor would request |
| typical_owner | Role that usually owns the control |
| review_frequency | Typical review or testing cadence |
| notes | Caveats and links to other rows. Keep notes about the control, not about the reader. |

`scripts/validate_mapping.py` checks IDs, mapping strength, and that every ISO, NIST and Cyber Hygiene reference is a real identifier.
