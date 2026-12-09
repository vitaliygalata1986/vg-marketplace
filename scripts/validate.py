#!/usr/bin/env python3
"""Validate local marketplace files, skill metadata and Markdown links."""

import json
from functools import lru_cache
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
LOCAL_LINK = re.compile(r"\]\((?:<([^>]+)>|([^\s()]+))(?:\s+\"[^\"]*\")?\)")
REFERENCE_LINK = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))", re.MULTILINE)
FENCED_CODE = re.compile(r"^ *(`{3,}|~{3,})[^\n]*\n.*?^ *\1[ \t]*$", re.MULTILINE | re.DOTALL)


class ValidationError(ValueError):
    """A package field or referenced file is invalid."""


def require(condition, message):
    if not condition:
        raise ValidationError(message)


def read_json(path):
    def unique_keys(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), f"{path}: duplicate JSON keys")
        return result

    return json.loads(path.read_text(), object_pairs_hook=unique_keys)


def relative_path(root, path):
    require(isinstance(path, str) and path.startswith("./"), f"Expected a ./ path in {root}: {path!r}")
    resolved = (root / path).resolve()
    require(resolved.is_relative_to(root), f"Path escapes {root}: {path!r}")
    return resolved


def read_frontmatter(path):
    lines = path.read_text().splitlines()
    require(lines and lines[0] == "---" and "---" in lines[1:], f"{path}: YAML frontmatter required")
    end = lines.index("---", 1)
    source = "\n".join(lines[1:end])
    node = yaml.compose(source, Loader=yaml.SafeLoader)
    require(isinstance(node, yaml.MappingNode), f"{path}: frontmatter must be a mapping")
    keys = [key.value for key, _ in node.value]
    require(len(keys) == len(set(keys)), f"{path}: duplicate YAML keys")
    fields = yaml.safe_load(source)
    require(any(line.strip() for line in lines[end + 1:]), f"{path}: missing instructions")
    return fields


def check_skills(directory):
    require(directory.is_dir(), f"Missing skills directory: {directory}")
    skills = sorted(directory.iterdir())
    names = set()
    for skill in skills:
        path = skill / "SKILL.md"
        require(skill.is_dir() and path.is_file(), f"Missing skill entrypoint: {path}")
        name = skill.name
        require(NAME.fullmatch(name) and len(name) <= 64 and name not in names, f"{path}: invalid skill name")
        fields = read_frontmatter(path)
        require(fields.get("name") == name, f"{path}: name must match its directory")
        description = fields.get("description")
        require(isinstance(description, str) and 0 < len(description.strip()) <= 1024,
                f"{path}: description must contain 1–1024 characters")
        if "license" in fields:
            require(any((skill / filename).is_file() for filename in ("LICENSE", "LICENSE.txt")),
                    f"{path}: declared license needs a bundled notice")
        metadata = skill / "agents" / "openai.yaml"
        if metadata.is_file():
            data = yaml.safe_load(metadata.read_text())
            require(isinstance(data, dict) and isinstance(data.get("interface"), dict),
                    f"{metadata}: expected interface metadata")
        names.add(name)
    require(names, f"No skills in {directory}")
    return names


def check_marketplace():
    catalog = read_json(ROOT / ".agents" / "plugins" / "marketplace.json")
    require(NAME.fullmatch(catalog["name"]), "Invalid marketplace name")
    require(catalog["interface"]["displayName"], "Missing marketplace display name")
    seen = set()
    directories = []
    for entry in catalog["plugins"]:
        name = entry["name"]
        require(NAME.fullmatch(name) and name not in seen, f"Invalid or duplicate plugin: {name}")
        source = entry["source"]
        require(source["source"] == "local", f"{name}: expected local plugin source")
        plugin = relative_path(ROOT, source["path"])
        manifest = read_json(plugin / ".codex-plugin" / "plugin.json")
        require(manifest["name"] == name == plugin.name, f"{name}: catalog, manifest and path disagree")
        require(re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.+-]+)?", manifest["version"]),
                f"{name}: invalid version")
        require(manifest["description"] and manifest["author"]["name"], f"{name}: missing publisher metadata")
        require(entry["category"] == manifest["interface"]["category"], f"{name}: category mismatch")
        require(bool(manifest["interface"]["displayName"]), f"{name}: display name required")
        policy = entry["policy"]
        require(policy["installation"] in {"AVAILABLE", "NOT_AVAILABLE", "INSTALLED_BY_DEFAULT"},
                f"{name}: invalid installation policy")
        require(policy["authentication"] in {"ON_INSTALL", "ON_USE"}, f"{name}: invalid authentication policy")
        skills = relative_path(plugin, manifest["skills"])
        names = check_skills(skills)
        catalog_text = (ROOT / "SKILLS.md").read_text()
        readme = (ROOT / "README.md").read_text()
        for skill in names:
            link = (skills / skill / "SKILL.md").relative_to(ROOT).as_posix()
            require(f"]({link})" in catalog_text and f"]({link})" in readme, f"{skill}: missing catalog or README link")
        seen.add(name)
        directories.append(plugin)
        print(f"{name}@{catalog['name']} {manifest['version']}: {len(names)} skills")
    require(seen, "Marketplace has no plugins")
    return directories


def check_local_links(paths):
    missing = []
    count = 0
    for path in sorted(paths):
        prose = FENCED_CODE.sub("", path.read_text())
        for pattern in (LOCAL_LINK, REFERENCE_LINK):
            for plain, unwrapped in pattern.findall(prose):
                link = plain or unwrapped
                url = urlsplit(link)
                if url.scheme or url.netloc or not (url.path or url.fragment):
                    continue
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
                count += 1
                if not target.is_relative_to(ROOT) or not target.exists():
                    missing.append(f"{path.relative_to(ROOT)} -> {link}")
                elif url.fragment and target.suffix == ".md" and unquote(url.fragment) not in heading_ids(target):
                    missing.append(f"{path.relative_to(ROOT)} -> {link} (missing heading)")
    require(not missing, "Invalid local Markdown links:\n" + "\n".join(missing))
    print(f"Verified {count} local Markdown links")


@lru_cache(maxsize=None)
def heading_ids(path):
    content = FENCED_CODE.sub("", path.read_text())
    ids = set(re.findall(r'<a\s+(?:id|name)="([^"]+)"', content))
    for title in re.findall(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", content, re.MULTILINE):
        title = LOCAL_LINK.sub("", title)
        slug = re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-")
        candidate = slug
        number = 1
        while candidate in ids:
            candidate = f"{slug}-{number}"
            number += 1
        ids.add(candidate)
    return ids


def main():
    try:
        plugins = check_marketplace()
        paths = set(ROOT.glob("*.md"))
        for plugin in plugins:
            paths.update(plugin.rglob("*.md"))
        check_local_links(paths)
    except (OSError, TypeError, KeyError, ValueError, yaml.YAMLError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
