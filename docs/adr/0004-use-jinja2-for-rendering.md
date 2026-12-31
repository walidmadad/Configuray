# ADR-0004: Use Jinja2 for Template Rendering

## Status

Accepted

## Context

Developers need readable, consistent infrastructure files. Missing variables could silently produce invalid build instructions.

## Decision

Use Jinja2 with StrictUndefined and fixed bundled template keys. Render validated scalar values into trusted templates using explicit newline rules. Fail the whole plan on rendering errors. Keep file operations on output paths outside the renderer.

## Alternatives Considered

String interpolation works for small fragments but obscures multi-line file layouts. A general project scaffolder adds directory creation and lifecycle behavior that would overlap with the writer.

## Consequences

### Positive

- Templates can be reviewed alongside expected outputs.
- Missing values fail before any output is created.

### Negative

- Template syntax and whitespace need regression tests.
- Strict undefined handling cannot guarantee valid Docker or YAML syntax.

## Related Requirements

[FR-005](../mvp-scope.md#6-functional-requirements), [FR-006](../mvp-scope.md#6-functional-requirements), [FR-007](../mvp-scope.md#6-functional-requirements), [NFR-007](../mvp-scope.md#7-non-functional-requirements), [NFR-009](../mvp-scope.md#7-non-functional-requirements), [NFR-015](../mvp-scope.md#7-non-functional-requirements)
