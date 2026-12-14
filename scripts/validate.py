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

WEB = "vg-web-toolkit"
WORDPRESS = "vg-wordpress-toolkit"
EXPECTED = {WEB: ("VG Web Toolkit", 23), WORDPRESS: ("VG WordPress Toolkit", 19)}
CATALOGS = ("SKILLS.md", "SKILLS.uk.md")
READMES = ("README.md", "README.uk.md")
SECRET = re.compile(
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
    r"\b(?:gh[pousr]_[\w]{30,}|github_pat_[\w]{50,}|AKIA[A-Z0-9]{16}|sk-(?:proj-)?[\w-]{32,})\b|"
    r"""(?i:\b(?:DB_PASSWORD|AUTH_KEY|SECURE_AUTH_SALT|api[_-]?key|access_token)['"]?\s*[,=:]\s*['"][^'"\s]{12,}['"])"""
)
UNSAFE_DEFAULT = re.compile(
    r"(?im)^\s*(?:[-*]\s+|\d+\.\s+)?(?:npm (?:install -g|-g install)|npx .+@latest|"
    r"wp (?:db (?:reset|drop)|plugin install)|wp-env (?:destroy|reset)|git push)\b|"
    r"node\s+skills/|(?:/home/[^/]+/\.codex/)|(?:always|must) (?:install|load) vg-web-toolkit",
    re.I,
)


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



def check_translations():
    for original, translation in (READMES, CATALOGS):
        primary, secondary = [(ROOT / f).read_text() for f in (original, translation)]
        switch = f"[English]({original}) | [Українська]({translation})"
        for page in (primary, secondary):
            require(page.startswith(switch + "\n"), f"Invalid language selector for {original}")

        def links(page):
            return sorted((a or b).replace(".uk.md", ".md") for a, b in LOCAL_LINK.findall(page))

        require(primary != secondary and links(primary) == links(secondary),
                f"Translation link mismatch in {translation}")
        def examples(page):
            return [block.group() for block in FENCED_CODE.finditer(page)]

        require(examples(primary) == examples(secondary), f"Different examples in {translation}")
    require({f.name for f in ROOT.glob("*.uk.md")} == {READMES[1], CATALOGS[1]},
            "Only README and SKILLS have Ukrainian translations")


def check_wordpress_rows(name, docs):
    link = f"[{name}](plugins/{WORDPRESS}/skills/{name}/SKILL.md)"
    for readme, catalog in zip(READMES, CATALOGS):
        def cells(file):
            row = next((line for line in docs[file].splitlines() if link in line), "")
            return [value.strip() for value in row.strip("|").split("|")]

        summary, details = cells(readme), cells(catalog)
        require(len(summary) == 3 and len(details) == 4 and summary[1] == details[0] == link,
                f"{readme}, {catalog}: invalid skill row for {name}")
        require(f"{summary[0]}. {summary[2]}" == details[1] and details[2],
                f"{readme}, {catalog}: inconsistent purpose or missing activation for {name}")


