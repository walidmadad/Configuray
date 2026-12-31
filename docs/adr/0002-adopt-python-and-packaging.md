# ADR-0002: Adopt Python and Standard Python Packaging

## Status

Accepted

## Context

Users need a portable command and bundled templates that work outside the source checkout. Contributors need repeatable environments.

## Decision

Propose Python 3.12+ as the baseline for modern typing and a bounded test matrix. Declare metadata, dependencies and the `configuray` console entry point in `pyproject.toml`. Use Hatchling as the build backend for wheels and source distributions. Include templates as package data. Use uv for development environments and locking while retaining standard installer compatibility. Test installation at the minimum Python version.

## Alternatives Considered

Supporting older Python versions broadens reach but increases compatibility testing. Setuptools is viable, though this pure Python package needs no custom build steps. Standard venv and pip suffice for users but leave development lock management separate.

## Consequences

### Positive

- Users can install the wheel without uv.
- A clean installation test can detect missing templates.

### Negative

- The version floor excludes older system interpreters.
- Development locks and build metadata need maintenance.

## Related Requirements

[NFR-004](../mvp-scope.md#7-non-functional-requirements), [NFR-006](../mvp-scope.md#7-non-functional-requirements), [NFR-012](../mvp-scope.md#7-non-functional-requirements), [NFR-015](../mvp-scope.md#7-non-functional-requirements)
