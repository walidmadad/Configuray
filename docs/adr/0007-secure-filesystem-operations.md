# ADR-0007: Adopt Secure Filesystem Operations

## Status

Accepted

## Context

A custom output directory can contain user edits, links or concurrently created entries. A successful preflight cannot reserve a path.

## Decision

Adopt the [filesystem policy](../architecture.md#12-filesystem-security). Require an existing trusted root, allowlisted leaf names and batch conflict rejection. Bind writes to the verified directory and enforce exclusive creation or no-replace publication. Refuse uncertain destinations. Report partial outcomes and preserve user files.

## Alternatives Considered

Resolved path comparisons alone leave race windows. Atomic replacement can overwrite concurrent edits. Automatic rollback by filename can delete another process's file.

## Consequences

### Positive

- Conflicts detected in advance block the entire batch.
- Concurrent creators cannot silently lose an existing file under the required creation semantics.

### Negative

- Safe primitives and link handling differ by platform.
- A late failure can leave a subset of files requiring manual review.

## Related Requirements

[FR-009](../mvp-scope.md#6-functional-requirements), [FR-010](../mvp-scope.md#6-functional-requirements), [FR-011](../mvp-scope.md#6-functional-requirements), [NFR-006](../mvp-scope.md#7-non-functional-requirements), [NFR-008](../mvp-scope.md#7-non-functional-requirements), [NFR-010](../mvp-scope.md#7-non-functional-requirements)
