# Worked example: PDPA data breach notification

This walks through when a breach must be notified under Part 6A of the PDPA, using the thresholds in the Act and the Personal Data Protection (Notification of Data Breaches) Regulations 2021. It supports crosswalk rows SGX-017, SGX-046 and SGX-055.

Not legal advice. Statute text is paraphrased; check the current versions on Singapore Statutes Online and the PDPC website.

## The test in three questions

1. **Is it a data breach?** Unauthorised access, collection, use, disclosure, copying, modification or disposal of personal data, or loss of a device or storage medium where that is likely to happen (s26A).
2. **Is it notifiable?** Yes if it results in, or is likely to result in, **significant harm** to an individual, or is, or is likely to be, of **significant scale** (s26B(1)).
3. **Does an exception apply?** A breach that stays entirely within the organisation is deemed not notifiable (s26B(4)). It may still be a failure of the protection obligation (s24).

### Significant harm (s26B(2), regulation 3)

Deemed significant harm if the breach involves either:

- the individual's full name, alias or identification number **plus** any item in Part 1 of the Schedule, or
- an account identifier **plus** the password, security code, access code, security answer, biometric data or other data needed to access that account. A bank or finance company account number counts as an account identifier.

Part 1 of the Schedule covers, in summary:

- **Financial:** remuneration, income from sales, card numbers, bank or finance company account numbers, net worth, deposits and withdrawals, loans and facilities, liabilities, payments received, creditworthiness, capital markets investments, debts
- **Vulnerable people:** information identifying children or young persons, or vulnerable adults, in protection or court matters; victims of specified sexual offences; residents of places of safety
- **Insurance:** terms, premiums, benefits and claims of accident, health or life policies
- **Specified medical:** assessment or treatment for sexually transmitted diseases, HIV, schizophrenia or delusional disorder, substance abuse; fertility, contraception and abortion treatment; organ donation and transplant; suicide or attempted suicide
- **Other:** private keys for secure electronic records or signatures; domestic, child or sexual abuse; adoption

Part 2 excludes publicly available data (data does not become public just because it was breached) and data disclosed as required or permitted under written law.

### Significant scale (s26B(3), regulation 4)

500 or more affected individuals. If the number is not yet known, the PDPC guide says to notify once there is reason to believe at least 500 are affected.

## Clock

| Step | Who | Deadline | Source |
|---|---|---|---|
| Data intermediary tells the organisation | Intermediary | Without undue delay | s26C(3)(a) |
| Assess whether it is notifiable | Organisation | Reasonably and expeditiously; PDPC expects within 30 calendar days of credible grounds to believe a breach occurred, with the assessment documented | s26C(2); PDPC Guide on Managing and Notifying Data Breaches |
| Notify PDPC | Organisation | As soon as practicable, no later than 3 calendar days after deciding the breach is notifiable | s26D(1) |
| Notify affected individuals | Organisation | On or after notifying PDPC, for significant-harm breaches only | s26D(2) |

Individuals need not be notified if remedial action or a technological measure already in place makes significant harm unlikely (s26D(5)). They must not be notified if a prescribed law enforcement agency or the PDPC says not to (s26D(6)). The PDPC may waive the requirement on written application (s26D(7)). If individuals will not be notified, the PDPC notification has to give the grounds (regulation 5).

Sector rules still apply alongside the PDPA (s26D(9)). A bank also has MAS incident reporting obligations, which have their own timelines.

## Scenarios

**A. Bank: statement sent to the wrong customer.** One customer's statement, showing name, account number and balance, is emailed to another customer.
Name plus bank account number (Schedule item 4) means significant harm. One individual is affected, so scale is not met, but harm alone makes it notifiable. Notify PDPC within 3 days of the assessment. Notify the customer, unless the recipient's confirmed deletion is judged to make harm unlikely under s26D(5)(a); record that reasoning.

**B. Telco: marketing list exposed.** A misconfigured cloud bucket exposes names, mobile numbers and plan types for 12,000 subscribers. No Schedule data is involved.
Not significant harm by deeming, but 12,000 is over 500, so it is significant scale. Notify PDPC. Notifying individuals is not required by s26D(2) because the breach is notifiable on scale only, though the organisation may choose to tell them.

**C. Internal snooping.** A call-centre agent looks up records of customers they are not serving. Nothing leaves the organisation.
Deemed not notifiable (s26B(4)). Treat it as an access control and disciplinary matter (SGX-021, SGX-022) and record why no notification was made.

**D. Account takeover data.** A phishing kit captures usernames and passwords for 80 users of an online portal.
Account identifier plus password is deemed significant harm under regulation 3(1)(b). Notify PDPC and the affected users. Forcing password resets helps contain it, but counts under s26D(5)(a) only if it makes significant harm unlikely.

### Timeline for scenario A

| Day | Event |
|---|---|
| 1 Mar | Customer reports receiving someone else's statement: credible grounds |
| 2 Mar | Containment: recipient asked to delete; email recall attempted |
| 4 Mar | Assessment completed and documented: notifiable (significant harm) |
| 7 Mar | Last day to notify PDPC (3 calendar days after 4 Mar) |
| 7 Mar | Affected customer notified after PDPC |

## What an auditor will ask for

- Breach register entries with the date of first awareness and the assessment date
- Completed assessment forms showing the harm and scale tests
- PDPC notification records with the regulation 5 content
- Individual notifications with the regulation 6 content, or documented grounds for not notifying
- Data intermediary contract clauses requiring prompt breach notice (SGX-004)

## Sources

- Personal Data Protection Act 2012, Part 6A (ss 26A to 26E), Singapore Statutes Online
- Personal Data Protection (Notification of Data Breaches) Regulations 2021 (S 64/2021), regulations 3 to 6 and the Schedule
- PDPC, Guide on Managing and Notifying Data Breaches under the PDPA (15 March 2021)
