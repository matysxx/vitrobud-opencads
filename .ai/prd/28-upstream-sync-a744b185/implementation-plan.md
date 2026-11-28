# OCSSTACK-28 — Implementation plan

1. Inventory upstream delta, pinned dependencies, test changes and release/build impact.
2. Merge exact upstream SHA in an isolated worktree, resolve conflicts preserving fork changes, and review the resulting diff.
3. Update sanitized technical and operational documentation, including the narrow user-approved CI exception.
4. Run local packaging/shell/privacy checks, commit with Conventional Commits and publish exact revision to GitHub `main`.
5. Verify exact-revision GitHub CI. Proceed only if failures are confined to the three named inherited PDF tests; do not disable tests.
6. Present each exact SSH preflight, rollout and post-check command separately and await approval. Use the existing repo-driven Debian build/update path; verify container and user service afterward.
