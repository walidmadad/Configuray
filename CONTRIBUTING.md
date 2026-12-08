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

Automated testing and continuous integration are not yet configured.
They will be introduced in future development phases.
Until then, contributors are expected to manually validate their changes before merging.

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