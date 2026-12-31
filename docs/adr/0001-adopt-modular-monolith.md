# ADR-0001: Adopt a Modular Monolith Architecture

## Status

Accepted

## Context

A solo maintainer needs reusable generation logic and a single offline installation. Each additional deployment would add release and support work.

## Decision

Ship one distribution with explicit CLI, application, core and filesystem modules. Use direct calls and enforce acyclic imports in review. Start with a simple mapping for the one supported stack.

## Alternatives Considered

A single script makes validation and writing difficult to isolate. Independently deployed services introduce network failures and version coordination without a scaling requirement.

## Consequences

### Positive

- One installation supports offline use.
- Modules can be exercised independently.

### Negative

- All components share a release cycle.
- Maintainers must enforce boundaries during review.

## Related Requirements

[NFR-001](../mvp-scope.md#7-non-functional-requirements), [NFR-015](../mvp-scope.md#7-non-functional-requirements), [NFR-016](../mvp-scope.md#7-non-functional-requirements)
