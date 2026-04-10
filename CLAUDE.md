# CLAUDE.md — x1_validator

This file provides guidance for AI assistants working in this repository.

## Project Overview

**x1_validator** is a nascent project currently in the initial setup phase. As of the latest analysis, the repository contains only a project title and branding assets. No source code, build system, or test infrastructure has been established yet.

Repository: `buhix630-x1/x1_validator`

---

## Current Repository Structure

```
x1_validator/
├── CLAUDE.md          # This file
├── README.md          # Project title only ("# x1_validator")
└── logo/
    ├── buhixX1val logo.png          (5.7 MB — primary logo)
    ├── buhixX1val logo small.png    (1.1 MB — small variant)
    └── buhixX1val logo jpg.jpg      (92 KB — JPEG variant)
```

---

## Git Workflow

### Branches

| Branch | Purpose |
|--------|---------|
| `main` | Stable, production-ready code |
| `claude/<description>` | AI assistant working branches |

### Push Convention

Always push with tracking:
```bash
git push -u origin <branch-name>
```

Retry on network failure with exponential backoff (2s → 4s → 8s → 16s), up to 4 retries.

### Commit Style

- Use clear, descriptive commit messages in the imperative mood ("Add feature X", "Fix bug Y")
- Keep the subject line under 72 characters
- Reference issue numbers where applicable

### Signing

Commits are signed using SSH. The signing key is configured at:
```
/home/claude/.ssh/commit_signing_key.pub
```
Do not bypass signing (`--no-gpg-sign`) unless explicitly instructed.

---

## Development Conventions (to be adopted as the project grows)

Since no language, framework, or build system has been chosen yet, the following are placeholder conventions to be updated once the stack is defined.

### When Adding Source Code

- Document the chosen language and framework in this file
- Add a `.gitignore` appropriate for the chosen stack
- Add a `README.md` with setup instructions and usage examples
- Add CI/CD configuration (e.g., GitHub Actions) to automate tests and linting

### When Adding a Build System

- Document the commands to build, test, and lint in the **Commands** section below
- Pin dependency versions to ensure reproducible builds

### When Adding Tests

- Document the test runner and how to run tests locally
- Aim for tests to run quickly (under 60 seconds for the full suite)
- Never skip tests to work around failures — fix the root cause

---

## Commands

_No build system is configured yet. Update this section once the stack is established._

```bash
# Placeholder — replace with actual commands

# Install dependencies
# <command here>

# Run tests
# <command here>

# Build
# <command here>

# Lint / format
# <command here>
```

---

## AI Assistant Guidelines

### General Rules

- **Read before modifying.** Always read a file before editing it.
- **Minimal changes.** Only change what is necessary for the task at hand. Do not refactor surrounding code, add comments, or improve formatting unless explicitly asked.
- **No speculative code.** Do not add features, helpers, or abstractions for hypothetical future requirements.
- **No security vulnerabilities.** Avoid command injection, XSS, SQL injection, and other OWASP Top 10 issues.
- **No unnecessary error handling.** Only validate at system boundaries (user input, external APIs). Trust internal code guarantees.

### Risky Actions — Confirm Before Proceeding

Always ask the user before:
- Deleting files or directories
- Force-pushing (`git push --force`)
- Resetting hard (`git reset --hard`)
- Modifying CI/CD pipelines
- Pushing to `main`
- Any action visible to others (creating PRs, posting comments, sending messages)

### Pull Requests

Do **not** create a pull request unless the user explicitly asks for one.

### Branch Targeting

All development work goes on the designated feature branch. Never push to `main` without explicit user permission.

---

## Notes for Future Updates

When the project matures, expand this file to include:

- **Architecture overview** — how the system components fit together
- **Data model / schema** — database tables, key entities
- **Environment variables** — required `.env` keys and what they do
- **External dependencies** — third-party services, APIs
- **Deployment process** — how to deploy to staging and production
- **Debugging tips** — common failure modes and how to diagnose them
