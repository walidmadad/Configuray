# ADR-0008: Adopt an Automated Quality Assurance Strategy

## Status

Accepted

## Context

The release needs measurable coverage, portable installation and evidence that generated infrastructure works with a real application.

## Decision

Propose Pytest for fixtures and parameterized cases, coverage measurement with an 80% minimum, Ruff for lint and format checks and Mypy for static typing. Run the same local commands in GitHub Actions across Linux, macOS and Windows. Add a Linux Docker build and HTTP smoke test, dependency checks and isolated package installation. Use least-privilege jobs and pin external actions. This CI tests Configuray itself. Generating customer workflows belongs to v0.4.0.

## Alternatives Considered

Unittest avoids a test dependency but requires more fixture wiring. Separate lint and formatting tools increase configuration. Pyright is a viable type checker, but Mypy fits the proposed Python toolchain. Local-only checks cannot consistently cover all three operating systems.

## Consequences

### Positive

- Contributors can reproduce individual checks locally.
- Real Docker tests catch errors that text comparisons miss.

### Negative

- Platform matrices and Docker builds consume runner time.
- Coverage measures execution and cannot establish correctness on its own.

## Related Requirements

[FR-005](../mvp-scope.md#6-functional-requirements), [NFR-003](../mvp-scope.md#7-non-functional-requirements), [NFR-004](../mvp-scope.md#7-non-functional-requirements), [NFR-005](../mvp-scope.md#7-non-functional-requirements), [NFR-006](../mvp-scope.md#7-non-functional-requirements), [NFR-013](../mvp-scope.md#7-non-functional-requirements)
