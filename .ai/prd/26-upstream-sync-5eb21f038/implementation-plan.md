# OCSSTACK-26 — Implementation plan

## Overview

Integrate one immutable upstream head in an isolated worktree, preserve the
fork-only runtime and R12 export, verify locally, publish to `main`, gate on
exact-SHA CI, then request approval for one guarded server rollout.

## Steps

1. **Establish baseline.** Record `origin/main`, upstream SHA, release tag
   distance and changed areas. Keep the original checkout untouched. Verify
   no private files are in the worktree.
2. **Merge.** Merge `5eb21f0389f1a9f9a93f39c61cf12b4a893abece` with
   ancestry retained. Resolve conflicts at `web-app.html`, command dispatch,
   `src/io/`, `Cargo.toml`, `Cargo.lock`, `.github/workflows/` and other
   touched fork files. Review each resolution against upstream and fork intent.
3. **Protect maintained behavior.** Check `src/io/export_dxf_r12.rs`,
   `tests/export_dxf_r12.rs`, command registration/handler, WebGL2 startup,
   no analytics, `Containerfile`, `compose.yaml`, `scripts/stamp-container-cache.sh`
   and release guard. Adapt tests first if upstream API changes require it.
4. **Refresh documentation.** Update `.ai/project/tech-spec.md`,
   `docs/upstream-maintenance.md` and only other affected public runbooks.
   Describe version and web behavior without host-private values.
5. **Verify and publish.** Run packaging test, shell checks, ancestry and
   privacy scans. Run Rust/web tests locally if toolchain exists; otherwise
   require exact-SHA GitHub Tests, Web build and MCP workflows. Commit with
   Conventional Commits, push to anonymized GitHub `main` only after review.
6. **Roll out with approval.** Show the exact SSH command and await approval.
   Guard expected old SHA/clean tracked state, preserve private environment,
   set `ROLLOUT_REVISION` to the verified fork SHA, fetch GitHub, rebuild on
   Debian, recreate only the web service, and check health, cache, user unit
   and HTTPS. Record results in ignored task wiki.

## Affected files

| File/area | Expected change |
| --- | --- |
| Upstream source and assets | Merge reviewed upstream commits |
| `web-app.html`, `src/app/`, `src/io/`, `Cargo.toml` | Resolve conflicts and preserve fork behavior |
| `tests/export_dxf_r12.rs`, `scripts/test_container_packaging.py` | Adjust only if required by upstream API/build changes |
| `.github/workflows/` | Keep R12 CI target and fork publication guard |
| `.ai/project/tech-spec.md`, `docs/upstream-maintenance.md` | Update verified baseline and operational notes |
| `.ai/prd/26-upstream-sync-5eb21f038/` | Requirements and auditable plan |

## Dependencies and testing

Merge precedes validation; publication precedes server rollout. The server
build is the final release-bundle gate for the private web target. Native
tests/CI do not substitute for manual Fusion or production-machine importer
acceptance. A failed required check blocks rollout.

## Risks

- Large upstream delta may produce non-textual behavior regressions; inspect
  changed command/worker paths and run targeted tests.
- Upstream may alter release workflows or re-add remote scripts; retain guards
  and privacy tests.
- Upstream package/dependency changes may exceed the pinned builder; resolve
  from lockfile and observed builds, not assumptions.
- Browser service-worker updates can retain old code in open tabs; document
  save/close/reopen procedure before user acceptance.
