#!/usr/bin/env python3
"""Refresh the bundled skills from a stable Runpod release without running upstream code."""

import argparse
import hashlib
import io
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = "https://github.com/runpod/runpod-plugins-official.git"
SKILLS = "plugins/runpod/skills"


def version(tag):
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError(f"Expected a stable Runpod tag, got {tag!r}")
    return tuple(map(int, tag[1:].split(".")))


def bundle_info(data):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        commit = archive.comment.decode("ascii")
        names = archive.namelist()
        if not re.fullmatch("[0-9a-f]{40}", commit) or "LICENSE" not in names:
            raise ValueError("Missing upstream commit or license")
        router = archive.read(f"{SKILLS}/runpod/SKILL.md").decode()
        match = re.search(r'^  version: "([0-9.]+)"', router, re.MULTILINE)
        if not match:
            raise ValueError("Missing Runpod skill version")
        tag = "v" + match[1]
        skills = {Path(n).parent.name for n in names if re.fullmatch(rf"{SKILLS}/[^/]+/SKILL\.md", n)}
        examples = sum(n.endswith("/skill.json") for n in names)
        tools = sum("/scripts/" in n and n.endswith(".py") for n in names)
    return tag, commit, skills, examples, tools


def fetch(tag):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(
            ["git", "clone", "--quiet", "--depth", "1", "--no-checkout", "--branch", tag, UPSTREAM, tmp],
            check=True,
        )
        return subprocess.check_output(
            ["git", "archive", "--format=zip", f"refs/tags/{tag}", "LICENSE", SKILLS], cwd=tmp,
        )


def update(tag):
    bundle = ROOT / "runpod/assets/runpod-official.zip"
    old = bundle.read_bytes()
    current, base, skills, examples, tools = bundle_info(old)
    if version(tag) <= version(current):
        print(f"Bundled {current}, latest {tag}. No update needed.")
        return

    data = fetch(tag)
    actual, head, new_skills, new_examples, new_tools = bundle_info(data)
    if actual != tag:
        raise ValueError(f"Release {tag} contains skills for {actual}")

    changes = {
        "runpod/scripts/runpod_docs.py": {
            hashlib.sha256(old).hexdigest(): hashlib.sha256(data).hexdigest(),
        },
        "runpod/references/official.md": {
            f"Runpod {current[1:]} skills": f"Runpod {tag[1:]} skills",
        },
        "README.md": {
            base: head,
            f"from {current},": f"from {tag},",
            f"**{len(skills)} [official": f"**{len(new_skills)} [official",
            f"**{examples} worked examples": f"**{new_examples} worked examples",
            f"**{tools} Python tools": f"**{new_tools} Python tools",
        },
    }
    edits = {}
    for name, replacements in changes.items():
        path = ROOT / name
        text = path.read_text(encoding="utf-8")
        for before, after in replacements.items():
            if before not in text:
                raise ValueError(f"Expected {before!r} in {name}")
            text = text.replace(before, after)
        edits[path] = text

    bundle.write_bytes(data)
    for path, text in edits.items():
        path.write_text(text, encoding="utf-8")
    print(f"Updated the Runpod bundle from {current} to {tag}.")
    print(f"\n[Review upstream changes](https://github.com/runpod/runpod-plugins-official/compare/{base}...{head})")
    if skills != new_skills:
        print("\nCheck the workflow guide for added or removed skills.", sorted(skills ^ new_skills))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", help="Stable release tag, e.g. v2.6.1")
    update(parser.parse_args().tag)
