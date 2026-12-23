# Configuray architecture

## 1. Overview

CFG-002 proposes the design for v0.1.0. The repository currently contains project documentation, licensing and review configuration. The package, commands, templates, tests and CI described here are planned. All decisions await maintainer review.

The [product vision](product-vision.md) defines the long-term direction. The [MVP scope](mvp-scope.md) sections 5–7 and 10 govern this release. The [README roadmap](../README.md#roadmap) labels v0.2.0 “Docker Generator”, which could suggest a later start. Follow the detailed scope and treat v0.1.0 as the first Spring Boot generator and v0.2.0 as its expansion to FastAPI. The full MVP targets v0.4.0.

## 2. Architectural Goals

- Give developers editable files, an accurate preview and control over conflicts.
- Produce identical bytes for identical effective inputs and bundled resources.
- Run locally and offline after installation, without telemetry, source uploads or embedded secrets.
- Keep the core testable without a terminal, Docker daemon or writable project.
- Let a single maintainer add supported stacks incrementally.

## 3. Architectural Style

Ship a modular monolith as one Python distribution. One process calls small modules directly. Keep boundaries visible through data types, imports and tests. Introduce a separate service only if a real deployment requirement emerges.

## 4. System Context

```mermaid
flowchart LR
    Dev[Developer] -->|Command and options| Tool[Configuray CLI and Core]
    Tool -->|Preview or result| Dev
    Tool -->|New files only| Root[Selected output directory]
    Dev -->|Reviews files and launches build| Docker[Docker]
    Root -->|Generated build files| Docker
    Project[Existing Maven application] -->|Build context| Docker
```

The developer supplies the stack explicitly and arranges the Docker build context. Selecting another output directory does not copy application sources. Configuray neither executes project scripts nor builds or deploys the application during generation.

## 5. Component Architecture

Arrows show runtime data flow. Both preview and creation use the same plan.

```mermaid
flowchart TD
    CLI[Typer CLI] -->|Request| App[Application service]
    App -->|Options| Model[Configuration models]
    Model -->|Validated configuration| App
    App -->|Plan request| Engine[Generation engine]
    Engine -->|Template key and values| Render[Jinja2 renderer]
    Render -->|Text| Engine
    Engine -->|Generation plan| App
    App -->|Inspect or apply plan| Writer[Safe file writer]
    Writer -->|Conflicts or outcomes| App
    App -->|Result| CLI
```

## 6. Component Responsibilities

| Component | Owns | Boundary |
| --- | --- | --- |
| CLI | Parse commands, show help and version, map arguments to requests, format results and exit codes | Delegate stack listing and initialization |
| Application service | Validate request shape, invoke models, coordinate planning, inspection, dry-run and writing | Return structured outcomes without terminal markup |
| Configuration models | Check supported stack, options, constraints and defaults with Pydantic | Reject invalid values before rendering |
| Generation engine | Map a supported stack to ordered outputs, render text and assemble a plan | No destination access |
| Template renderer | Load bundled resources, enforce strict variables and return text | No request validation or output writes |
| Generation plan | Describe intended files and optional inspection findings | No I/O or authorization to write |
| Safe file writer | Check containment, inspect conflicts and create files safely | No stack selection or content changes |

## 7. Dependency Rules

Arrows denote permitted imports, independent of call order.

```mermaid
flowchart LR
    CLI[CLI] --> App[Application]
    App --> Config[Configuration]
    App --> Engine[Engine]
    App --> Writer[Filesystem adapter]
    App --> Plan[Plan types]
    Writer --> Plan
    Engine --> Plan
    Engine --> Config
    Engine --> Renderer[Renderer]
```

Keep these imports acyclic. Core modules (configuration, engine, renderer and plan types) must never import Typer, CLI commands, terminal formatting, GitHub integrations, web frameworks or the writer. Pass plain validated values to the renderer. The writer consumes shared plan types without calling the engine. Supply a writer to the service when tests need to simulate failures. Direct functions suffice elsewhere.

## 8. Infrastructure Generation Workflow

```mermaid
sequenceDiagram
    actor User
    participant CLI
    participant App
    participant Config
    participant Engine
    participant Renderer
    participant Writer
    User->>CLI: configuray init --stack spring-boot
    CLI->>App: Initialize with options
    App->>Config: Validate and normalize
    Config-->>App: Effective configuration
    App->>Engine: Plan outputs
    loop Each bundled output
        Engine->>Renderer: Render with validated values
        Renderer-->>Engine: Text
    end
    Engine-->>App: Complete plan
    App->>Writer: Inspect root and all targets
    Writer-->>App: Findings
    alt Unsafe path or conflict
        App-->>CLI: Report blockers and preview if requested
    else Dry run
        App-->>CLI: Preview paths and contents
    else Create files
        App->>Writer: Apply inspected plan
        Writer-->>App: Per-file outcomes
        App-->>CLI: Result
    end
    CLI-->>User: Summary or actionable errors
```

Validation or rendering failure stops the sequence before inspection. Report the offending field or template and a corrective action. Return a nonzero exit code for blocked or failed operations, including blocked previews. A dry-run may inspect metadata but must create nothing, including temporary files and directories.

## 9. Configuration Management

Use one supported profile for `spring-boot` (Java 21, Maven, single-module executable JAR). Share its definition with `configuray list stacks`. Validate the declared profile without inferring it from project files. Require a supported `--stack`, reject unknown fields and accept only integer ports from 1 through 65535. An explicit `--port` overrides 8080. Docker port metadata alone cannot change the application's listening port.

Keep `--output` (default current directory) and `--dry-run` separate from persisted stack settings. Generate `configuray.yml` from effective settings, excluding local paths and execution flags. FR-007 specifies output only. Defer YAML input and precedence rules until a read workflow is defined.

## 10. Generation Plan

Represent a plan as an immutable ordered collection. Each entry holds a unique relative path, final UTF-8 bytes and optional metadata such as an explicit mode if needed. No mode override is needed initially.

| Order | Path | Content |
| --- | --- | --- |
| 1 | `Dockerfile` | Multi-stage Maven build and non-root Java 21 runtime |
| 2 | `.dockerignore` | Build context exclusions that preserve required Maven inputs |
| 3 | `configuray.yml` | Effective declarative settings |

Attach a separate inspection report keyed by path to form the inspected plan. For example, an existing `Dockerfile` blocks creation of all three files. Findings describe a snapshot and never change the generated bytes. Reject duplicate targets before inspection.

## 11. Template Rendering

Resolve fixed template keys through package resources. Use Jinja2 with `StrictUndefined`, explicit LF endings and a single final newline. Render only allowlisted values appropriate to each syntax. Never evaluate user text as template source. Keep defaults and stack decisions outside templates.

Fix ordering and whitespace, exclude timestamps, environment values and absolute paths, and compare bytes across platforms. Reproducibility covers generated files for the same generator, templates, rendering environment and effective settings. External image tags and Maven repositories can still change build results.

## 12. Filesystem Security

Treat the explicitly selected output directory as the boundary. The proposed initial policy requires an existing directory under the user's control. FR-009 does not specify automatic directory creation. Confirm this choice before implementation and explain how to create a missing directory in the error message.

1. Inspect the root and its ancestors without blindly following links. Reject ambiguous paths, parent traversal, symbolic links and redirecting Windows reparse points such as junctions. Resolve relative roots against the invocation directory once.
2. Allow only the three literal leaf names in section 10. Reject absolute entries, separators, drive prefixes, alternate streams and traversal. Never concatenate untrusted stack names into paths.
3. Inspect every destination without following links. Any existing entry, including an identical file, directory or dangling link, blocks the batch. Treat inaccessible or uncertain state as an error. Offer no force mode.
4. Bind operations to the verified directory using directory handles and no-follow semantics where supported. Recheck identity and enforce exclusive creation at the actual write. Require equivalent protections on each platform or refuse unsafe operations. Never fall back to truncating or replacing an existing entry.
5. Where supported, stage complete bytes in exclusively created files inside the verified root and publish each with atomic no-replace semantics. Otherwise exclusive creation can expose incomplete content on failure. Clean up only verified, attempt-owned temporary files. Report created, incomplete, failed and skipped paths. Never delete an uncertain target to roll back.

A [check followed by a separate use](https://cwe.mitre.org/data/definitions/367.html) leaves a race window. A competing process may insert a file or redirect an ancestor. Exclusive creation protects the leaf alone. Even an open directory can be moved by an actor controlling its parent. Require a stable, trusted directory hierarchy and avoid hostile shared roots. Validate platform capabilities before release, especially on Windows and network filesystems. No portable transaction covers the entire batch.

## 13. Proposed Repository Structure

Only the documentation portion of this layout belongs to CFG-002.

```text
docs/
  architecture.md
  adr/
pyproject.toml
src/configuray/
  __init__.py
  cli.py
  application.py
  filesystem.py
  core/
    __init__.py
    configuration.py
    engine.py
    plan.py
    renderer.py
  templates/
    spring-boot/
tests/
  unit/
  integration/
  fixtures/
```

## 14. Technology Stack

Propose Python 3.12+, standard `pyproject.toml` metadata, Hatchling builds and uv for development. Typer, Pydantic and Jinja2 cover command parsing, typed validation and rendering respectively. Defer PyYAML as a runtime dependency. See the [decision index](adr/README.md) for alternatives.

## 15. Testing Strategy

- **Unit** — Test invalid stacks, boundary ports, extra fields, missing template variables and byte-for-byte fixtures. Repeat generation under different working directories. Check that preview matches written bytes.
- **Service and CLI** — Exercise help, version, listing, initialization, actionable errors and exit codes. Verify dry-run never calls the write operation and leaves the directory unchanged.
- **Filesystem** — On Linux, macOS and Windows test custom roots, traversal, links, junctions where applicable, conflicts, permission errors, concurrent creation and interrupted writes. Assert outside files and existing content remain untouched.
- **Distribution** — Build and install a wheel in isolation, verify bundled resources and run offline. Measure basic generation against the two-second target excluding installation and external processes.
- **Integration** — Parse generated YAML with a test-only parser, build the generated Dockerfile against a sample project, verify non-root execution and probe HTTP readiness. Keep Docker checks separate from offline generation tests.
- **Quality gates** — Target at least 80% automated coverage, passing lint and type checks, and successful CI. Track release documentation and publication separately under [MVP acceptance criteria](mvp-scope.md).

## 16. Future Extensibility

For FastAPI, add a validated profile, template mapping, resources and fixtures. Keep the plan and writer unchanged for the same output names. Revisit path policy before adding nested CI workflows. Compose and CI/CD are later generators. A future Studio could call planning without invoking the CLI or granting disk access. Defer plugin discovery and automatic detection.

## 17. Architectural Constraints and Trade-offs

One package couples releases but keeps installation simple. Holding all bytes in memory is inexpensive for three small files. Strict conflict handling requires users to reconcile existing files themselves. Cross-platform path safety needs platform tests and may limit supported filesystems. Confirm the Python floor, output directory policy and platform safeguards before accepting the relevant ADRs.

## 18. Architecture Decision Records

The [ADR index](adr/README.md) tracks the eight proposals, their alternatives and how maintainers can revise or supersede them.
