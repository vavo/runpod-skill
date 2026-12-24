# Changelog

## 2026-12-24

- Added a daily GitHub Actions check and manual trigger for stable Runpod skill releases. Each new version gets one reviewable PR with the bundle, checksum and documentation updates.
- Added `scripts/update_official.py` to prepare the same update locally from a stable release tag.

## 2026-12-23

### Added

- Bundled all 18 official Runpod skills from v2.6.1 and 27 worked examples behind the existing `$runpod` command. See the [workflow guide](runpod/references/official.md) for the full list.
- Added workflows for GPU sizing and availability, Pod diagnostics, Serverless scaling, cost audits, template authoring and vLLM serving.
- Included two local migration scanners, three ComfyUI workflow tools and a live vLLM endpoint tester.
- Added `runpod_docs.py official` to verify and unpack the bundled guides and tools offline.
- Added CI checks for guide coverage, all six tool entry points and 101 upstream tests.

### Changed

- Updated MCP setup guidance for hosted OAuth and documented the current Python SDK and `rp flash` workflows.
- Documented how to upgrade an existing installation and run both migration scans from a project directory.

To upgrade, pull the latest changes and repeat the [installation step](README.md#2-install-it-for-codex) to copy the bundled archive into Codex. Existing MCP settings stay in place.

## 2026-11-22

- Rewrote the README installation and first-use instructions for beginners.
- Corrected template-dependent `runpodctl` availability, current Pod-log guidance, Flash status, and legacy API labels.
- Added generally available Batch Inference guidance for Serverless workloads.
- Updated API v2 guidance for the retired v1 API and upcoming GraphQL retirement.
- Added current Terraform provider 2.0 references and expanded v2 resource coverage.

## 2026-10-29

- Added current Runpod SDK beta routing and Flash migration guidance.
- Marked standalone Flash as legacy after its October 29, 2026 deprecation date.
- Added current credentials, API v2 rate-limit, global-volume, and SDK documentation links.
- Restored portable `${CODEX_HOME:-$HOME/.codex}` paths in the skill helper examples.

## 2026-09-25

- Refreshed Runpod API v2 guidance and added the v1 migration deadline and response-shape notes.
- Added current API v2 coverage for Clusters, account resources, Serverless builds, ECR delegations, and public templates.
- Updated Public Endpoints, Instant Clusters, and Agent setup documentation links.
- Made the bundled docs helper examples portable across Codex installations.
