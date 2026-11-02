# 0004: Algorithm specifications live in the headers

**Decision:** each solving method's algorithm specification is the comment of its header, in the parts of the shape.

**Status:** accepted, 2026-11-02. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e9ef526/shapes/decision-record.md). **Proposed in:** no proposal.

## Context

The project writes the header before the code: the contract and the pseudocode first, then the `.cpp`. Since 2026-10-29,
reader-ergonomics-software-design gives an
[algorithm-specification shape](https://github.com/Tewf/reader-ergonomics-software-design/blob/e9ef526/shapes/algorithm-specification.md):
problem, interface, contract, technique, steps, invariants, cost, examples, properties, plan.

## Decision

The parts of the shape are written as labelled paragraphs of the header's comment, above the declaration. The trivial method
keeps its short comment: the shape is not meant for a one-line function.

## Options

| Option | Consequences | Outcome |
|---|---|---|
| the shape in the header comment | one place for the design; the header still reads alone; the shape's check cannot read a `.h` | chosen |
| one Markdown specification per method, in `design/` | the check runs on it; the steps then exist twice, header and document | rejected: one place per fact |
| headers as before, no shape | no invariants, examples or properties written down | rejected: the examples are what the tests are written from |

## Consequences

- Good: the examples of a header are its tests, written before the code.
- Bad: the `algorithm-specs` check does not run on the headers; each is held to the shape by hand.
- To keep it true: a new method's header has the ten parts before its `.cpp` is written.

## See also

[decisions/](README.md); [solution/include/SolvingMethods/](../solution/include/SolvingMethods/README.md).

Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.
