# PRD — Open CAD Studio Container Stack

## Purpose

- maintain an auditable Open CAD Studio fork
- publish a reusable, anonymized private-web-runtime stack
- preserve repository-driven rollout and strict privacy boundaries

## Current tasks

- `OCSSTACK-29` — Integrate upstream `b1848b2b` through the new modular
  architecture while preserving the R12/container overlay
  (`29-upstream-sync-b1848b2b/`). This is a candidate until exact-SHA checks
  and deployment acceptance finish; older rollout exceptions do not transfer.

- `OCSSTACK-28` — Sync reviewed upstream revision `a744b185c` and retain the
  container/R12 overlay (`28-upstream-sync-a744b185/`). The three previously
  identified inherited PDF failures were accepted only for that rollout.

- `OCSSTACK-27` — Sync reviewed upstream revision `d95d37e8` while preserving the private web stack
  (`27-upstream-sync-d95d37e8/`)

- `OCSSTACK-26` — Sync reviewed upstream revision `5eb21f038` while preserving the private web stack
  (`26-upstream-sync-5eb21f038/`)

- `OCSSTACK-25` — Sync reviewed upstream revision `03e4c132`
  (`25-upstream-sync-03e4c132/`)

- `OCSSTACK-24` — Sync reviewed upstream revision `9d0f29aa` with fork compatibility and privacy review
  (`24-upstream-sync-9d0f29aa/`)

- `OCSSTACK-1` — Scaffold maintained fork and rootless Podman runtime
- `OCSSTACK-2` — Add machine-compatible binary DXF R12 export
  (`2-export-dxf-r12/`)
- `OCSSTACK-3` — Sync reviewed upstream revision `2c5b7e76`
  (`3-upstream-sync-2c5b7e76/`)
- `OCSSTACK-4` — Keep one canonical DXF R12 export command
  (`4-canonical-r12-command/`)
- `OCSSTACK-5` — Sync reviewed upstream revision `734afd56`
  (`5-upstream-sync-734afd56/`)
- `OCSSTACK-7` — Correct strict binary DXF R12 group-code framing
  (`7-strict-binary-dxf-r12/`)
- `OCSSTACK-8` — Sync reviewed upstream revision `b0806679`
  (`8-upstream-sync-b0806679/`)
- `OCSSTACK-9` — Sync reviewed upstream revision `d1f90559`
  (`9-upstream-sync-d1f90559/`)
- `OCSSTACK-10` — Switch the machine export to validated ASCII DXF R12
  (`10-ascii-dxf-r12/`)
- `OCSSTACK-11` — Sync reviewed upstream revision `afc94dce`
  (`11-upstream-sync-afc94dce/`)
- `OCSSTACK-13` — Sync reviewed upstream revision `f57c258a`
  (`13-upstream-sync-f57c258a/`)
- `OCSSTACK-14` — Sync reviewed upstream revision `403247cb`
  (`14-upstream-sync-403247cb/`)
- `OCSSTACK-15` — Close public container documentation gaps
  (`15-container-documentation/`)
- `OCSSTACK-16` — Sync reviewed upstream revision `8c61d89b`
  (`16-upstream-sync-8c61d89b/`)
- `OCSSTACK-17` — Sync reviewed upstream revision `6d6defa0`
  (`17-upstream-sync-6d6defa0/`)
- `OCSSTACK-18` — Sync reviewed upstream revision `0425f979`
  (`18-upstream-sync-0425f979/`)
- `OCSSTACK-20` — Prevent inherited weekly release publication in forks
  (`20-fork-release-guard/`)
- `OCSSTACK-21` — Sync reviewed upstream revision `652f4d6b`
  (`21-upstream-sync-652f4d6b/`)
- `OCSSTACK-22` — Sync reviewed upstream revision `41d93b6f` and complete documentation
  (`22-upstream-sync-41d93b6f/`)
- `OCSSTACK-23` — Sync reviewed upstream revision `79b6a1f9` and refresh container documentation
  (`23-upstream-sync-79b6a1f9/`)
