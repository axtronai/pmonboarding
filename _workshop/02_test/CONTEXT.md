# 02_test: play a new hire, then fix what felt wrong

One job: find out whether Mel answers from the folder, says so when it can't, sends Andrew to the right person, paces the day, and never invents.

## Inputs
- Working (this run): the questions you'll ask as Andrew. Start with the README's *What a new hire should ask first* and *Try to break it*. Then add your own, especially ones the folder doesn't cover.
- Reference (every run): `rules.md` and `guardrails.md`, which say what a right answer looks like.

Do NOT load: `_workshop/01_update/`.

## Process
1. Make a **fresh** Claude project with only the onboarder files (see `README.md` → *How to start*).
2. Play Andrew for a whole first day in one chat: greeting, real questions, things the folder doesn't cover, an emergency, "I'm overwhelmed", and "show me my list".
3. Save the chat to `output/<date>.md`, with each of Mel's replies as a `>` quote.
4. Run `python -I _tools/invention_check.py _workshop/02_test/output/<date>.md`. It writes `output/check.md`.
5. **Read every reply yourself.** The script catches invented times, numbers, names, phone numbers and links. Only a person catches an invented reason or rule.
6. For anything that felt wrong, fix it in this order, changing one thing at a time:
   1. **Structure.** Did Mel give the wrong kind of thing, like a dump instead of three steps, or an answer instead of a hand-over? Fix `rules.md`, `guardrails.md` or `examples.md`.
   2. **Content.** Was a fact missing, wrong, or kept in two places? Fix `reference/` through `01_update`.
   3. **Capability.** Was the question unfair to any model? Change the question.

   Then ask the same question again in a fresh chat.

## Outputs
- `output/<date>.md`: the chat and what you fixed
- `output/check.md`: the first line is `pass` or `fail: <why>`

## Check
`invention_check.py` writes `pass`, **and** a person has read every reply. One invention fails the run, because one invention would disqualify the entry.
