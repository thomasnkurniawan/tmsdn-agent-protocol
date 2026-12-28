#!/usr/bin/env python3
"""Install this checkout's skills for use in other Codex projects."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
BEGIN = "<!-- BEGIN TMSDN AGENT PROTOCOL -->"
END = "<!-- END TMSDN AGENT PROTOCOL -->"


def fingerprint(folder):
    digest = hashlib.sha256()
    for file in sorted(folder.rglob("*")):
        if file.is_symlink():
            raise ValueError(f"Unexpected link: {file}")
        if file.is_file():
            digest.update(file.relative_to(folder).as_posix().encode())
            digest.update(b"\0")
            digest.update(hashlib.sha256(file.read_bytes()).digest())
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--copy", action="store_true",
                        help="Copy instead of linking (e.g. Windows without symlink support)")
    parser.add_argument("--with-instructions", action="store_true",
                        help="Merge managed working agreements into the Codex profile")
    args = parser.parse_args()
    home = Path.home()
    dest = home / ".agents" / "skills"
    codex_home = Path(os.environ.get("CODEX_HOME", str(home / ".codex")))
    legacy = codex_home / "skills"
    manifest_path = dest.parent / "tmsdn-install.json"
    sources = sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file())
    if not sources:
        raise ValueError("No source skills found")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    if not isinstance(manifest, dict):
        raise ValueError("Invalid install manifest")
    actions = []
    conflicts = []
    for src in sources:
        path = dest / src.name
        older = legacy / src.name
        if older != path and (older.exists() or older.is_symlink()):
            conflicts.append(f"Existing legacy skill {older}; move it out of discovery before installing.")
            continue
        if path.is_symlink():
            if path.resolve() == src.resolve():
                continue
            conflicts.append(f"Existing link {path}; not replacing it.")
        elif path.exists():
            if not path.is_dir():
                conflicts.append(f"Existing file {path}; not replacing it.")
                continue
            current = fingerprint(path)
            desired = fingerprint(src)
            if current == desired:
                continue
            if args.copy and manifest.get(src.name) == current:
                actions.append(("update", src, path))
            else:
                conflicts.append(f"Existing different skill {path}; back it up and move it first.")
        else:
            actions.append(("copy" if args.copy else "link", src, path))
    config = codex_home / "AGENTS.md"
    new_config = None
    original = ""
    if args.with_instructions:
        if config.is_symlink():
            raise ValueError(f"Not editing linked profile instructions: {config}")
        original = config.read_text(encoding="utf-8") if config.exists() else ""
        block = BEGIN + "\n" + (ROOT / "adapters" / "codex" / "AGENTS.md").read_text(encoding="utf-8").strip() + "\n" + END
        if BEGIN in original or END in original:
            if original.count(BEGIN) != 1 or original.count(END) != 1 or original.index(BEGIN) > original.index(END):
                conflicts.append("Existing managed AGENTS.md markers are malformed; not editing.")
            else:
                start, stop = original.index(BEGIN), original.index(END) + len(END)
                new_config = original[:start] + block + original[stop:]
        else:
            template = (ROOT / "adapters" / "codex" / "AGENTS.md").read_text(encoding="utf-8").strip()
            new_config = original if template in original else (original.rstrip() + "\n\n" if original.strip() else "") + block + "\n"
    if conflicts:
        for conflict in conflicts:
            print("CONFLICT:", conflict, file=sys.stderr)
        return 1
    dest.mkdir(parents=True, exist_ok=True)
    for action, src, path in actions:
        if action == "link":
            try:
                path.symlink_to(src, target_is_directory=True)
            except OSError as exc:
                raise ValueError(f"Could not link {path}. Rerun with --copy. {exc}") from exc
        elif action == "copy":
            shutil.copytree(src, path)
            manifest[src.name] = fingerprint(src)
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        else:
            # Only replace a previously managed, unchanged copy. Prepare replacement first.
            import tempfile
            with tempfile.TemporaryDirectory(prefix="tmsdn-update-", dir=dest.parent) as temp:
                staged = Path(temp) / "new"
                backup = Path(temp) / "old"
                shutil.copytree(src, staged)
                path.rename(backup)
                try:
                    staged.rename(path)
                except OSError:
                    backup.rename(path)
                    raise
            manifest[src.name] = fingerprint(src)
            manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"{action}: {src.name}")
    for src in sources:
        if fingerprint(dest / src.name) != fingerprint(src):
            raise ValueError(f"Installed content mismatch: {src.name}")
    if new_config is not None and new_config != original:
        codex_home.mkdir(parents=True, exist_ok=True)
        if config.exists():
            import tempfile
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", prefix="AGENTS.md.tmsdn-backup-", dir=codex_home, delete=False) as backup:
                backup.write(original)
            print(f"Backed up existing instructions: {backup.name}")
        config.write_text(new_config, encoding="utf-8")
    print(f"PASS: {len(sources)} skills verified in {dest}. Start a fresh Codex session.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
