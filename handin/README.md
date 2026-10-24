# handin/

What the teacher receives at each deadline, and the script that packs it.

| File | Role |
|---|---|
| [`midterm.md`](midterm.md) | the mid-term checkpoint, 18 October: what goes in, what stays out, why |
| [`final.md`](final.md) | the final submission, 15 November: the same, planned |
| `pack.sh` | `bash handin/pack.sh <midterm\|final> [ref]`: packs `TSPsolver-<deadline>.zip` at the project root, after building and testing the archive's own content |

The archive packs committed files only, from `main` by preference: in the
coursework clone, `bash handin/pack.sh midterm tsp/main`. The report's section
on the code structure describes the archive to the jury; these pages are the
working notes behind it.

Generated with Claude Code (Anthropic) on 2026-10-18. DALIA D3, see the report.
