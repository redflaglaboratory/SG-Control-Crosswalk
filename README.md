# Singapore Control Crosswalk

A practical mapping of Singapore regulatory expectations (MAS TRM Guidelines, MAS Notice on Cyber Hygiene, PDPA, CSA Cybersecurity Code of Practice) to ISO/IEC 27001:2022 Annex A and NIST CSF 2.0, with examples of the evidence a bank or a telco would show an auditor for each control.

**Status:** v0.3, 62 controls. Built to grow. See [CHANGELOG.md](CHANGELOG.md) for what changed.

## Why this exists
Singapore teams often answer to several frameworks at once. A single control, such as quarterly user access review, satisfies a MAS TRM expectation, an ISO 27001 control and a NIST CSF outcome. This repo shows those links in one place and focuses on the question auditors actually ask: *what evidence proves it?*

## Important notes
- **Fictional and public material only.** No confidential employer, client or coursework material is included. Evidence examples are generic and illustrative.
- **Not legal or regulatory advice.** Mappings are the author's interpretation. Always check the current source documents.
- Control summaries are paraphrased. MAS TRM references are at section level (e.g. 9.1 User Access Management), based on the January 2021 Guidelines, with paragraph-level references for the rows checked so far. MAS Cyber Hygiene references use FSM-N06 paragraph numbers. PDPA references are at section level; CSA CCoP references are topic level.
- The CSA Code of Practice applies to Critical Information Infrastructure owners. It is included as a reference point, not as a claim that every org is in scope.

## Repo layout
```
mappings/sg-control-crosswalk.csv          The crosswalk (one row per control)
docs/SCHEMA.md                             Column definitions and mapping-strength rules
docs/METHODOLOGY.md                        How mappings are made and checked
docs/MAS-CYBER-HYGIENE.md                  Cyber Hygiene Notice requirements and where they map
docs/examples/pdpa-breach-notification.md  Worked example: when a PDPA breach must be notified
docs/SOURCES.md                            Source documents and editions used
docs/ROADMAP.md                            What is done and what comes next
scripts/validate_mapping.py                Checks the CSV (IDs, values, real ISO/NIST/MAS refs)
scripts/gap_report.py                      Gap report from a "controls we have" list
examples/controls-we-have.sample.txt       Sample input for the gap report
CHANGELOG.md                               Version history
```

## Use it
Open the CSV in Excel or Sheets and filter by `theme`, `mapping_strength` or `mas_cyber_hygiene_ref`.

Check the CSV after editing it (Python 3, no extra packages):
```
python scripts/validate_mapping.py
```

See which crosswalk controls your existing ISO 27001 or NIST CSF controls already cover, and what evidence to prepare for the rest:
```
python scripts/gap_report.py examples/controls-we-have.sample.txt --out gap-report.md
```
List one ISO Annex A ID, `clause N`, NIST CSF 2.0 subcategory or SGX ID per line in your own file.

## Sources
- MAS Technology Risk Management Guidelines (Jan 2021): https://www.mas.gov.sg/-/media/mas/regulations-and-financial-stability/regulatory-and-supervisory-framework/risk-management/trm-guidelines-18-january-2021.pdf
- MAS Notice on Cyber Hygiene, FSM-N06 for banks (effective 10 May 2024) and sister notices for other institutions
- ISO/IEC 27001:2022 (paid standard; only control IDs and titles are referenced)
- NIST CSF 2.0: https://www.nist.gov/cyberframework
- PDPA 2012 and the Notification of Data Breaches Regulations 2021 (Singapore Statutes Online), and PDPC guidance
- CSA Cybersecurity Code of Practice for CII

Editions are listed in [docs/SOURCES.md](docs/SOURCES.md).

## Related work
- https://github.com/badenh/sg-mas-trmg-oscal
- https://github.com/anthonygrees/mas-trm-baseline
- https://github.com/center-for-threat-informed-defense/mappings-explorer

## Licence
- **Content** (the mapping CSV, docs and examples): [CC BY 4.0](LICENSE). You can reuse and adapt it, including commercially, as long as you credit "SG Control Crosswalk by Nikhil Menath Gopalkrishnan" and link to this repository.
- **Scripts** (everything in `scripts/`): [MIT](scripts/LICENSE).

Source documents from MAS, PDPC and CSA are not included here and remain under their owners' terms. This repo only cites them.

## Author
Nikhil Menath Gopalkrishnan. M.P.S. Cybersecurity Risk Management, Georgetown University.
