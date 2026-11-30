"""Read the discovery metadata used by the catalog and its validator."""

import argparse
import re
import sys
from pathlib import Path

import yaml

from yaml_keys import UniqueKeyLoader


def read_description(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines[:1] != ["---"] or "---" not in lines[1:]:
        raise ValueError("expected a YAML frontmatter block delimited by ---")
    header = "\n".join(lines[1:lines.index("---", 1)])
    fields = yaml.load(header, Loader=UniqueKeyLoader)
    if not isinstance(fields, dict):
        raise ValueError("frontmatter must be a YAML mapping")
    name = fields.get("name")
    if (
        not isinstance(name, str)
        or name != path.parent.name
        or len(name) > 64
        or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
    ):
        raise ValueError("name must match the folder and use lowercase letters, digits or single hyphens (1–64 characters)")
    description = fields.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("description must contain 1–1024 characters of text")
    return description


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["validate", "description"])
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    paths = [args.path]
    if args.operation == "validate":
        paths = [
            package / "SKILL.md"
            for category in ("skills", "clawdbot", "codex", "prompts")
            for package in sorted((args.path / category).iterdir())
            if package.is_dir() and not package.name.startswith(".")
        ]
    errors = 0
    for path in paths:
        try:
            description = read_description(path)
            if args.operation == "description":
                print(" ".join(description.split()).replace("|", "&#124;"))
        except (OSError, ValueError, yaml.YAMLError, TypeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            errors += 1
    if args.operation == "validate":
        print(f"Validated discovery metadata for {len(paths)} packages ({errors} errors)")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
