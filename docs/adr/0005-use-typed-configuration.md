# ADR-0005: Use Typed Configuration Models

## Status

Accepted

## Context

CLI parsing alone cannot enforce the same stack and port rules for every caller. The release must emit declarative YAML.

## Decision

Use Pydantic for strict models with explicit defaults, bounded ports, supported stack values and forbidden extra fields. Convert CLI types at the boundary. Render the small fixed YAML schema from validated values. Evaluate PyYAML as a test-only parser for output checks. Defer runtime loading because FR-007 requires only generation.

## Alternatives Considered

Dataclasses with manual validators reduce dependencies but require custom error handling. PyYAML can parse or serialize YAML, but parsing alone cannot enforce supported profiles. Revisit safe loading and model validation together if a file input command is approved.

## Consequences

### Positive

- All callers share one validation policy.
- Invalid values fail before template selection.

### Negative

- Pydantic adds a runtime dependency.
- The YAML template and model can drift without round-trip tests.

## Related Requirements

[FR-007](../mvp-scope.md#6-functional-requirements), [FR-008](../mvp-scope.md#6-functional-requirements), [NFR-004](../mvp-scope.md#7-non-functional-requirements), [NFR-010](../mvp-scope.md#7-non-functional-requirements), [NFR-016](../mvp-scope.md#7-non-functional-requirements)
