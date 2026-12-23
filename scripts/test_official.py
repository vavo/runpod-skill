#!/usr/bin/env python3
"""Exercise the offline helper from outside the skill and run Runpod's test suites."""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path


SKILL = Path(__file__).resolve().parents[1] / "runpod"


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="runpod test ") as tmp:
        output = subprocess.check_output(
            [sys.executable, SKILL / "scripts/runpod_docs.py", "official"],
            cwd=tmp, env={**os.environ, "TMPDIR": tmp}, text=True,
        )
        guides = Path(output.strip())
        if not guides.resolve().is_relative_to(Path(tmp).resolve()):
            raise SystemExit("Expected extraction in the private temporary directory")

        index = (SKILL / "references/official.md").read_text(encoding="utf-8")
        routes = set(re.findall(r"^\| `([^`]+)` \|", index, re.MULTILINE))
        bundled = {path.parent.name for path in guides.glob("*/SKILL.md")}
        if not bundled or routes != bundled:
            raise SystemExit(f"Official route mismatch: {routes ^ bundled}")

        for script in sorted(guides.glob("*/scripts/*.py")):
            subprocess.run(
                [sys.executable, "-B", script, "--help"],
                cwd=tmp, stdout=subprocess.DEVNULL, check=True,
            )

        for tests in sorted(guides.glob("*/tests")):
            print(f"Testing {tests.parent.name}", flush=True)
            subprocess.run(
                [sys.executable, "-B", "-m", "unittest", "discover", "-s", tests, "-q"],
                cwd=tmp, check=True,
            )


if __name__ == "__main__":
    main()
