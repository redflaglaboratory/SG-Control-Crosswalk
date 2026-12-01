# Methodology
1. Read the MAS TRM section and write a one-line paraphrase (no copying).
2. Find the closest ISO 27001:2022 Annex A control(s) and NIST CSF 2.0 subcategories by intent, not by keyword.
3. Rate mapping strength using the rules in SCHEMA.md. Default to Partial when unsure.
4. Write evidence examples as an auditor would request them: artefact, owner, date, sample.
5. Run `scripts/validate_mapping.py`.
6. Spot-check each batch against the source documents and record corrections in the commit message.

Limits: mappings are judgement calls, ISO text is not reproduced, and regulatory documents change. Check currency before relying on any row.