def check_sources(plugin, names, docs):
    """Check distribution records locally without fetching remote code."""
    manifest = read_json(plugin / "sources.json")
    upstreams = manifest["upstreams"]
    adaptations = manifest["adaptations"]
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text()
    require(set(adaptations) <= names, "Source map refers to unknown skills")
    used = set()
    for source, item in upstreams.items():
        repository, revision = item["repository"], item["revision"]
        require(re.fullmatch(r"[\w.-]+/[\w.-]+", repository) and re.fullmatch("[0-9a-f]{40}", revision),
                f"{source}: invalid Git pin")
        license_path = relative_path(plugin, "./" + item["notice"])
        license_text = license_path.read_text()
        markers = {
            "GPL-2.0-or-later": ["any later version", "Version 2, June 1991", "END OF TERMS AND CONDITIONS"],
            "MIT": ["Copyright", "Permission is hereby granted", "THE SOFTWARE IS PROVIDED"],
        }
        terms = item["license"]
        require(terms in markers and all(m in license_text for m in markers[terms]),
                f"{source}: incomplete license")
        for doc in (notices, *[docs[f] for f in CATALOGS]):
            require(all(value and value in doc for value in (
                repository, revision, item["author"], terms, license_path.relative_to(ROOT).as_posix()
            )), f"{source}: missing attribution")
    for name in names:
        check_wordpress_rows(name, docs)
        entry = plugin / "skills" / name / "SKILL.md"
        fields = read_frontmatter(entry)
        origins = adaptations.get(name, [])
        require(bool(origins) == ("../../sources.json" in entry.read_text()), f"{name}: missing source map")
        for origin in origins:
            key, directory = origin["source"], origin["path"]
            item = upstreams[key]
            require(all(NAME.fullmatch(part) or part == ".ai" for part in directory.split("/")),
                    f"{name}: invalid upstream directory")
            used.add(key)
            if item["license"].startswith("GPL"):
                require(fields.get("license") == item["license"], f"{name}: missing GPL declaration")
            require(f"../../{item['notice']}" in entry.read_text(), f"{name}: missing license link")
            url = f"https://github.com/{item['repository']}/tree/{item['revision']}/{directory}"
            for file in CATALOGS:
                row = next(line for line in docs[file].splitlines() if f"/{name}/SKILL.md)" in line)
                require(url in row and item["license"] in row, f"{file}: missing source for {name}")
    require(used == set(upstreams), "Unused upstream record")
    records = [(o["source"], o["path"]) for origins in adaptations.values() for o in origins]
    require(len(records) == len(set(records)), "Duplicate upstream skill in the source map")
    print(f"Verified {len(used)} upstream licenses and {len(records)} source records")


def check_package_files(plugin):
    for path in plugin.rglob("*"):
        require(not path.is_symlink(), f"Non-portable symlink: {path}")
        require(not path.name.endswith(".uk.md"), f"Unexpected translation: {path}")
        if not path.is_file():
            continue
        if path.suffix == ".json":
            read_json(path)
        if path.suffix in {".md", ".json", ".yaml", ".txt", ".mjs", ".py"} or path.name == "LICENSE":
            check_secrets(path)
        if plugin.name != WORDPRESS:
            continue
        require(path.suffix in {".md", ".json", ".txt", ".mjs", ".yaml"}, f"Unexpected resource: {path}")
        if path.suffix == ".md":
            require(not UNSAFE_DEFAULT.search(path.read_text()), f"Review unsafe or non-portable instruction: {path}")
        if path.suffix == ".mjs":
            script = path.read_text()
            require(not re.search(r"child_process|fetch\s*\(|\b(?:eval|execSync)\(|fs\.(?:write|rm|unlink)", script),
                    f"Unexpected operation in inspector: {path}")
            for module in re.findall(r"""from\s+['"]([^'"]+)['"]""", script):
                if module in {"node:path", "node:fs"}:
                    continue
                target = (path.parent / module).resolve()
                require(module.startswith(".") and target.is_relative_to(plugin) and target.is_file(),
                        f"{path}: unresolved or external module {module}")


def check_secrets(path):
    require(not SECRET.search(path.read_text()), f"Possible credential in {path}")


