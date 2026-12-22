# OCSSTACK-30 — Upstream sync and private web delivery

## Goal

Integrate verified upstream `f9adc790949882d747a5081a79b16c5f0c00152c`
without losing fork changes, and address the measured cold-load cost of the
private container's browser bundle without editing upstream application logic.

## Evidence and boundaries

- Previous fork `main` and server run `6ff326342dde747874af9aae1d9597cbd0d70861`.
- A fresh Safari browser loaded the Start page after two 247 MB main-WASM
  transfers took about 2.6 minutes on a local network. The HTTPS response had
  no `Content-Encoding` even when gzip/zstd were accepted.
- Trunk-generated HTML preloads the WASM and its inline module also calls
  `init()` with the same WASM URL. Do not claim Safari double fetch is fixed
  without a cold browser test.
- Upstream pins the web renderer to OpenGL/WebGL in `src/app/bootstrap.rs`;
  do not add another fork-only Safari WebGPU shim. The reverse-proxy shim is
  external and outside this task.

## Requirements

- Preserve auditable upstream ancestry, `EXPORTDXFR12`, normal SAVE behavior,
  rootless Podman packaging, anonymization, and the untouched dirty primary
  checkout. Keep all host-specific values outside public files.
- Scope performance changes to container build/serving. Prefer a deterministic
  precompressed WASM sidecar and Caddy's documented `precompressed` support;
  retain the original `.wasm` for clients without compatible encoding.
- Address unnecessary WASM preload only if its removal can be bounded to the
  generated container HTML with an explicit regression test and no change to
  Trunk's module init/CSP hash or upstream Pages build.
- Test that main and worker WASM responses retain `application/wasm`, use the
  correct `Content-Encoding`/`Vary` when compressed, and remain available
  uncompressed. Test HTML has exactly one expected initializer and no stale
  WASM preload after packaging.
- Update public project/operations documentation, plus local-only task wiki.
- No commit, push, PR, or server rollout before local validation and privacy
  review. Any SSH operation needs the exact command shown and separate user
  approval. No upstream PR.

## Acceptance

- Fork has the previous fork and chosen upstream SHA as ancestors.
- Synthetic packaging tests pass; Caddy config and generated bundle are
  verified where tooling permits. Exact-SHA CI is required before server rollout.
- Browser cold-load and Safari drawing canvas are measured after a separately
  approved rollout; local tests alone cannot establish that acceptance.
