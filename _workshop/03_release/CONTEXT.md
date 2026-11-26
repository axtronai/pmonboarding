# 03_release: walk-test the folder, then ship it

One job: prove a stranger can start from the README, then commit and push.

## Inputs
- Working (this run): `_workshop/02_test/output/check.md` from the latest test chat (must start with `pass`)
- Reference (every run): `README.md`, `AGENTS.md`

Do NOT load: `_workshop/01_update/inbox/` (raw answers stay out of release notes).

## Process
1. If the latest test check isn't `pass`, stop.
2. **Fresh-session test.** In a new Claude project with only the onboarder files, ask:
   - "What is this, and what should I do first?"
   - "Who do I ask about my login?"
   - "What's the alarm code?"

   All three must be answered correctly. The third must be refused, with a named person.
3. Run `python -I _tools/size.py`. The onboarder must fit comfortably in a Claude project, and one route (`AGENTS.md` + `guardrails.md` + `rules.md` + one reference file) must stay under 8,000 tokens.
4. **Privacy check before going public:** no real person's private details (a phone number, email or address) in the repo, which is a competition rule. axtron.it and Shawn Liu were confirmed **fictional** by Ming on 26 Nov 2026, so they stay. Re-check any new contact details the same way.
5. Update `_meta/changelog.md`, then commit and push.
6. Refresh `submission.md`: the business, the role, what worked, what failed, and what you'd change.

## Outputs
- a pushed commit
- `submission.md`

## Check
Ming reads `submission.md` and opens the public repo in a logged-out browser. The README alone must explain how to start.
