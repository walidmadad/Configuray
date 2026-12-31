# Contributing to Configuray

Thank you for your interest in contributing to Configuray.

## Development Workflow

All changes should be associated with a GitHub issue and implemented in a dedicated branch.

The development workflow consists of:

1. Select an issue.
2. Create a dedicated branch.
3. Implement and validate the changes.
4. Commit changes using Conventional Commits.
5. Open a pull request.
6. Review and address relevant feedback.
7. Validate the changes before merging.

## Python Development

Configuray requires Python 3.12 or later. [Install uv](https://docs.astral.sh/uv/getting-started/installation/) for your platform, then run the following from the repository root.

Install the project and development tools in `.venv` and try the CLI.

```bash
uv sync --dev
uv run configuray --help
uv run configuray --version
```

Run the local checks before opening a pull request.

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv run pytest
```

Use `uv run ruff format .` to apply formatting. Run `uv build` to create the source distribution and wheel in `dist/`.

## Pull Request Reviews

Configuray uses CodeRabbit to assist with automated pull request reviews.

Automated reviews focus on:

- Code correctness.
- Security.
- Maintainability.
- Software architecture.
- Test quality.
- Documentation consistency.
- Infrastructure configuration quality.

The review configuration is maintained in [`.coderabbit.yaml`](.coderabbit.yaml).

### Requesting a Review

When automatic reviews are unavailable, contributors can request a review by posting the following comment on a pull request:

`@coderabbitai review`

### Review Guidelines

- Review automated feedback before merging changes.
- Address relevant bugs, security issues, and maintainability concerns.
- Evaluate suggestions critically before applying them.
- Avoid introducing unnecessary complexity.
- Perform a final self-review when no other human reviewer is available.

Automated reviews complement, but do not replace, human judgment and automated testing.

Until continuous integration is configured, run the local checks and manually validate your changes before merging.

CodeRabbit feedback is advisory and does not constitute a mandatory approval requirement.

The project maintainer remains responsible for all merge decisions.

## Commit Convention

Configuray follows Conventional Commits.

Examples:

- `feat(cli): add initialization command`
- `fix(core): prevent unsafe output paths`
- `docs(readme): update usage instructions`
- `test(generator): add integration tests`
- `chore(github): configure automated reviews`

## Security

Never commit credentials, access tokens, private keys, confidential information, or proprietary code.
