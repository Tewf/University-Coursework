# 0002: The visualization page is a handed-in extra

**Decision:** the visualization page is handed in, in `features/`, declared DALIA D4 as an extra outside the subject.

**Status:** accepted, 2026-11-02: the teacher agreed. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e9ef526/shapes/decision-record.md). **Proposed in:** [issue #2](https://github.com/Tewf/TSP/issues/2).

## Context

The page draws an instance and its tours in a browser. The AI generated it under our direction, which is DALIA D4, and the
handout refuses D4 and above. No section of the subject asks for the page, nothing compiles it, and it changes none of the
solver's files.

## Decision

The handout's limit is read as covering what the course teaches and grades: the solver, its methods and the report. The page
sits in `features/`, beside `solution/`, and every file says `DALIA D4, an extra beyond the subject`. The report
declares it as a component of its own. The teacher was asked and agreed.

## Options

| Option | Consequences | Outcome |
|---|---|---|
| hand it in as a D4 extra | the demonstration shows tours; the declaration must be exact | chosen, agreed by the teacher |
| keep it off the hand-in, on the branch `tewfik` | nothing to declare; no figure of a tour from the page | rejected once the teacher agreed |
| rewrite it ourselves to reach D3 | weeks of work on what the course does not grade | rejected: cost |

## Consequences

- Good: the defence can show every method's tour on one instance.
- Bad: the archive carries code the course does not teach, which must be told apart from the graded part.
- To keep it true: its checks pass, `node features/visualization/check-against-solver.js` among them.

## See also

[decisions/](README.md); [features/](../features/README.md); the branch `visualization`, its history.

Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.
