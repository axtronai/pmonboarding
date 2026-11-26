# _workshop/: keeping Mel accurate

A small pipeline. Each round starts when Sarah sends new answers or documents, and ends when a tested version ships. Each stage leaves files you can open, and **nothing moves on until the stage's check passes**.

| Stage | One job | Leaves | Check |
|---|---|---|---|
| [01_update](01_update/CONTEXT.md) | Turn Sarah's answers into edits to `reference/` | an edited `reference/` and `output/changes-<date>.md` | Ming reads the change list against Sarah's words, then `links.py` and `confirms.py` pass |
| [02_test](02_test/CONTEXT.md) | Play a new hire in a fresh Claude project, then fix what felt wrong | `output/<date>.md` and `output/check.md` | `invention_check.py` passes, and the graded score is written down |
| [03_release](03_release/CONTEXT.md) | Walk-test the folder cold, then commit and push | a tagged commit, `submission.md` | The fresh-session test answers correctly from `AGENTS.md` plus two reads |

**Shared factory:** [`_shared/first-day-research.md`](_shared/first-day-research.md). This is why the day is shaped the way it is. Read it when changing `reference/first-day-checklist.md`, not on every round.

**Status lives on disk:** whatever exists in each stage's `output/`, plus the first line of any `check.md`.
