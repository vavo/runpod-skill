# Runpod Codex Skill
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-vavo-5F7FFF?style=for-the-badge&logo=buy-me-a-coffee&logoColor=white)](https://www.buymeacoffee.com/vavo) [![Sponsor on GitHub](https://img.shields.io/badge/Sponsor%20on-GitHub-24292F?style=for-the-badge&logo=github)](https://github.com/sponsors/vavo) [![Support on Patreon](https://img.shields.io/badge/Support%20on-Patreon-FF424D?style=for-the-badge&logo=patreon&logoColor=white)](https://www.patreon.com/vavo)

Use `$runpod` in Codex to choose a GPU, build a worker, debug a Pod or trace a bill back to the endpoint that ran up the tab.

The skill bundles all **18 [official Runpod skills](https://github.com/runpod/runpod-plugins-official/tree/0758cda39a2e5e9bdb5a6fe438433bcfc8c15e37/plugins/runpod/skills)** from v2.6.1, **27 worked examples** and **6 Python tools**. Codex opens the [relevant guide](runpod/references/official.md) for each task.

## What you can ask Codex to do

| Task | Example prompt |
| --- | --- |
| Size a deployment | `$runpod estimate VRAM for this model at 32k context and compare available GPUs by hourly price` |
| Diagnose a Pod | `$runpod find out why my Pod returns 502 after a restart. Check the logs and exposed ports first` |
| Debug Serverless | `$runpod check whether jobs are stuck because of capacity, scaling limits or a crashing worker` |
| Build a template | `$runpod package this repo as a queue worker with a Dockerfile and a local smoke test` |
| Check vLLM | `$runpod review this vLLM config for model compatibility and KV cache headroom` |
| Repair a ComfyUI workflow | `$runpod recover the workflow from this PNG and write a copy with verified model links` |
| Plan a migration | `$runpod inventory this Modal project and flag any legacy Runpod API calls before editing` |
| Audit spending | `$runpod break down last week's Serverless charges by endpoint and flag idle workers` |

The skill also covers Public Endpoints, Batch Inference, model caching, SSH, network and global volumes, `runpodctl`, MCP, the Python SDK, `rp flash` and legacy Flash projects.

## Start Here

Use `$runpod` in a Codex chat. Run the installation commands below in a terminal.

### 1. Download the skill

For a fresh install, clone the repository.

```bash
git clone https://github.com/vavo/runpod-skill.git
cd runpod-skill
```

If you already have a checkout, run `git pull --ff-only` from its root. Repeat step 2 after each update so Codex gets the new guides and tools.

### 2. Install it for Codex

Copy the whole `runpod/` directory, including `assets/runpod-official.zip`.

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills/runpod"
rsync -a --exclude '__pycache__/' runpod/ "${CODEX_HOME:-$HOME/.codex}/skills/runpod/"
```

You can inspect local code and repair workflows offline with Python 3. Installation leaves your MCP configuration and credentials alone.

### 3. Use it in Codex

Open your project in a new Codex chat and try a local review.

```text
$runpod review this project's Dockerfile and handler. Show me what to test before deploying.
```

For account data such as worker logs or billing, use a connected Runpod MCP server or an authenticated CLI or API. For billable work, Codex should show the resource plan, expected cost and cleanup steps before provisioning.

## Repository Layout

```text
runpod/
├── SKILL.md
├── agents/openai.yaml
├── assets/runpod-official.zip
├── references/
│   ├── api-v2.md
│   ├── doc-map.md
│   ├── flash.md
│   ├── graphql.md
│   ├── official.md
│   ├── pods-cli-api.md
│   ├── public-endpoints.md
│   ├── runpodctl.md
│   ├── sdk.md
│   └── serverless.md
└── scripts/
    └── runpod_docs.py
```

## Docs-First Workflow

Use the helper from the repository root to check current API fields, CLI flags and model parameters against Runpod's documentation.

```bash
python3 runpod/scripts/runpod_docs.py search serverless handler
python3 runpod/scripts/runpod_docs.py search public endpoints models
python3 runpod/scripts/runpod_docs.py page flash/create-endpoints
python3 runpod/scripts/runpod_docs.py openapi --output /tmp/runpod-openapi.json
# Use --version v1 for the legacy REST schema.
```

## Official Runpod tools

To run the tools directly, open a terminal in the project you want to inspect. The `official` command checks the bundled archive's SHA-256 digest and prints the path to a fresh temporary directory. Reuse `$guides` for the rest of that shell session.

```bash
skill="${CODEX_HOME:-$HOME/.codex}/skills/runpod"
guides=$(python3 "$skill/scripts/runpod_docs.py" official) &&
python3 -B "$guides/runpod-cloud-migrate/scripts/scan_cloud_usage.py" . &&
python3 -B "$guides/runpod-migrate/scripts/rp_api_inventory.py" . --scope all
```

Use both scans if your project already calls Runpod. For example, an older Modal project might still reference retired REST v1 Pod URLs alongside current Serverless job URLs. The API inventory separates those calls so you can migrate the Pod code and leave the job URLs alone.

| Tool | What it does |
| --- | --- |
| `scan_cloud_usage.py` | Finds provider SDKs, API calls and infrastructure configuration in local files |
| `rp_api_inventory.py` | Groups Runpod calls by API generation and flags legacy integrations |
| `extract_png_workflow.py` | Reads workflow or prompt JSON embedded in a ComfyUI output PNG |
| `inventory_workflow_models.py` | Lists model references in a UI workflow or API prompt |
| `apply_model_metadata.py` | Writes a new UI workflow from a reviewed model manifest and preserves the original |
| `test_endpoint.py` | Sends live requests to an OpenAI-compatible vLLM server to check chat, streaming and optional features |

The first five tools run locally. The vLLM tester requires the OpenAI Python package and can incur inference charges. Keep any files you want to save outside the temporary directory.

### Updating the bundled version

The [update workflow](.github/workflows/update-official.yml) checks Runpod's latest stable GitHub release daily at 06:17 UTC. You can also start it under **Actions → Check official Runpod skills → Run workflow** on `main`.

Each newer version gets one pull request with links to the release and the upstream diff. Closing a PR skips that version. Review and merge stay manual. After merging, repeat the [install step](#2-install-it-for-codex) to update your local copy.

The archive was built in the upstream repository at commit `0758cda39a2e5e9bdb5a6fe438433bcfc8c15e37` with `git archive --format=zip HEAD LICENSE plugins/runpod/skills > runpod-official.zip`. To prepare a newer release locally, run `python3 scripts/update_official.py vX.Y.Z` with its stable tag. The updater verifies the version, rebuilds the archive, updates its SHA-256 digest and refreshes the version and counts in the docs. It skips older or matching versions.

Review the upstream comparison before running the new scripts. If Runpod adds or removes skills, update the [workflow guide](runpod/references/official.md) to match. CI checks the guide against the archive.

## Validate

From the repository root, run `python3 scripts/test_official.py` to verify the guide index, check each tool with `--help` and run the bundled tests offline.

For the metadata checks, use your local Codex skill-creator installation and the repository validator.

```bash
uv run --with pyyaml python "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" runpod
uv run --with pyyaml python scripts/validate_repo.py
```

## 📜 License
The original Codex skill uses the [MIT License](LICENSE). The unmodified Runpod skills in `runpod/assets/runpod-official.zip` are distributed under Apache-2.0 with their license inside the archive.

Made with ❤️ and way too much coffee by vavo
