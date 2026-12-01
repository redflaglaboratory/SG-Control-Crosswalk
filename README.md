# Singapore Control Crosswalk

A practical mapping of Singapore regulatory expectations (MAS TRM Guidelines, PDPA, CSA Cybersecurity Code of Practice) to ISO/IEC 27001:2022 Annex A and NIST CSF 2.0, with examples of the evidence a bank or a telco would show an auditor for each control.

**Status:** v0.1, 30 controls. Built to grow.

## Why this exists
Singapore teams often answer to several frameworks at once. A single control, such as quarterly user access review, satisfies a MAS TRM expectation, an ISO 27001 control and a NIST CSF outcome. This repo shows those links in one place and focuses on the question auditors actually ask: *what evidence proves it?*

## Important notes
- **Fictional and public material only.** No confidential employer, client or coursework material is included. Evidence examples are generic and illustrative.
- **Not legal or regulatory advice.** Mappings are the author's interpretation. Always check the current source documents.
- Control summaries are paraphrased. MAS TRM references are at section level (e.g. 9.1 User Access Management), based on the January 2021 Guidelines. PDPA and CSA CCoP references are topic level in v0.1.
- The CSA Code of Practice applies to Critical Information Infrastructure owners. It is included as a reference point, not as a claim that every org is in scope.

## Repo layout
```
mappings/sg-control-crosswalk.csv   The crosswalk (one row per control)
docs/SCHEMA.md                      Column definitions and mapping-strength rules
docs/METHODOLOGY.md                 How mappings are made and checked
docs/ROADMAP.md                     What to add next
scripts/validate_mapping.py         Checks the CSV (columns, unique IDs, values)
```

## Use it
```
python scripts/validate_mapping.py
```
Open the CSV in Excel or Sheets and filter by `theme` or `mapping_strength`.

## Sources
- MAS Technology Risk Management Guidelines (Jan 2021): https://www.mas.gov.sg/-/media/mas/regulations-and-financial-stability/regulatory-and-supervisory-framework/risk-management/trm-guidelines-18-january-2021.pdf
- ISO/IEC 27001:2022 (paid standard; only control IDs and titles are referenced)
- NIST CSF 2.0: https://www.nist.gov/cyberframework
- PDPA (Singapore Statutes Online) and PDPC guidance
- CSA Cybersecurity Code of Practice for CII

## Related work
- https://github.com/badenh/sg-mas-trmg-oscal
- https://github.com/anthonygrees/mas-trm-baseline
- https://github.com/center-for-threat-informed-defense/mappings-explorer

## Licence
Content: CC BY 4.0. Scripts: MIT. (Add LICENSE files before publishing.)

## Author
Nikhil Menath Gopalkrishnan. M.P.S. Cybersecurity Risk Management, Georgetown University.
# SG-Control-Crosswalk
