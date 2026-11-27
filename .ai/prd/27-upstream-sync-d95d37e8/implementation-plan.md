# OCSSTACK-27 — Implementation plan

1. Record immutable `origin/main` and upstream revisions, release version,
   dependency pins, changed paths and upstream CI status. Keep the dirty
   original checkout isolated.
2. Merge the reviewed upstream SHA into the clean task worktree without
   squashing. Resolve only real conflicts, preserving fork behavior and
   upstream's new point-tool work.
3. Update `.ai/project/tech-spec.md` and `docs/upstream-maintenance.md` for
   the verified revision/pins and the current CI gate. Do not add host values.
4. Run local packaging, privacy and shell checks. Inspect R12 command/handler,
   web entry, Containerfile, Compose and release/wiki guards. Commit with
   Conventional Commits and publish only the reviewed commit to GitHub `main`.
5. Check exact-SHA Tests, Web build and MCP outcomes. If the inherited PDF
   failures persist, report them without turning tests off or claiming green.
6. Only after the required gates pass or the user explicitly accepts a
   documented exception, show the exact read-only SSH preflight and await
   approval; then show and approve each rollout/verification SSH operation.

The final Debian image build and browser acceptance are distinct from
WebAssembly type-checking. No local macOS container run is required.
