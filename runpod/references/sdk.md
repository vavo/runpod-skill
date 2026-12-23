# Runpod SDK Reference

Use this for the Runpod Python SDK, remote functions, app deployment, SDK endpoints, the `rp` CLI, runtime behavior, and migration from standalone Flash.

## Official sources

- Overview: `https://docs.runpod.io/sdk/overview`
- Quickstart: `https://docs.runpod.io/sdk/quickstart`
- CLI reference: `https://docs.runpod.io/sdk/cli`
- Runtime: `https://docs.runpod.io/sdk/runtime`
- Flash migration: `https://docs.runpod.io/sdk/migrate-from-flash`

## Routing

- Use the Runpod SDK for new local-code GPU applications and remote functions.
- Treat `runpod-flash` as legacy: the standalone Flash package stops receiving fixes and updates after October 29, 2026.
- Read the migration guide before translating `runpod_flash`, `Endpoint`, `GpuType`, or Flash CLI code.
- Check the installed `runpod` version and `rp flash --help`. For `runpod.App`, choose `@app.queue` for queued jobs, `@app.api` for HTTP routes or `@app.task` for tasks. The bundled `runpod-flash` guide in `official.md` includes runnable examples for each pattern.
- Treat `rp flash dev` as remote compute. Inspect the code, credentials and potential charges before running it. Keep a local unit test independent of deployment.
