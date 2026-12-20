# ADR 0013: Restricted environments use a vendored, pinned copy

Status: accepted. Date: 2026-10-31; amended 2026-11-04. Implemented by the `vendor` subcommand and the
copy's `verify.py` (see `docs/design.md`).

## Context

Some consumers, typically company repositories, cannot have tracked files or CI that depend at run
time on a repository under a personal account (supply-chain and organisation policy). Changes to
their hooks and CI go through team review, which may refuse them; a refusal stops the work and is not
bypassed. The tool needs Python 3.11 or later, which developer machines must satisfy.

## Options

- **Baseline. Reference the upstream repository with `rev` pinned to a SHA**, the usual pre-commit
  practice.
- **A. A vendored, pinned copy:** copy the tool's source into the consumer repository, record the
  upstream tag, commit and SHA-256 in a README, and generate and upgrade it with the `vendor` command.
- **B. Host the tool in a private repository and reference that.** The consumer still depends on a
  personal account, and public consumers cannot check it out.
- **C. The consumer maintains its own fork or rewrite.** Full autonomy, but rules diverge and both
  sides must be maintained.

## Decision

Option A. The copy lives inside the consumer repository and nothing is fetched at run time. The
recorded tag, commit and SHA-256 let a reviewer compare the copy with upstream. An upgrade is a new
`vendor` run and a new reviewed PR.

## Rationale

- Not the baseline: it makes the consumer's CI depend on a personal-account repository at run time,
  which the constraint excludes. Cost: no bot-driven upgrades.
- Not B: it adds a dependency and breaks `rev` references for public consumers.
- Not C: the maintenance cost of divergent rules exceeds copying a standard-library-only program.
- Cost: every upgrade is a reviewed PR and someone must remember to make it. The checksums let the
  reviewer confirm the copy is unmodified.
- Observed side effect: a consumer's own repository scans (for example a model-policy scan) must
  exclude the vendored directory, or they scan the copy's contents.

## Revocation triggers

- Violations reaching the main branch because the local hook was skipped with `--no-verify` in a
  consumer without CI: reconsider and push for a CI workflow.
- The consumer's policy begins to allow references to personal repositories, or the tool is
  distributed internally: reconsider vendoring.

## Amendment (2026-11-04)

The restriction on naming personal workflow tools in a company repository was relaxed to a ban on
private notes and personal knowledge-base references only. The decision itself is unchanged: it rests
on the constraint that tracked files do not depend on a personal-account repository, which is
independent of that rule.
