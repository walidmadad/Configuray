# Architecture Decision Records

An architecture decision record (ADR) explains why Configuray chose a significant boundary, dependency or policy. Read the [architecture](../architecture.md) for how the decisions fit together.

## Decision index

| Record | Title | Status |
| --- | --- | --- |
| [ADR-0001](0001-adopt-modular-monolith.md) | Adopt a Modular Monolith Architecture | Accepted |
| [ADR-0002](0002-adopt-python-and-packaging.md) | Adopt Python and Standard Python Packaging | Accepted |
| [ADR-0003](0003-decouple-cli-from-core.md) | Decouple the CLI from the Generation Core | Accepted |
| [ADR-0004](0004-use-jinja2-for-rendering.md) | Use Jinja2 for Template Rendering | Accepted |
| [ADR-0005](0005-use-typed-configuration.md) | Use Typed Configuration Models | Accepted |
| [ADR-0006](0006-separate-generation-from-writing.md) | Separate Generation from Filesystem Operations | Accepted |
| [ADR-0007](0007-secure-filesystem-operations.md) | Adopt Secure Filesystem Operations | Accepted |
| [ADR-0008](0008-automated-quality-assurance.md) | Adopt an Automated Quality Assurance Strategy | Accepted |

## Lifecycle

- **Proposed** — Open for discussion and revision. A proposal does not imply implementation.
- **Accepted** — The maintainer has approved the decision. Record the date and review reference.
- **Rejected** — Retain the proposal with the reason for declining it.
- **Superseded** — A newer accepted record replaces this decision.

## Proposing a decision

1. Check the index for overlap. Link the issue and relevant [MVP requirements](../mvp-scope.md).
2. Use the next unused four-digit number and a lowercase hyphenated title in `NNNN-short-title.md`. Never reuse or renumber records.
3. Copy the template, describe one decision and compare viable alternatives against the same constraints.
4. Update the index and affected architecture sections in the same review. Keep status synchronized with the record.

## Superseding an accepted decision

Preserve the accepted rationale. Propose a new ADR that links back to the original and explains the changed assumptions and migration impact. Only after acceptance, mark the old record Superseded, add a forward link to its replacement and update both index entries. A rejected replacement leaves the original in effect.

## ADR template

```markdown
# ADR-XXXX: Title

## Status

Proposed

## Context

Describe the problem and constraints.

## Decision

State the choice and why it fits.

## Alternatives Considered

Compare alternatives and explain why each was declined.

## Consequences

### Positive

- Expected benefit.

### Negative

- Cost or limitation.

## Related Requirements

Link the relevant requirements and issue.
```
