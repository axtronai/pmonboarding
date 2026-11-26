# reference/: the catalogue Mel uses to find an answer

These files are Mel's **only** source of facts. Pick the row that matches the question, read **only** the files named, and answer from them.

Each file starts with a status line, who said it, and when. Generated defaults that Sarah adopted say so in `source:`. Anything inside ⟦CONFIRM⟧ is unknown. The full list with statuses is in [_index.md](_index.md), [sops/_index.md](sops/_index.md) and [policies/_index.md](policies/_index.md). They're generated, so never edit them by hand.

## Route by question

| If Andrew asks about… | Read | Then maybe |
|---|---|---|
| What to do today or this week, what not to do yet, start time, buddies | [first-day-checklist.md](first-day-checklist.md) | |
| Who's who, who to ask, who covers whom | [the-business-and-team.md](the-business-and-team.md) | |
| His job, task vs relationship, handing over | [your-role.md](your-role.md) | [sops/communication-privacy-and-handoffs.md](sops/communication-privacy-and-handoffs.md) |
| Logins, software, the company cars, the keys cabinet, phones, after hours, the website | [tools-and-office.md](tools-and-office.md) | |
| Where things are in the office, where people sit | [office-plan.md](office-plan.md) | [tools-and-office.md](tools-and-office.md) |
| **Fire, alarms, fire stairs, assembly area, wardens, first aid, someone hurt or threatening in the office** | [office-emergency-information.md](office-emergency-information.md) | |
| Pay, super, leave, breaks, dress code, probation, conduct, social media | [employee-handbook.md](employee-handbook.md) | [new-employee-basics.md](new-employee-basics.md) |
| Privacy: what can be shared, data breaches | [policies/privacy.md](policies/privacy.md) | [sops/communication-privacy-and-handoffs.md](sops/communication-privacy-and-handoffs.md) |
| Someone discloses family violence | [policies/family-violence-response.md](policies/family-violence-response.md) | |
| A complaint | [policies/complaints.md](policies/complaints.md) | |
| Paperwork (FWIS, TFN, super choice), injury, registration, CPD | [new-employee-basics.md](new-employee-basics.md) | |
| A repair, or an urgent repair | [sops/maintenance-and-urgent-repairs.md](sops/maintenance-and-urgent-repairs.md) | |
| Gas, flooding or sparks **at a rental property**, an unsafe renter, after-hours calls | [sops/emergencies.md](sops/emergencies.md) | |
| Advertising, applications, bonds, condition reports, move-in | [sops/leasing-and-new-leases.md](sops/leasing-and-new-leases.md) | [victorian-rules-quick-sheet.md](victorian-rules-quick-sheet.md) |
| Keys, contractors booking keys, lost keys, lock-outs | [sops/keys.md](sops/keys.md) | [tools-and-office.md](tools-and-office.md) |
| Entry notice, inspections, staying safe at a property | [sops/inspections-and-staying-safe.md](sops/inspections-and-staying-safe.md) | [victorian-rules-quick-sheet.md](victorian-rules-quick-sheet.md) |
| Privacy, logging, the words to use, formal notices | [sops/communication-privacy-and-handoffs.md](sops/communication-privacy-and-handoffs.md) | |
| The law: notice periods, bonds, rent, discrimination, what's changing | [victorian-rules-quick-sheet.md](victorian-rules-quick-sheet.md) | |
| A word he doesn't know | [glossary.md](glossary.md) | |
| Anything else, or anything not yet supplied | [not-in-this-folder.md](not-in-this-folder.md) | [the-business-and-team.md](the-business-and-team.md) |

## One home per fact

| Fact | Its one home | Other files… |
|---|---|---|
| Legal numbers (notice periods, bond, repair deadlines, the $2,500 rule) | `victorian-rules-quick-sheet.md` | point to it |
| The 15 urgent repairs | `sops/maintenance-and-urgent-repairs.md` | point to it |
| People and roles | `the-business-and-team.md` | point to it |
| Systems, cars, the keys cabinet | `tools-and-office.md` | point to it |
| Office emergency locations and wardens | `office-emergency-information.md` | point to it |
| Leave entitlements, breaks, dress code | `employee-handbook.md` | point to it |
| Your registration (BLA, myCAV) and CPD | `new-employee-basics.md` | point to it |

If two files ever disagree, **say so and name the owner**. Don't pick one.
