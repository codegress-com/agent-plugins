"""Generate and validate the marketplace files consumed by agent clients."""

import argparse
import json
import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE = "codegress-agent-plugins"
DESCRIPTION = "Reusable plugins and agent skills from Codegress."
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PLUGIN_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION = re.compile(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}")


def validate_skills(folder, seen):
    skills = folder / "skills"
    if skills.is_symlink() or not skills.is_dir():
        raise ValueError(f"{folder.relative_to(ROOT)} requires a skills directory")

    skill_files = sorted(skills.glob("*/SKILL.md"))
    if not skill_files:
        raise ValueError(f"{skills.relative_to(ROOT)} must contain at least one skill")

    for file in skill_files:
        path = file.relative_to(ROOT)
        name = file.parent.name
        if file.is_symlink() or file.parent.is_symlink() or not file.is_file():
            raise ValueError(f"{path} must be a regular file in the plugin")
        if not PLUGIN_ID.fullmatch(name) or len(name) > 64:
            raise ValueError(f"{path} has an invalid skill directory name")
        if name in seen:
            raise ValueError(f"{path} duplicates the skill name used by {seen[name]}")

        parts = re.fullmatch(r"---\n(.*?)\n---\n(.*)", file.read_text(encoding="utf-8"), re.DOTALL)
        if not parts or not parts[2].strip():
            raise ValueError(f"{path} needs YAML frontmatter and instructions")
        try:
            metadata = yaml.safe_load(parts[1])
        except yaml.YAMLError as exc:
            raise ValueError(f"{path} has invalid YAML frontmatter: {exc}") from exc
        if not isinstance(metadata, dict) or metadata.get("name") != name:
            raise ValueError(f"{path} must declare name: {name}")
        description = metadata.get("description")
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            raise ValueError(f"{path} needs a description of 1–1024 characters")
        seen[name] = path


def load_plugins():
    seen_skills = {}
    for folder in sorted((ROOT / "plugins").iterdir()):
        if not folder.is_dir() and not folder.is_symlink():
            continue
        file = folder / "plugin.json"
        path = file.relative_to(ROOT)
        if folder.is_symlink() or file.is_symlink() or not file.is_file():
            raise ValueError(f"{path} must be a regular file in the plugin")
        try:
            plugin = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path} has invalid JSON: {exc}") from exc
        if not isinstance(plugin, dict) or plugin.get("$schema") != SCHEMA:
            raise ValueError(f"{path} must declare the Agent Plugins 1.0.0 schema")
        if not PLUGIN_ID.fullmatch(folder.name) or plugin.get("name") != folder.name:
            raise ValueError(f"{path} must have a kebab-case name matching its directory")
        version = plugin.get("version")
        if not isinstance(version, str) or not VERSION.fullmatch(version):
            raise ValueError(f"{path} requires a stable major.minor.patch version")
        for field in ("description", "repository", "license"):
            value = plugin.get(field)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{path} requires a non-empty {field}")
        author = plugin.get("author")
        if not isinstance(author, dict) or not isinstance(author.get("name"), str) or not author["name"].strip():
            raise ValueError(f"{path} requires author.name")
        keywords = plugin.get("keywords")
        if not isinstance(keywords, list) or not keywords or any(
            not isinstance(word, str) or not word.strip() for word in keywords
        ):
            raise ValueError(f"{path} requires non-empty activation keywords for Kiro")
        validate_skills(folder, seen_skills)
        yield folder.relative_to(ROOT), plugin


def render_files(plugins):
    codex = {
        "name": MARKETPLACE,
        "interface": {"displayName": "Codegress Agent Plugins"},
        "plugins": [],
    }
    claude = {"name": MARKETPLACE, "owner": {"name": "Codegress"},
              "metadata": {"description": DESCRIPTION}, "plugins": []}
    cursor = {**claude, "plugins": []}
    for path, plugin in plugins:
        name = plugin["name"]
        source = f"./{path.as_posix()}"
        identity = {field: plugin[field] for field in ("name", "version", "description")}
        legacy = {**identity, "author": plugin["author"], "repository": plugin["repository"],
                  "license": plugin["license"], "keywords": plugin["keywords"]}
        codex["plugins"].append({
            "name": name,
            "source": {"source": "local", "path": source},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
        })
        claude["plugins"].append({**identity, "source": source})
        cursor["plugins"].append({"name": name, "source": source, "description": plugin["description"]})

        display_name = name.replace("-", " ").title()
        yield path / ".codex-plugin/plugin.json", {
            **legacy, "skills": "./skills/", "interface": {"displayName": display_name},
        }
        yield path / ".claude-plugin/plugin.json", legacy
        yield path / ".cursor-plugin/plugin.json", {**legacy, "displayName": display_name}
        yield path / "gemini-extension.json", identity

    yield Path(".agents/plugins/marketplace.json"), codex
    yield Path(".claude-plugin/marketplace.json"), claude
    yield Path(".cursor-plugin/marketplace.json"), cursor


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate catalogs and compatibility manifests")
    args = parser.parse_args()
    try:
        plugins = list(load_plugins())
        mismatches = []
        for relative_path, data in render_files(plugins):
            file = ROOT / relative_path
            if any(path.is_symlink() for path in (file, *file.parents) if path != ROOT and ROOT in path.parents):
                raise ValueError(f"{relative_path} must stay inside the repository without symlinks")
            contents = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
            if file.is_file() and file.read_bytes() == contents.encode("utf-8"):
                continue
            if args.write:
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(contents.encode("utf-8"))
            else:
                mismatches.append(relative_path.as_posix())
        if mismatches:
            raise ValueError("Missing or stale generated files. Run make generate:\n  " + "\n  ".join(mismatches))
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    print(f"Marketplace {'generated' if args.write else 'verified'} for {len(plugins)} plugin(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
