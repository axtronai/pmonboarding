# 01_update: turn Sarah's answers into reference edits

One job: move facts from Sarah into `reference/`, each into its one home, and retire the ⟦CONFIRM⟧ markers they answer.

## Inputs
- Working (this run): `_workshop/01_update/inbox/` (the newest file: Sarah's answers or documents, saved as received, with the date and who said it)
- Reference (every run): `reference/CONTEXT.md` (the table that says which file is the one home for each fact)
- Reference (every run): `_meta/open-confirms.md` (what is still unknown; generated)
- Reference (every run): `_workshop/01_update/questions-for-sarah.md` (what we asked her)

Do NOT load: `_workshop/02_test/` (test chats aren't facts), older inbox files you've already applied, `_workshop/_shared/`.

## Process
1. If the inbox has no new file, stop.
2. For each new fact, find its one home in `reference/CONTEXT.md`, edit that file, and remove the ⟦CONFIRM⟧ it answers. Update the file's `source:` and `last_checked:` lines (who said it, and when).
3. A fact that changes a **proposed** file (day plan, office plan, lunch roster): if Sarah approved the whole file, set `status: confirmed`.
4. Never write down a password, code or PIN, even if one arrives in the inbox. Note "received, kept out" in the change list.
5. Run `python -I _tools/confirms.py`, `python -I _tools/index.py reference` and `python -I _tools/links.py`.
6. Update `questions-for-sarah.md`: drop the answered questions, and add new ones the answers raised.

## Outputs
- edited files in `reference/`
- `output/changes-<YYYY-MM-DD>.md` listing each fact, the file it went to, and the ⟦CONFIRM⟧ it closed

## Check
**Ming reads `changes-<date>.md` against the inbox file**, line by line. Every change must trace to Sarah's words. Then `links.py` must report no broken links.
