# Technical Specification

## Verified upstream baseline

- Project: `HakanSeven12/OpenCADStudio`
- License: GPL-3.0-or-later (current upstream `Cargo.toml`)
- Implementation: Rust with `iced` and `wgpu`
- Browser target: WebAssembly built by Trunk from `web-app.html`
- Native target: desktop binary with optional headless automation server
- Upstream container image: none published in GitHub Packages
- Upstream container/Compose definition: none
- Upstream web deployment: static GitHub Pages artifact

The upstream integration candidate is Open CAD Studio `2026.52.0` at revision
`f9adc790949882d747a5081a79b16c5f0c00152c` (2026-12-22), 234 commits
after the previously integrated `b1848b2b564fb8c0b2d0cefd95c1fd0f707c63c0`.
The exact revision identifies a build independently of its version string;
this candidate is not a deployed baseline until CI and rollout checks pass.
The modular workspace now places drawing I/O in `crates/ocs_io`, UI messages
in `crates/ocs_ui`, and session state in `crates/ocs_session`. The fork's R12
writer is housed in `crates/ocs_io/src/io/export_dxf_r12.rs`, with its UI
message and app-command routing adapted to those boundaries. The lockfile pins
`opencaddocument` at `0fc8c8facbcae1a9e91b4c7d31b23c7b95678602`,
`acadrust` at `9f4b71ed7234c51b7172f83f99f6ffeae1915ab4`, and Solidcore
at `8d13606427d8f54d4acb41d01ad6aee88579283a`.
The container builder must install the exact `wasm-bindgen-cli` version selected
in `Cargo.lock`; for this baseline that version remains `0.2.108`. The verified
builder baseline remains the official `rust:1.92.0-bookworm` image; the new
revision's release build must pass on Debian before rollout is accepted.

## Recommended runtime model

- Maintain a source fork because no official OCI image exists and the web build
  must be compiled from source.
- Build a custom OCI image in two stages: pinned Rust/Trunk build stage and a
  small unprivileged static-file server stage.
- Use `ROLLOUT_REVISION` as the single immutable source for both the detached
  Git checkout and OCI image tag. Compose uses `dev` only when no rollout
  revision is configured; there is no separate production image-tag variable.
- Build the upstream `web-app.html` target directly at `/`. Upstream GitHub
  Pages additionally publishes a marketing landing page and moves the app to
  `/app/`; the private runtime intentionally keeps the established root URL so
  reverse-proxy routes and bookmarks remain stable.
- Stamp the generated service-worker cache from built bundle contents via
  `scripts/stamp-container-cache.sh`, rather than shipping the `v1` placeholder.
  The relative PWA manifest and worker registration resolve at `/`.
- Prepare the generated bundle before stamping: remove only Trunk's recognized
  duplicate main-WASM preload and produce deterministic gzip sidecars for WASM.
  Caddy serves the sidecars when supported, retaining original bytes otherwise.
  This packaging overlay is required until upstream/Trunk and the serving path
  eliminate the duplicate cold fetch and uncompressed transfer.
- Exclude the upstream external analytics loader from `web-app.html`, guarded
  by a packaging regression test. This is not a blanket network-offline policy.
- Serve the static WASM application with the existing COOP/COEP header policy
  coordinated with the external proxy. The current browser build does not
  require SharedArrayBuffer for its main thread plus dedicated Web Worker.
- Use rootless Podman and bridge networking with one explicitly published HTTP
  port. Host networking is unnecessary because the application has no service
  discovery, broadcast, or host-device requirement.
- Keep TLS termination and certificates in the external reverse proxy. The
  proxy-to-backend hop is HTTP unless the private network threat model later
  requires explicit backend TLS.
- Do not bind-mount application data: the web edition operates in the browser
  and does not provide server-side CAD storage. Keep optional host-side runtime
  state under `dev-ops/storage/*` only if a concrete need is introduced.

## Important web limitations

The web build includes Rust solid modeling through the current Solidcore
integration. Browser file access, printing, native plugins, external
processes, and some platform integrations remain different from desktop; keep
the private web runtime documentation aligned with `docs/native-vs-web.md`.
Upstream now explicitly selects the WebGL2 renderer for the browser build,
avoiding the unstable WebGPU path previously observed in Safari and affected
Chromium adapters.

Ordinary SAVE/autosave can serialize in the worker via `ocs_save`, with an inline
fallback; upstream also offloads additional file reads from the UI loop.
`EXPORTDXFR12` remains the separate ASCII writer with unchanged restrictions.
The upstream `?embed=1` path skips service-worker registration; it does not
provide a Nextcloud integration or server-side CAD storage. Browser recovery/PWA
caches are not server storage or host backups.
See `docs/browser-updates.md` before refreshing an active editing session.

The 234 newly integrated upstream commits add web load progress, service-worker
cache behavior changes, IFC web-worker support, and drawing/UI improvements.
The progress display helps users understand a slow cold start but does not
remove the duplicate main-WASM preload or compress the transport. Re-evaluate
the fork's inherited locale/macOS fixes,
the native/web feature boundary, and any CI exceptions against exact-SHA
results; a passing web type-check is not a passing full Tests workflow or a
verified Debian image.

## Repository target structure

```text
.ai/
.github/workflows/
compose.yaml
compose.override.example.yaml
Containerfile
.env.dist
src/.env.dist
container/
dev-ops/
docs/
README.md
```

## Operations

- Rootless Podman on Debian
- Autostart with `systemd --user`
- Host-side backup timer at 03:30 with 30-day retention
- No cron container
- Generated host units such as `container-*.service` remain untracked
- Shell validation with `bash -n`; Compose validation with
  `podman compose config`; image checks include static headers and health/readiness

The reusable infrastructure, firewall, reverse-proxy, autostart, migration, and
acceptance boundary is defined in `docs/infrastructure-runbook.md`. Concrete
deployment identifiers and acceptance records remain private and untracked.

## Verification gates

- GitHub Tests runs `cargo test --workspace --locked`, including the explicitly
  registered fork test target `export_dxf_r12` (upstream disables test discovery).
- Prior rollout exceptions for PDF tests and an unfinished macOS run do not
  automatically apply to this new baseline. Keep tests enabled and review
  exact-SHA CI outcomes before requesting any new exception.
- GitHub Web build check validates the WASM target; the final release bundle
  and worker are built on the Debian host before the web container is replaced.
- Keep the R12 handlers outside the central update function's stack frame.
- Inspect browser startup through the external HTTPS endpoint after rollout.
- Run `python3 scripts/test_container_packaging.py` for privacy and cache-stamp
  regressions; the same checks run in the container-packaging CI job.
