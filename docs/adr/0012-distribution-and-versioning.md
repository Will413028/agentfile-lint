# ADR 0012: Distribution as a git repository with tags, pinned by full SHA

Status: accepted. Date: 2026-10-31; amended 2026-11-01 (rename and PyPI). The rule that new rules start
at `warn` is obsolete: ADR 0011 removed the `warn` level in 0.15.0. Pinned vendored copies are
described in ADR 0013.

## Context

The tool is used by several repositories, so consumers need a way to obtain it and a way to judge the
risk of an upgrade. "Pin by SHA" and "cut tags" are two halves of the same retrieval path, so they are
decided together.

Constraints:

- Some consumers must not depend on a repository under a personal account at run time (ADR 0013).
- The tool needs Python 3.11 or later (`tomllib`); the interpreter bundled with macOS is 3.9.
- Running through `uvx` needs the network on a cold cache (measured: about 2.7 s cold, failure when
  cold and offline, about 0.4 s warm).
- Pinning third-party code by full commit SHA is a common supply-chain rule and stays in force.

## Options

- **Baseline. A git repository with tags, pinned by SHA, upgraded by a bot.** pre-commit hooks are a
  repository plus a `rev`; GitHub recommends pinning third-party Actions to a full commit SHA.
- **A. The baseline, offered through several entry points:** `.pre-commit-hooks.yaml`,
  `uvx --from git+...@<sha>`, a composite Action, and a vendored copy (`vendor` subcommand) for
  restricted environments. Semver tags with a changelog, signed tags.
- **B. Also publish to PyPI.** The most convenient upgrade path.
- **C. Vendored copy only.** Fully offline, but every consumer upgrades by hand and cannot use
  autoupdate.
- **Versioning D. Track the SHA of the main branch with no tags. E. A floating `v1` tag.**

## Decision

- Distribution: option A. No PyPI at first.
- Versioning: semver git tags with a CHANGELOG. Changing a rule id or removing a rule is a major
  change. Tags are signed with SSH. Consumers pin the full 40-character SHA and note the version in a
  comment.

## Rationale

- Not B at first: PyPI needs publishing credentials, claims a name and widens the supply-chain surface;
  for a small tool with one maintainer, git plus SHA already gives reproducibility. Cost: no one-line
  `pip install`; upgrades rely on a bot or a manual SHA edit.
- Not C as the only channel: public consumers could not autoupdate. It stays as the channel for
  restricted environments because it is offline and starts in about 0.05 s.
- Not D or E: D hides upgrade risk and cannot name a version; E contradicts SHA pinning.
- Cost: four entry points must stay on the same pin, so the experimental `check-pins` subcommand checks
  that one SHA appears everywhere.

## Consequences

An upgrade diff shows only the SHA or vendored files plus a CHANGELOG entry. The failure mode is
updating one pin and forgetting another; `check-pins` catches it in CI.

## Revocation triggers

- A consumer that can neither vendor nor reach GitHub, or several more external consumers asking for
  `pip install`: reconsider PyPI.

## Amendment (2026-11-01)

1. **Rename to agentfile-lint (0.4.0).** The original name was already taken on PyPI by another
   package with a similar function, so a bare `uvx` or `pip install` would install the wrong one.
   A README warning and refusing bare references lower the risk but do not remove the clash.
2. **PyPI holds the name only; the way to reference the tool does not change.** "No PyPI" becomes:
   every GitHub release is published to PyPI by `publish.yml` with Trusted Publishing (OIDC, no stored
   token). Consumers still pin the full commit SHA. First release: 0.4.0.

Rationale: the original objection was credentials, name claiming and supply-chain surface. Trusted
Publishing has no long-lived credential, and not holding the name risks losing it, which the rename
showed. Supply-chain hardening: the workflow's actions are pinned by SHA, versions at least two weeks
old are chosen, and nothing is published when the tag and package version disagree.
