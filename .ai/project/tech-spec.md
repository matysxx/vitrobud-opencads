# Technical Specification

## Verified upstream baseline

- Project: `HakanSeven12/OpenCADStudio`
- License: GPL-3.0-only
- Implementation: Rust with `iced` and `wgpu`
- Browser target: WebAssembly built by Trunk from `web-app.html`
- Native target: desktop binary with optional headless automation server
- Upstream container image: none published in GitHub Packages
- Upstream container/Compose definition: none
- Upstream web deployment: static GitHub Pages artifact

The integrated upstream baseline is Open CAD Studio `2026.47.0` at revision
`d95d37e8cbfff7d6abc90ba69db0aa1e32aa14cc` (reviewed 2026-11-27). The exact Git
revision identifies the build independently of the release version string.
The application imports its drawing database as `document` (package
`opencaddocument`, lockfile revision `a42aff6c75d244c51e82ee36d13aed9191613075`;
its `acadrust` dependency is pinned at `f1f7a8b46c3162991a1bd95134716b0444f74ef7`)
and its graph as `graph` (`5e4dc20c50d1280bed312598fb757ecf71513b54`).
Solid modeling now uses Solidcore (`8d1db50` in `Cargo.toml`), with local
`ocs_geom`, `ocs_constraints`, and `ocs_solid` crates; the old `codec` and
`opencadkernel` aliases no longer describe this baseline.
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

The 16 commits after the previous integrated upstream `5eb21f038` primarily
extend Civil/COGO point workflows and translations. They do not alter the
fork's R12 export or the PDF image-export test/source paths. A passing web
type-check is not a passing full Tests workflow or a verified Debian image.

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
- GitHub Web build check validates the WASM target; the final release bundle
  and worker are built on the Debian host before the web container is replaced.
- Keep the R12 handlers outside the central update function's stack frame.
- Inspect browser startup through the external HTTPS endpoint after rollout.
- Run `python3 scripts/test_container_packaging.py` for privacy and cache-stamp
  regressions; the same checks run in the container-packaging CI job.
