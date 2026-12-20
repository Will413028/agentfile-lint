# ADR 0014: Plans and per-consumer adoption details stay out of the public repository

Status: accepted. Date: 2026-10-31.

## Context

The tool is public, but its planning, inventory and spike material describes specific consumer
repositories, some of them private or company-owned. These documents need a home.

Constraints:

- Publishing is irreversible: once pushed, history and content cannot be recalled.
- Information about private consumers must not leak into the public repository.
- A public file cannot point at a private location, because the pointer itself discloses that it
  exists.

## Options

- **Baseline. Keep design and decision records in the same repository as the code** (the usual
  `docs/adr/` convention). A single source.
- **A. Publish the plans and anonymise them first.** Requires rewriting the whole history; even
  anonymised descriptions reveal that the consumers exist; old versions stay in history.
- **B. Keep plans and per-consumer adoption details in a private place; the public repository tracks
  only generic design (`docs/design.md`) and generic ADRs (`docs/adr/`).**
- **C. Keep the whole repository private.** That breaks public consumers' CI and `rev` references.

## Decision

Option B. Plans, inventories, requirements, spike results and the original decision records are kept
privately. The public repository tracks only generic design and ADRs that do not name consumers and
does not reference the private location; any pointer to it lives only in an untracked local file.
Before publishing, tracked files and the whole history are scanned with an extended term list, and any
hit means rebuilding from a clean orphan commit.

## Rationale

- Not the baseline: the planning material names private repositories, so keeping it together means
  anonymising it.
- Not A: anonymisation is never complete and rewriting history is costly; writing only generic content
  from the first commit is simpler.
- Not C: the tool would lose its public distribution path.
- Cost: decisions live in two places and readers of the public repository do not see the adoption
  context; each public ADR is written separately as a generic version.

## Consequences

Tracked files, commits and issues contain no consumer-internal information, verified by searching them
with the term list.

## Revocation triggers

- A third party wants to contribute and needs the adoption context: reconsider which parts can be
  generalised and published.