def check_skills(directory, descriptions, bodies):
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
        trigger = " ".join(description.lower().split())
        raw_body = path.read_text().split("\n---\n", 1)[-1]
        body = " ".join(raw_body.split())
        instructions = " ".join(line.strip() for line in raw_body.splitlines()
                                if not line.startswith(("# ", "> Adapted by ")))
        require(trigger not in descriptions and instructions not in bodies,
                f"{path}: duplicate trigger or instructions")
        descriptions.add(trigger)
        bodies.add(instructions)
        if directory.parent.name == WORDPRESS:
            require("Use " in description and "Skip " in description, f"{path}: missing task or exclusion")
            for resource in skill.rglob("*"):
                if resource.is_file() and resource.parent.name in {"references", "scripts"}:
                    link = resource.relative_to(skill).as_posix()
                    require(f"]({link})" in body, f"{path}: unlinked resource {link}")
                    if resource.suffix == ".mjs":
                        require(f'/{link}" --root ' in body, f"{path}: expected explicit project root")
        elif "license" in fields:
            notice = next((skill / f for f in ("LICENSE", "LICENSE.txt") if (skill / f).is_file()), None)
            require(notice and notice.read_text().strip(), f"{path}: declared license needs a bundled notice")
            if directory.parent.name == WEB:
                require(notice.relative_to(ROOT).as_posix() in (ROOT / "THIRD_PARTY_NOTICES.md").read_text(),
                        f"{name}: missing attribution")
                for file in CATALOGS:
                    row = next((line for line in (ROOT / file).read_text().splitlines()
                                if f"/{name}/SKILL.md)" in line), "")
                    require(fields["license"] in row and re.search(r"github\.com/[^)]+/tree/[0-9a-f]{40}/", row),
                            f"{name}: missing license or source in {file}")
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
    require(catalog["name"] == "vg-marketplace", "Invalid marketplace name")
    require(catalog["interface"]["displayName"] == "VG Marketplace", "Wrong marketplace display name")
    check_translations()
    docs = {f: (ROOT / f).read_text() for f in (*READMES, *CATALOGS)}
    for path in [*ROOT.glob("*.md"), *ROOT.glob("scripts/*.py"), ROOT / ".agents/plugins/marketplace.json"]:
        check_secrets(path)
    descriptions, bodies, all_skills = set(), set(), set()
    seen = set()
    directories = []
    for entry in catalog["plugins"]:
        name = entry["name"]
        require(NAME.fullmatch(name) and name not in seen, f"Invalid or duplicate plugin: {name}")
        source = entry["source"]
        require(source["source"] == "local", f"{name}: expected local plugin source")
        plugin = relative_path(ROOT, source["path"])
        require(source["path"] == f"./plugins/{name}", f"{name}: unexpected plugin path")
        check_package_files(plugin)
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
        require(manifest["skills"] == "./skills/" and skills == plugin / "skills", f"{name}: invalid skill root")
        names = check_skills(skills, descriptions, bodies)
        require(names.isdisjoint(all_skills), f"Duplicate skill names: {names & all_skills}")
        all_skills.update(names)
        if name in EXPECTED:
            label, count = EXPECTED[name]
            require(manifest["version"] == "0.1.0" and len(names) == count, f"{name}: unexpected release contents")
            require(manifest["interface"]["displayName"] == label and entry["category"] == "Productivity"
                    and manifest["author"]["name"] == "Vitaliy Galata" and policy["installation"] == "AVAILABLE",
                    f"{name}: unexpected publisher, category, visibility or display name")
        for skill in names:
            link = (skills / skill / "SKILL.md").relative_to(ROOT).as_posix()
            for file, document in docs.items():
                require(document.count(f"]({link})") == 1, f"{file}: missing or duplicate {skill} link")
        if name == WORDPRESS:
            check_sources(plugin, names, docs)
        seen.add(name)
        directories.append(plugin)
        print(f"{name}@{catalog['name']} {manifest['version']}: {len(names)} skills")
    require(set(EXPECTED) <= seen, "Missing a VG plugin")
    require(seen == {p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()}, "Unlisted plugin folder")
    print(f"Verified {len(seen)} plugins and {len(all_skills)} distinct skill names and descriptions")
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
                scope = ROOT / "plugins" / path.relative_to(ROOT).parts[1] if path.parent != ROOT else ROOT
                if not target.is_relative_to(scope) or not target.exists():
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
    except (OSError, TypeError, KeyError, ValueError, AttributeError, StopIteration, yaml.YAMLError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
