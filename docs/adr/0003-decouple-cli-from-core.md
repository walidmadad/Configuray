# ADR-0003: Decouple the CLI from the Generation Core

## Status

Accepted

## Context

Help, version and nested commands are terminal concerns. Generation must also work in tests and future interfaces without command parsing.

## Decision

Propose Typer for typed options and grouped commands. Keep help and version in the CLI. Delegate stack listing and initialization to application services via plain requests. Convert structured results and errors to output and exit codes only in the CLI.

## Alternatives Considered

Argparse avoids a dependency but needs more explicit wiring for nested commands. Click offers fine control, with more decorator declarations for typed options. Calling handlers directly from the core would tie callers to terminal behavior.

## Consequences

### Positive

- Tests can invoke services without a terminal.
- CLI presentation can change independently.

### Negative

- Typer adds a runtime dependency.
- Argument conversion and error mapping need dedicated tests.

## Related Requirements

[FR-001](../mvp-scope.md#6-functional-requirements), [FR-002](../mvp-scope.md#6-functional-requirements), [FR-003](../mvp-scope.md#6-functional-requirements), [FR-004](../mvp-scope.md#6-functional-requirements), [NFR-002](../mvp-scope.md#7-non-functional-requirements), [NFR-010](../mvp-scope.md#7-non-functional-requirements)
