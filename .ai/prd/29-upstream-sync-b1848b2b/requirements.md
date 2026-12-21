# OCSSTACK-29 — Upstream sync b1848b2b

## Goal

Integrate Open CAD Studio upstream revision
`b1848b2b564fb8c0b2d0cefd95c1fd0f707c63c0` into the maintained fork,
preserving published fork changes and the rootless Podman stack. Deliver by
local -> anonymized GitHub -> server only after applicable verification gates.

## Background

Fork `main` starts at `4630caedca94c9df6bad992b788cad801ed6c229` and
integrates upstream `a744b185c9c44e22125b1e603167c7a6645d56c1`.
The new upstream has 3933 additional commits and changes thousands of files;
this is a high-risk integration. Uncommitted R12 work in the primary checkout
belongs to another task and must remain untouched.

## Requirements

- Preserve auditable upstream ancestry; no squash or public-history rewrite.
- Preserve the published `EXPORTDXFR12` implementation, its tests, and existing
  normal SAVE behavior. Keep the primary dirty checkout unchanged.
- Preserve public container packaging, privacy, cache stamping, operations,
  and GitHub workflow safeguards; adapt only where upstream architecture requires.
- Keep public source and documentation free of private addresses, paths,
  hostnames, secrets, CAD files, and runtime state.
- Update project and operating documentation to reflect the verified upstream
  baseline and any changed build/runtime requirements.
- Validate local tests, web/container build feasibility, shell/packaging checks,
  exact-SHA CI, and ancestry before rollout. Do not silently waive new failures.
- Show each exact SSH command and obtain a fresh approval before execution.
- Keep the source-build image viable on a resource-constrained Debian host without
  changing application behavior or using host-local build settings in Git.

## Out of scope

Uncommitted R12-layer-symbols changes, Nextcloud/LDAP, upstream pull request,
unrelated stacks, global Podman restart, and direct server editing.

## Acceptance

- [ ] Fork commit contains previous fork and chosen upstream as ancestors.
- [ ] Fork-specific R12 and packaging behavior survives the integration.
- [ ] Public diff is anonymized and documentation is current.
- [ ] Required local and GitHub checks pass or blockers are explicitly reported.
- [ ] Server runs only a verified exact revision after separately approved SSH.
