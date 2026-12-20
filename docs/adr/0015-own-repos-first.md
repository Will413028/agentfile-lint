# ADR 0015: Use the tool on the maintainer's own repositories first; rules come from real incidents

Status: accepted. Date: 2026-11-11. Partly overrides the earlier launch plan's ordering ("tune the
defaults for strangers first" and "finish breadth before announcing"); those plans were not ADRs.

## Context

The launch plan aimed at a tool that a stranger can trust without configuring it: defaults limited to
objective checks, released as 0.9.0 within a week. A measurement taken on 2026-11-10 showed the default
rules reported nothing on the maintainer's own repositories, and those repositories were still pinned
to 0.4.0, so the SKILL.md, hooks and MCP rules added in 0.5 to 0.9 had never run on them. The
maintainer's own log of configuration incidents (59 entries) was covered by existing rules for only 5;
13 more were statically checkable with no rule, 5 of them generic, and 8 more became checkable once
the reader program's behaviour was known (classification by a subagent: inference, not measurement).

Constraints:

- Claude Code and Codex change loading behaviour and limits between versions; each rule must cite its
  source and be re-read against it.
- A leading tool of the same kind already exists (agnix: large rule table, LSP, autofix).
- Vendored copies for restricted environments still apply (ADR 0013).

## Options

- **Baseline. Layer the checks and use the most complete existing linter for the deterministic layer:**
  the reader programs' own validators, agnix in CI, a model audit, and behaviour evals; this repository
  only maintains.
- **A. Follow the original plan:** keep tuning defaults for strangers, then announce and observe.
- **B. Use it on the maintainer's own repositories first** (chosen): upgrade them to 0.9.0, move
  duplicated checks into this tool, and derive new rules from the incident log.
- **D. Add a model-audit subcommand to this tool.**

## Decision

1. Option B, not the baseline, A or D.
2. No architectural refactor: the engine is small, rules are data and the dependency direction is
   tested; two independent reviews found no evidence that a refactor is needed.

## Rationale

- B addresses the actual cause of "the tool does not find our own problems": it was not run on its own
  repositories and its rules did not come from its own incidents.
- Not the baseline: a trial of agnix produced very few real findings against the maintainer's repos
  and several false positives, and its rule table matched only one class of the incidents.
- Not A: with zero findings on its own repositories the announcement could only claim "trustworthy
  for strangers", not name what it caught.
- Not D: duplicates a model audit already in use.
- Cost: the announcement is delayed and tuning for strangers pauses; the showcase shifts from breadth
  to rules grown from real incidents.

## Consequences

- The maintainer's repositories run 0.9.0 or later, and duplicated checks elsewhere go away.
- Each new rule records the incident it came from; it counts as a success only if it catches at least
  one real problem in the maintainer's repositories.

## Revocation triggers

- None of the first three incident-derived rules catches a real problem in the maintainer's own
  repositories: reconsider, including the baseline.
- agnix covers most categories of the incident log: reconsider the baseline.
