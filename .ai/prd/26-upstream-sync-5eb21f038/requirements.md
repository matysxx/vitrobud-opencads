# OCSSTACK-26 — Upstream sync 5eb21f038

## Goal

Integrate the reviewed Open CAD Studio upstream revision
`5eb21f0389f1a9f9a93f39c61cf12b4a893abece` (package version `2026.47.0`)
into the maintained fork and private web stack, then roll out only a verified
fork revision through local -> anonymized GitHub -> server.

## Background

The deployed fork integrates upstream `03e4c132` (`2026.44.0`). The reviewed
upstream head is 3,114 commits later and 747 commits after tag `v2026.47`.
The change includes substantial UI, web worker, document, rendering, plugin,
import/export and dependency work. The fork carries a dedicated R12 export,
private-web entry, rootless Podman packaging and a no-publication release guard.

## Requirements

### Functional requirements

- [ ] Merge the exact reviewed upstream commit without rewriting ancestry.
- [ ] Preserve exactly one `EXPORTDXFR12` command, its isolated handler,
  ASCII writer and regression tests; do not silently change normal SAVE.
- [ ] Preserve the explicit browser WebGL2 path and the private web URL at `/`.
- [ ] Preserve container image build, cache stamping, health endpoint,
  rootless runtime scripts and user-systemd integration.
- [ ] Keep external analytics out of the private web entry and prevent this
  fork from publishing upstream's weekly releases or generated wiki.
- [ ] Update the public project/operations documentation for the new upstream
  baseline and any changed browser behavior, with no private infrastructure.

### Non-functional requirements

- [ ] Keep private configuration, CAD data, local task wiki and runtime state
  out of Git and image build context.
- [ ] Preserve the original dirty local checkout; perform integration in an
  isolated worktree.
- [ ] Use one full immutable fork SHA for GitHub CI and server rollout.
- [ ] Do not touch unrelated stacks or restart Podman globally.

## Scope

In scope: upstream merge, compatibility resolutions, targeted regression
checks, public documentation, GitHub publication and approved server rollout.

Out of scope: new product features, Nextcloud integration, upstream pull
request, backup timer activation, direct production hotfix, and claims of
Fusion or machine DXF compatibility without manual acceptance.

## Technical notes

Review `Cargo.lock` against the pinned builder and `wasm-bindgen-cli`; inspect
upstream changes to `web-app.html`, save/worker flow, command dispatch, R12
codec integration and CI/release workflows. Keep `ROLLOUT_REVISION` the sole
production revision source. Upstream release labels do not replace exact SHAs.

## Acceptance criteria

- [ ] Confirm the final fork commit has both prior fork and reviewed upstream
  as ancestors, with no unresolved merge conflicts.
- [ ] Pass local packaging/privacy checks and exact-SHA GitHub Tests, Web build
  and MCP checks (or diagnose and fix failures before rollout).
- [ ] Confirm the public diff contains no secrets, private identifiers or CAD
  drawings; do not include local task wiki.
- [ ] Show the exact SSH command and obtain approval before remote action.
- [ ] Verify server checkout/image, HTTP health, user unit and HTTPS delivery;
  document any verification gap accurately.

## Open questions

None blocking at task start. Resolve merge/build incompatibilities from
evidence before publication; request a decision if a fix would expand scope.
