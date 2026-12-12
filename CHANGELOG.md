# Changelog

## Unreleased
- Added licence files: CC BY 4.0 for content (LICENSE) and MIT for scripts (scripts/LICENSE). README licence section explains which applies where.

## v0.3 (December 2026)
- Added MAS Notice on Cyber Hygiene as a source. New column `mas_cyber_hygiene_ref` maps paragraphs 4.1 to 4.6 onto existing controls (SGX-014, 015, 022, 023, 026, 042, 051). Guide in docs/MAS-CYBER-HYGIENE.md, citing the FSM notices that replaced Notice 655 on 10 May 2024.
- Added four controls: SGX-059 policy and standard deviations, SGX-060 quality management (TRM 5.8), SGX-061 BYOD (TRM 11.3.7, Annex B), SGX-062 mobile app security (TRM Annex C).
- New column `mas_trm_paragraphs`, filled for nine rows checked against the TRM text.
- Added a PDPA breach notification worked example (docs/examples/pdpa-breach-notification.md) with the harm and scale tests, the clock and four scenarios.
- PDPA references corrected: SGX-017 now cites s26C and s26D; SGX-046 and SGX-055 cite Part 6A (s26A to s26D; s26E covers public-agency intermediaries); SGX-004 adds s26C(3).
- ISO references corrected: SGX-009 and SGX-010 cited `8.2` and `8.3`, which read as Annex A controls; they meant management-system clauses 8.2 and 8.3. SGX-008 and SGX-011 now prefix every clause with `clause`.
- Replaced five notes that read as personal working notes with notes about the control.
- Added scripts/gap_report.py and a sample input in examples/.
- validate_mapping.py now checks ID format and that ISO, NIST CSF 2.0 and Cyber Hygiene references exist.
- Added docs/SOURCES.md and refreshed the README, schema, methodology and roadmap.

## v0.2
- 58 controls covering most MAS TRM sections, with PDPA privacy rows.

## v0.1
- 30 controls.
