# OCSSTACK-29 — Implementation plan

1. Freeze and inspect the fetched upstream SHA, changed architecture, fork-only
   patches, and build dependencies. Keep this work in an isolated worktree.
2. Record requirements and plan before implementation; merge upstream with
   previous fork as first parent. Resolve conflicts narrowly and inspect the
   effective diff, especially R12, web entry, container, locales, and workflows.
3. Update public project context, technical specification, README/runbooks and
   provenance records. Do not copy host-specific values or local task wiki.
4. Run focused fork regressions, upstream tests where feasible, packaging and
   shell checks; verify web build and exact-SHA GitHub CI before publication.
5. Commit using Conventional Commits and publish only after privacy and ancestry
   review. Deploy only the published verified SHA via `dev-ops/update`, with an
   explicit SSH command and fresh approval; verify service and HTTP health.
6. Update the local-only task wiki with results, blockers, and handoff.
7. If the Debian release image build is killed under memory pressure, verify the
   old runtime first, then limit Cargo build concurrency in the builder stage.
   Re-run packaging and privacy checks, publish a separate fork-only commit,
   require exact-SHA CI, and retry through an explicitly approved repository
   rollout. Verify the replacement container separately.

## Stop conditions

Stop before publication or rollout if merge conflicts cannot be resolved
without changing upstream behavior, if required tests fail without an explicit
exception, or if the new upstream runtime/build cannot be validated.
