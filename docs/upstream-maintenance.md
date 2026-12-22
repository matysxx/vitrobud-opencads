# Upstream maintenance

The 2026.52.0 integration candidate at `f9adc790949882d747a5081a79b16c5f0c00152c`
is 234 commits after the previously integrated upstream
`b1848b2b564fb8c0b2d0cefd95c1fd0f707c63c0`. It adds web download
progress, service-worker caching changes, IFC worker support, and drawing/UI
changes. This candidate is not deployed merely because it was merged locally.
Upstream moved drawing I/O into `crates/ocs_io`, UI messages into `crates/ocs_ui`,
and session state into `crates/ocs_session`; new commands register through
`AppCommandStart` rather than the former central match. The fork-specific R12
writer and command must be adapted at these boundaries. Preserve the release
guard, explicit R12 regression target, and private-web analytics exclusion.
Neither passing code tests nor a valid DXF file alone proves machine or Fusion
import compatibility. Prior test waivers applied to earlier rollouts only.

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
- Keep generated-bundle preparation between Trunk and the worker cache stamp.
  The packaging test must reject an unrecognized Trunk preload shape; re-evaluate
  this overlay when Trunk or upstream changes WASM loading. Trunk can put
  adjacent link tags on one line; match the exact tag, not the entire line.
  Keep the expensive Trunk build in a separate Containerfile layer so a
  packaging-guard correction does not require recompiling Rust.
- Keep the external analytics loader out of that private web entry; review new
  remote scripts at each merge and run the packaging privacy regression test.
- Review the `document` alias against `opencaddocument` API changes; ordinary
  SAVE uses converters while the dedicated R12 writer remains separate.
- Preserve WebGL2 and the separate `EXPORTDXFR12` command, writer, and tests.
- Keep R12 handlers in `src/app/update/file/dxf_r12.rs`, the writer in
  `crates/ocs_io/src/io/export_dxf_r12.rs`, the message in
  `crates/ocs_ui/src/ui/message.rs`, and the command registration in
  `src/app/commands/display.rs`.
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
check for that exact full SHA. Do not carry over a prior rollout's PDF or macOS
exception automatically; investigate and disclose each failure. Web, MCP, R12
and packaging must pass. Use that SHA as `ROLLOUT_REVISION` in the
private root `.env`; it drives checkout and image tag without a separate version
setting. Show the complete SSH command and obtain approval before each remote
operation under this workspace's operating policy.

The server runs `./dev-ops/update`, rebuilding the application and worker before
recreating only the web service. Verify checkout, image tag, health, the enabled
user unit, and browser startup through HTTPS. Record the rollback SHA and final
result locally; keep the server configuration and task wiki out of public Git.
The container builder serializes Cargo compilation with `CARGO_BUILD_JOBS=1` to
reduce peak memory during the release WASM build on smaller Debian hosts. This
may lengthen a rollout but does not alter the application or published assets.

Follow `docs/browser-updates.md` for acceptance: an existing editing tab can
intentionally retain its previous worker until all application windows close.
