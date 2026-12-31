# ADR-0006: Separate Generation from Filesystem Operations

## Status

Accepted

## Context

A preview must show exactly what creation would produce. Writing during rendering risks leaving files behind when later templates fail.

## Decision

Build an ordered in-memory plan of final bytes and relative paths. Let the application request a separate conflict report from the writer. Return the inspected plan for dry-run and apply the same bytes only after a clean inspection for normal runs.

## Alternatives Considered

Streaming directly to disk reduces memory but complicates preflight checks. A separate preview renderer duplicates logic and may diverge from real output.

## Consequences

### Positive

- Rendering failures leave the destination untouched.
- Preview and creation share one tested code path.

### Negative

- Memory usage grows with total output size.
- Inspection can become stale before creation.

## Related Requirements

[FR-004](../mvp-scope.md#6-functional-requirements), [FR-009](../mvp-scope.md#6-functional-requirements), [FR-010](../mvp-scope.md#6-functional-requirements), [FR-011](../mvp-scope.md#6-functional-requirements), [NFR-002](../mvp-scope.md#7-non-functional-requirements), [NFR-009](../mvp-scope.md#7-non-functional-requirements)
