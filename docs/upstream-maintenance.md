# Upstream maintenance

The 2026.47.0 review at `a744b185c` includes the `document` alias for `opencaddocument`,
Solidcore geometry, modularized app message/update dispatch, expanded browser
worker file I/O, and the `?embed=1` bridge. Keep the fork's no-automatic-release
guard, explicit R12 regression target, and private-web analytics exclusion
when adapting these changes. CI validates code; machine importer compatibility
still requires separate acceptance.

The 89 upstream commits since `d95d37e8` add `ocs_base`, security hardening,
layout/toolbars, snap tracking and translations. They pin `opencaddocument` at
`840feb9e8f881e30d37f70d5627e2d0e5aad4217` (through it, `acadrust` at
`a93cbfba7ff0fa7378b1bb7d663f3ac9fd62391d`). The fork carries a minimal
Chinese locale correction to preserve the literal BACTIONBAR command keywords;
the reviewed upstream CI fails that test on all three platforms. The new
`ocs_base` crate also needs its own macOS `objc2-app-kit` dependency for
`NSFont`; declaring it there repairs a macOS-only compile failure without
altering the Debian/browser runtime. The prior
reviewed upstream revision and fork failed three `pdf_export_images_check` tests.
The user explicitly accepted only those three inherited PDF failures for this
rollout; the tests remain enabled and other failures are not waived. Review
exact-revision Tests results and record any inherited failure openly.

Remotes:

- `origin` — maintained deployment fork
- `upstream` — `HakanSeven12/OpenCADStudio`

## Local integration

Read `.ai/guidelines.md`, project context/specification, and the last task's local
wiki. Create requirements and an implementation plan before merging. If the
main checkout contains unfinished work, use an isolated worktree at `main`.

Review procedure (replace placeholders with reviewed immutable revisions):

```bash
git fetch upstream main
git log --oneline --decorate main..upstream/main
git merge --no-ff <reviewed-upstream-sha>
```

Review upstream web/native behavior, Cargo changes, Trunk configuration, and
release workflows before merging. Re-run stack validation and build testing.
Never force-push rewritten upstream history to `main`. Preserve upstream merge
ancestry rather than squashing the synchronization.

## Maintained fork checks

- Keep the container build at the root application URL `/` using `web-app.html`.
- Keep the external analytics loader out of that private web entry; review new
  remote scripts at each merge and run the packaging privacy regression test.
- Review the `document` alias against `opencaddocument` API changes; ordinary
  SAVE uses converters while the dedicated R12 writer remains separate.
- Preserve WebGL2 and the separate `EXPORTDXFR12` command, writer, and tests.
- Keep R12 handlers in `src/app/update/file/dxf_r12.rs` and dispatch/message
  variants in upstream's modular app structure.
- Verify renamed document APIs against the R12 output regression tests.
- Register fork test targets explicitly when upstream disables auto-discovery.
- Preserve the weekly-release and wiki-publisher repository guards and
  rootless runtime scripts.
- Match `wasm-bindgen-cli` to `Cargo.lock`; review builder compatibility.
- Review upstream `?embed=1` and its service-worker bypass before any future
  embedding integration; this update does not connect a cloud drive.
- Update the technical specification when dependencies or web behavior change.
- Confirm private configuration, drawings, local wiki, and runtime state are
  excluded from Git and the container build context.
- Run `python3 scripts/test_container_packaging.py`, align Podman/Docker context
  rules and preserve the bundle-derived worker cache stamp after Trunk builds.

## GitHub and server gates

Publish the reviewed fork commit to GitHub `main` and inspect Tests and Web build
check for that exact full SHA. A Tests failure is acceptable for this rollout
only if confined to the three explicitly accepted PDF cases named above; Web,
MCP, R12 and packaging must pass. Use that SHA as `ROLLOUT_REVISION` in the
private root `.env`; it drives checkout and image tag without a separate version
setting. Show the complete SSH command and obtain approval before each remote
operation under this workspace's operating policy.

The server runs `./dev-ops/update`, rebuilding the application and worker before
recreating only the web service. Verify checkout, image tag, health, the enabled
user unit, and browser startup through HTTPS. Record the rollback SHA and final
result locally; keep the server configuration and task wiki out of public Git.

Follow `docs/browser-updates.md` for acceptance: an existing editing tab can
intentionally retain its previous worker until all application windows close.
