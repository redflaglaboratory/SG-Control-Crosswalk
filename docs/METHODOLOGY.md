# Methodology
1. Read the source text (MAS TRM section, MAS notice paragraph or PDPA section) and write a one-line paraphrase. Do not copy.
2. Anchor on the control objective. If an existing row already meets the expectation, add the new reference to that row instead of creating a duplicate.
3. Find the closest ISO 27001:2022 Annex A control(s) and NIST CSF 2.0 subcategories by intent, not by keyword.
4. Rate mapping strength using the rules in SCHEMA.md. Default to Partial when unsure.
5. Write evidence examples as an auditor would request them: artefact, owner, date, sample.
6. Run `python scripts/validate_mapping.py`.
7. Spot-check each batch against the source documents and record corrections in the commit message and CHANGELOG.md.

Limits: mappings are judgement calls, ISO text is not reproduced, and regulatory documents change. Check currency before relying on any row. docs/SOURCES.md lists the editions used.
