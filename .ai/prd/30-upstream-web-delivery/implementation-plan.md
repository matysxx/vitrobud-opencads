# OCSSTACK-30 — Implementation plan

1. Freeze upstream SHA and inspect changed web/bootstrap/build paths, release
   dependencies, and fork overlay. Work in a clean isolated branch/worktree.
2. Record requirements and this plan before merging. Merge upstream with the
   existing fork as first parent; resolve conflicts narrowly. Re-check the
   effective fork delta and privacy boundary.
3. Implement container-only generated-bundle preparation: remove only the
   Trunk-inserted main WASM preload after asserting an exact match, produce a
   gzip sidecar for each built WASM, and configure Caddy `file_server` to serve
   it where supported. Preserve uncompressed originals and normal module init.
4. Add synthetic packaging regressions for single preload removal, sidecar
   contents, repeatability, missing/ambiguous inputs, and unchanged unrelated
   HTML; keep cache stamping tied to the final served bundle.
5. Update sanitized technical/operations docs and run local Python, shell,
   TOML, diff/privacy, and available build/config checks. Do not infer browser
   success from static checks.
6. Only after passing gates, request authorization for publication to GitHub;
   then require exact-SHA CI. Server rollout remains a later, separately
   approved SSH step via `local -> GitHub -> server`.

## Stop conditions

- Stop if upstream merge alters the web runtime or R12 behavior beyond narrow
  conflict resolution, if required tests fail, or if compression/preload
  packaging cannot be verified without risking an unusable image.
