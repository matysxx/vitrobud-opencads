# OCSSTACK-28 — Upstream sync a744b185

## Goal

Integrate upstream Open CAD Studio `a744b185c9c44e22125b1e603167c7a6645d56c1` into the maintained fork and roll out the exact verified fork revision via local -> GitHub -> server.

## Requirements

- Preserve upstream ancestry, fork-only `EXPORTDXFR12`, container stack, privacy boundary, no-analytics web entry, and release/wiki guards.
- Keep the original dirty checkout untouched; use an isolated worktree.
- Document new baseline, dependency/toolchain changes, and verification results without private infrastructure identifiers or data.
- Run local packaging and privacy checks and inspect exact-SHA GitHub CI before server rollout.
- User accepts only the three already-known inherited PDF image tests failing: `embedded_ole_inside_insert_reaches_rendered_pdf`, `rotated_nonuniform_insert_preserves_pixel_orientation`, `viewport_projection_clips_images_and_respects_frozen_and_nonplot_layers`. Do not suppress or misreport them. New failures require investigation.
- Show each exact SSH command and wait for separate explicit approval before execution.

## Out of scope

Repairing PDF export, changing normal SAVE, upstream PRs, LDAP/Nextcloud integration, unrelated stacks, and global Podman restart.

## Acceptance

- Fork merge commit has prior fork and reviewed upstream as ancestors.
- R12, packaging, Web and MCP gates pass; any full Tests failures are limited to the accepted three inherited PDF cases.
- Public changes are anonymized and runtime/private state is excluded.
- Server checks out and builds precisely the GitHub revision verified locally, with no direct tracked-code edits.
