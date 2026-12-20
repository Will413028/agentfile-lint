# ADR 0016: A consumer's dependency cooldown rule exempts only this tool's own tags

Status: accepted. Date: 2026-10-31.

## Context

Some consumers forbid agents from adding dependencies without listing the name and version, checking
that the release is at least two weeks old, and getting approval. A tag of this tool, released by its
owner, can never be two weeks old at the moment of first adoption.

Constraints:

- The cooldown protects against "a release replaced by a malicious one shortly after publication".
  That reason still holds for third-party dependencies, so the rule is not dropped.
- Pinning `uses:` and dependencies to a full 40-character SHA with the version noted is a separate
  supply-chain rule and is not part of the exemption.
- A new release cannot wait two weeks before being adopted.

## Options

- **Baseline. Wait two weeks and get approval for each version.** Cooldowns for new releases are common
  (Dependabot cooldown, renovate `minimumReleaseAge`).
- **A. Exempt only this tool's own tags;** transitive dependencies and CI Actions follow the original
  rule; pins stay full SHAs.
- **B. Pin an unreleased SHA of the tool.** Avoids tags but loses readable versions and semver
  upgrade rules.
- **C. Exempt all of the tool's dependencies.** Simplest, but passes third-party dependencies too.

## Decision

Option A. The consumer's instruction file gains one line: only this tool's tags skip the two-week wait
and per-version approval; every other dependency, including transitive ones and CI Actions, follows
the original rule, and references are still pinned to a full SHA with the version noted.

## Rationale

- Not the baseline: it blocks adoption, and a cooldown gives no protection against a tag published by
  the owner of the consuming repository.
- Not B: a SHA has no version semantics and conflicts with semver tag distribution (ADR 0012).
- Not C: the cooldown's value is in third-party dependencies.
- Cost: the rule has one exception that must be written into each consumer's instruction file and
  scoped. Transitive build dependencies and third-party Actions still needed individual approval.

## Revocation triggers

- The tool gains a maintainer or publisher other than the consumer's owner: its tags are no longer
  self-owned, so reconsider the exemption.
