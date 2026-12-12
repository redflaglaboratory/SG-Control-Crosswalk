# MAS Notice on Cyber Hygiene

The Cyber Hygiene Notice is legally binding, unlike the TRM Guidelines. The crosswalk does not give it separate rows. Each requirement is mapped onto the existing control it is met by, in the `mas_cyber_hygiene_ref` column, so one control still answers several frameworks.

## Which notice applies

Since 10 May 2024 the requirements sit in notices issued under section 29(1) of the Financial Services and Markets Act 2022. The earlier notices (MAS Notice 655 and 655A for banks, and Notice 1118, among others) were cancelled with effect from that date. Cite the FSM notice for your type of institution.

| Institution type | Notice |
|---|---|
| Insurers and insurance agents | FSM-N04 |
| Banks | FSM-N06 |
| Credit card or charge card issuers | FSM-N08 |
| Finance companies | FSM-N10 |
| Merchant banks | FSM-N12 |
| Designated payment systems and digital payment token service providers | FSM-N14 |
| Designated financial holding companies | FSM-N16 |
| Licensed credit bureaus | FSM-N18 |
| Registered insurance brokers | FSM-N20 |
| Capital markets intermediaries | FSM-N22 |
| Licensed financial advisers | FSM-N24 |
| Licensed trust companies | FSM-N26 |

Source for the list: MAS FAQ on the Notice on Cyber Hygiene, Q1. Paragraph numbers below follow FSM-N06 (banks), checked against FSM-N16. Check the notice for your institution before citing a paragraph.

## Requirements and where they map

Requirement text is paraphrased. Read the notice for the exact wording.

| Para | Requirement (paraphrased) | Crosswalk rows | Evidence an examiner would expect |
|---|---|---|---|
| 4.1 | Secure every administrative account on operating systems, databases, applications, security appliances and network devices against unauthorised access or use | SGX-022 | Privileged account inventory with approvals; periodic review; PAM vault and session logs |
| 4.2(a) | Apply security patches to every system within a timeframe that matches the risk | SGX-015 | Patch SLAs by severity and system criticality; compliance report |
| 4.2(b) | Where no patch exists, put controls in place to reduce the risk | SGX-015 | Exception log with mitigating controls (for example IPS signatures for a zero-day) |
| 4.3(a) | Keep a written set of security standards for every system | SGX-014 | Approved baseline standards (CIS or NIST-based, per FAQ Q4) |
| 4.3(b) | Make every system conform to those standards | SGX-014, SGX-042 | Configuration compliance scan results; drift reports |
| 4.3(c) | Where a system cannot conform, put controls in place to reduce the risk | SGX-059 | Dispensation approved by senior management, with compensating controls and expiry (FAQ Q4) |
| 4.4 | Implement controls at the network perimeter to restrict unauthorised traffic | SGX-026 | Firewall and perimeter architecture; rule reviews |
| 4.5 | Implement malware protection on every system where available and practicable | SGX-042 | EDR or anti-malware coverage report; email and web gateway protection |
| 4.6(a) | MFA for all administrative accounts on critical systems | SGX-022 | MFA enforcement on admin accounts, including internal-only access (FAQ Q7) |
| 4.6(b) | MFA for all accounts on any system used to access customer information through the internet | SGX-023, SGX-051 | Remote access MFA configuration; customer login MFA |

## Points from the MAS FAQ worth knowing

- Patch timeframes are risk-based. MAS does not set fixed days (Q3).
- MAS does not prescribe perimeter device types or a single malware tool (Q5, Q6).
- MFA on admin accounts of critical systems applies even when access is internal only (Q7).
- No annual attestation is filed with MAS. Report compliance to senior management; MAS checks through supervision (Q8).
- The notice does not apply to the extent an institution cannot control a system directly, through its provider, or by reasonably moving to a provider it can control (paragraph 3.1).

## Not covered here

The MAS Notice on Technology Risk Management (incident reporting, system availability and recovery time requirements) is a separate notice and is not yet mapped. See ROADMAP.md.
