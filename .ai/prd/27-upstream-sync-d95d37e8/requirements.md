# OCSSTACK-27 — Upstream sync d95d37e8

## Goal

Integrate upstream Open CAD Studio revision
`d95d37e8cbfff7d6abc90ba69db0aa1e32aa14cc` into the maintained public
fork, preserving fork-only DXF R12 export and the private Debian/Podman web
stack. Publish a verified fork revision through local -> GitHub -> server only
when the required gates are satisfied.

## Background

Fork `main` currently points to `af4302a95feeeb3222d1430125210a149cef58db`,
which integrates upstream `5eb21f038`. The new upstream head is 16 commits
later, changing mainly Civil/COGO point tools, locale content and pinned
`opencaddocument`/`acadrust`. The prior full Tests workflow fails three PDF
image-export tests on the upstream repository itself; that failure has not
been waived for a server rollout.

## Requirements

- Preserve upstream ancestry without squashing or rewriting public history.
- Preserve exactly one `EXPORTDXFR12` command, the ASCII writer and regression
  tests; do not change the normal SAVE behavior.
- Preserve rootless Podman packaging, no-analytics private web entry, PWA cache
  stamp, release/wiki publication guards and external proxy boundary.
- Keep the original dirty local checkout untouched; integrate in an isolated
  worktree.
- Update public docs for the new baseline and pin revisions, without private
  runtime identifiers, CAD data or secrets.
- Validate packaging, shell syntax, provenance and exact-SHA GitHub CI. Treat
  inherited upstream PDF test failures as a visible rollout blocker unless
  fixed or explicitly accepted by the user.
- Show every exact SSH command and await separate approval before executing it.

## Out of scope

PDF bug repair, upstream PR, Nextcloud/LDAP integration, unrelated stacks,
global Podman restart, and claims of machine/Fusion DXF compatibility without
manual acceptance.

## Acceptance

- [ ] Fork commit has both previous fork and reviewed upstream as ancestors.
- [ ] Fork R12 and container checks pass; CI results are recorded accurately.
- [ ] Public diff is anonymized and excludes local task wiki/runtime state.
- [ ] No server rollout occurs with a failed required gate absent a documented
      explicit exception and separately approved SSH command.
