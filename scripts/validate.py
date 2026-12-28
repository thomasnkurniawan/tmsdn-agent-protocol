#!/usr/bin/env python3
"""Validate this package's restricted frontmatter and bundled references."""
import json
import re
import sys
from pathlib import Path


def validate(root):
    root = Path(root).resolve()
    errors = []
    skill_files = sorted((root / "skills").glob("*/SKILL.md"))
    if not skill_files:
        errors.append("No skill entrypoints found")
    for path in skill_files:
        text = path.read_text()
        header = re.match(r"\A---\nname: ([a-z0-9]+(?:-[a-z0-9]+)*)\ndescription: (.+)\n---\n", text)
        if not header:
            errors.append(f"{path.relative_to(root)}: invalid package frontmatter")
            continue
        name, encoded_description = header.groups()
        if name != path.parent.name or len(name) > 64:
            errors.append(f"{path.relative_to(root)}: invalid name")
        try:
            description = json.loads(encoded_description)
            if not isinstance(description, str) or not description.strip() or len(description) > 1024:
                raise ValueError("description must be a nonempty string <= 1024 characters")
        except (ValueError, TypeError) as exc:
            errors.append(f"{path.relative_to(root)}: {exc}")

    discovery = root / ".agents" / "skills"
    expected = {p.parent.name for p in skill_files}
    if not discovery.is_dir():
        errors.append("No repository skill discovery directory")
    else:
        entries = {p.name: p for p in discovery.iterdir()}
        if set(entries) != expected:
            errors.append("Repository discovery entries do not match canonical skills")
        for name in expected & set(entries):
            entry = entries[name]
            canonical = root / "skills" / name
            relative = f"../../skills/{name}"
            if entry.is_symlink():
                if entry.readlink().as_posix() != relative or entry.resolve() != canonical.resolve():
                    errors.append(f"Invalid repository discovery link: {name}")
            elif entry.is_file() and entry.read_text().strip() == relative:
                print(f"NOTE: Git symlink checkout disabled for {name}; use installer --copy")
            else:
                errors.append(f"Invalid repository discovery entry: {name}")

    files = sorted(p for p in root.rglob("*") if p.is_file())
    for path in files:
        if not path.resolve().is_relative_to(root):
            errors.append(f"{path.relative_to(root)}: file escapes package")
            continue
        if path.suffix != ".md":
            continue
        text = path.read_text()
        if re.search(r"/Users/|/home/|customfield_\d+|\.atlassian\.net|BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY", text):
            errors.append(f"{path.relative_to(root)}: machine/tenant/credential marker")
        for target in re.findall(r"\[[^\]]*\]\(([^)\s]+)\)", text):
            if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
                continue
            destination = (path.parent / target.split("#", 1)[0]).resolve()
            if not destination.is_relative_to(root):
                errors.append(f"{path.relative_to(root)}: link escapes package: {target}")
            elif not destination.exists():
                errors.append(f"{path.relative_to(root)}: missing link: {target}")
    return errors, len(skill_files), len(files)


if __name__ == "__main__":
    target_root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors, skills, files = validate(target_root)
    for error in errors:
        print("FAIL:", error)
    if errors:
        raise SystemExit(1)
    print(f"PASS: {skills} skills; {files} files; frontmatter, bundled links, and portability markers checked")
