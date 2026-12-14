#!/usr/bin/env python3
"""Offline fixture checks. Use --codex to also exercise isolated local installation."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest

import validate


ROOT = validate.ROOT
WP = validate.WORDPRESS
WEB = validate.WEB
NODE = shutil.which("node")
CODEX = shutil.which("codex")
WITH_CODEX = "--codex" in sys.argv


def installed_skills(cwd, env):
    """Ask the local app server for skill metadata without starting a model turn."""
    process = subprocess.Popen(
        [CODEX, "app-server", "--stdio"], cwd=cwd, env=env, text=True,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    )
    timer = threading.Timer(30, process.kill)
    timer.start()

    def request(method, params, number=None):
        message = {"method": method, "params": params}
        if number is not None:
            message["id"] = number
        print(json.dumps(message), file=process.stdin, flush=True)
        if number is None:
            return
        for line in process.stdout:
            response = json.loads(line)
            if response.get("id") == number:
                if "error" in response:
                    raise RuntimeError(response["error"])
                return response["result"]
        raise RuntimeError("Codex app-server exited or timed out")

    try:
        request("initialize", {
            "clientInfo": {"name": "vg-marketplace-check", "version": "1.0"},
            "capabilities": {"experimentalApi": True},
        }, 0)
        request("initialized", {})
        data = request("skills/list", {"cwds": [str(cwd)], "forceReload": True}, 1)["data"][0]
        if data["errors"]:
            raise RuntimeError(data["errors"])
        return {s["name"]: Path(s["path"]) for s in data["skills"]
                if s["enabled"] and s["name"].startswith((WP + ":", WEB + ":"))}
    finally:
        timer.cancel()
        process.terminate()
        process.communicate(timeout=10)


class MarketplaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory(dir=ROOT, prefix=".vg-check-")
        cls.addClassCleanup(temp.cleanup)
        cls.home = Path(temp.name)
        cls.cwd = cls.home / "unrelated working directory"
        cls.cwd.mkdir()
        scratch = cls.home / "tmp"
        scratch.mkdir()
        cls.env = {"PATH": os.environ["PATH"], "HOME": temp.name, "CODEX_HOME": temp.name,
                   "TMPDIR": str(scratch), "XDG_CONFIG_HOME": temp.name, "XDG_CACHE_HOME": temp.name}
        cls.package = ROOT / "plugins" / WP
        if WITH_CODEX:
            if not CODEX:
                raise RuntimeError("Codex CLI required for --codex")
            cls.cli("marketplace", "add", str(ROOT))
            cls.before = cls.cli("list", "--marketplace", "vg-marketplace", "--available")
            result = cls.cli("add", WP + "@vg-marketplace")
            cls.package = Path(result["installedPath"]).resolve()
            if not cls.package.is_relative_to(cls.home):
                raise RuntimeError("Expected a temporary plugin cache")
            cls.standalone = installed_skills(cls.cwd, cls.env)
            cls.cli("add", WEB + "@vg-marketplace")
            cls.both = installed_skills(cls.cwd, cls.env)

    @classmethod
    def cli(cls, *args):
        return json.loads(subprocess.check_output(
            [CODEX, "plugin", *args, "--json"], cwd=cls.cwd, env=cls.env, timeout=30, text=True,
        ))

    def setUp(self):
        self.site = self.home / self._testMethodName / "demo site"
        self.site.mkdir(parents=True)

    def file(self, name, value):
        path = self.site / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value)
        return path

    def inspect(self, skill="wp-project-triage"):
        script, = (self.package / "skills" / skill / "scripts").glob("*.mjs")
        result = subprocess.check_output(
            [NODE, str(script), "--root", str(self.site)], cwd=self.cwd, env=self.env,
            text=True, timeout=10,
        )
        return json.loads(result)

    def entry(self, name):
        return (self.package / "skills" / name / "SKILL.md").read_text()

    def test_01_classic_theme_with_json_and_patterns(self):
        self.file("style.css", "/*\nTheme Name: Sample\n*/")
        self.file("index.php", "<?php get_header();")
        self.file("theme.json", "{}")
        self.file("patterns/card.php", "<?php")
        self.file("templates/landing.php", "<?php")
        self.assertEqual(self.inspect()["themes"][0]["type"], "classic")

    def test_02_acf_pro_hints_only(self):
        self.file("parts/gate.php", "<?php if ( defined( 'ACF_PRO' ) ) {}")
        hints = self.inspect()["hints"]
        self.assertTrue(hints["acf"] and hints["acfPro"])
        self.file("wp-content/plugins/advanced-custom-fields-pro/acf.php", "<?php /* ACF_PRO */")
        self.file("parts/list.php", "<?php get_field('title');")
        hints = self.inspect()["hints"]
        self.assertTrue(hints["acf"] and hints["acfPro"])
        self.assertIn("PRO", self.entry("wp-acf-development"))

    def test_03_without_acf_or_woocommerce(self):
        self.file("index.php", "<?php the_content();")
        self.file("vendor/plugin.php", "<?php get_field('x');")
        self.file("wp-config.php", "<?php /* ACF_PRO WooCommerce get_field('x') */")
        self.file("uploads/plugin.php", "<?php /* WooCommerce */")
        self.assertFalse(any(self.inspect()["hints"].values()))

    def test_04_woo_store(self):
        self.file("shop.php", "<?php wc_get_product(123);")
        self.assertTrue(self.inspect()["hints"]["wooCommerce"])
        self.assertIn("wc/store/v1", self.entry("woocommerce-store-api"))
        self.assertIn("HPOS", self.entry("wp-woocommerce-development"))

    def test_05_plugin_headers(self):
        self.file("custom.php", "<?php\n/**\n * Plugin Name: Demo\n * Requires PHP: 8.1\n */")
        self.file("composer.json", '{"require":{"php":"^8.1"}}')
        self.assertEqual(self.inspect()["plugins"], ["custom.php"])
        self.assertEqual(self.inspect()["phpRequirement"], "^8.1")
        self.assertEqual(self.inspect("wp-plugin-development")["plugins"][0]["requiresPhp"], "8.1")

    def test_06_block_theme_and_child(self):
        self.file("parent/style.css", "Theme Name: Parent")
        self.file("parent/templates/index.html", "<!-- wp:post-content /-->")
        self.file("child/style.css", "Theme Name: Child\nTemplate: parent")
        self.file("blocks/card/block.json", '{"name":"demo/card","viewScriptModule":"file:./view.js"}')
        self.file("blocks/card/view.js", "import '@wordpress/interactivity'")
        report = self.inspect()
        self.assertEqual([theme["type"] for theme in report["themes"]], ["block", "block"])
        self.assertTrue(report["hints"]["interactivity"])
        self.assertTrue(self.inspect("wp-block-development")["blocks"][0]["viewModule"])

    def test_07_headless(self):
        self.file("package.json", '{"dependencies":{"next":"16"}}')
        self.file("api.php", "<?php register_rest_route('demo/v1', '/cards', array());")
        report = self.inspect()
        self.assertTrue(report["hints"]["next"])
        self.assertFalse(report["themes"])
        self.assertIn("headless", self.entry("wp-rest-api"))

    def test_08_migration_runbook(self):
        self.check_catalog_activation("wp-migration", "WP-CLI")
        guide = self.package / "skills/wp-migration/references"
        self.assertIn("--dry-run", (guide / "urls.md").read_text())
        self.assertIn("rollback", (guide / "runbook.md").read_text())
        self.assertIn("explicitly authorizes", self.entry("wp-migration"))

    def test_09_design_map_and_classic_target(self):
        self.check_catalog_activation("wp-figma-to-theme", "Figma")
        self.file("style.css", "Theme Name: Design")
        self.file("index.php", "<?php get_template_part('parts/hero');")
        self.assertEqual(self.inspect()["themes"][0]["type"], "classic")
        mapping = self.package / "skills/wp-figma-to-theme/references/content-map.md"
        self.assertIn("Hero", mapping.read_text())
        self.assertIn("Starter", self.entry("wp-figma-to-theme"))

    def check_catalog_activation(self, name, term):
        for file in validate.CATALOGS:
            row = next(line for line in (ROOT / file).read_text().splitlines()
                       if line.startswith(f"| [{name}]("))
            self.assertIn(term, row.split("|")[3], file)

    def expected(self, plugin):
        return {f"{plugin}:{f.parent.name}" for f in (ROOT / "plugins" / plugin / "skills").glob("*/SKILL.md")}

    def test_10_both_packages(self):
        web, wp = self.expected(WEB), self.expected(WP)
        self.assertEqual(len(web | wp), 42)
        self.assertTrue({n.split(":")[1] for n in web}.isdisjoint(n.split(":")[1] for n in wp))
        if WITH_CODEX:
            self.assertEqual({item["name"] for item in self.before["available"]}, {WEB, WP})
            self.assertFalse(self.before["installed"])
            self.assertEqual(set(self.both), web | wp)
            self.assertTrue(all(path.is_file() and path.is_relative_to(self.home) for path in self.both.values()))

    def test_11_independent_package(self):
        self.assertEqual(len(self.expected(WP)), 19)
        for entry in (self.package / "skills").glob("*/SKILL.md"):
            self.assertNotIn("vg-web-toolkit/", entry.read_text())
        if WITH_CODEX:
            self.assertEqual(set(self.standalone), self.expected(WP))
            for source in (ROOT / "plugins" / WP).rglob("*"):
                if source.is_file():
                    target = self.package / source.relative_to(ROOT / "plugins" / WP)
                    self.assertEqual(target.read_bytes(), source.read_bytes(), str(target))

    def test_unknown_parent_and_symlinks(self):
        self.file("style.css", "Theme Name: Child\nTemplate: absent\n")
        self.file("index.php", "<?php")
        external = self.site.parent / "external.php"
        external.write_text("<?php get_field('private');")
        (self.site / "link.php").symlink_to(external)
        (self.site / "templates").symlink_to(self.site.parent)
        report = self.inspect()
        self.assertEqual(report["themes"][0]["type"], "unresolved-child")
        self.assertFalse(report["hints"]["acf"])

    def test_scripts_require_an_explicit_root(self):
        scripts = list(self.package.glob("skills/*/scripts/*.mjs"))
        self.assertEqual(len(scripts), 3)
        for script in scripts:
            result = subprocess.run([NODE, str(script)], cwd=self.cwd, env=self.env,
                                    capture_output=True, text=True, timeout=10)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("--root", result.stderr)

    def test_reject_invalid_inputs(self):
        with self.assertRaises(validate.ValidationError):
            validate.relative_path(self.site, "./../outside")
        with self.assertRaises(validate.ValidationError):
            validate.read_json(self.file("a.json", '{"name":"one","name":"two"}'))
        with self.assertRaises(validate.ValidationError):
            validate.read_frontmatter(self.file("SKILL.md", "---\nname: one\nname: two\n---\nBody"))
        with self.assertRaises(validate.ValidationError):
            validate.check_secrets(self.file("secret.txt", "ghp_" + "A" * 36))

    @unittest.skipUnless(shutil.which("php"), "PHP CLI unavailable")
    def test_php_examples_parse_without_execution(self):
        checked = 0
        for file in self.package.rglob("*.md"):
            for example in re.findall(r"^```php\n(.+?)^```", file.read_text(), re.M | re.S):
                source = example if example.startswith("<?php") else "<?php\n" + example
                result = subprocess.run(["php", "-n", "-l"], text=True, input=source, capture_output=True,
                                        env=self.env, cwd=self.cwd, timeout=10)
                self.assertEqual(result.returncode, 0, f"{file}: {result.stdout}")
                checked += 1
        self.assertGreater(checked, 0)


if __name__ == "__main__":
    if WITH_CODEX:
        sys.argv.remove("--codex")
    unittest.main(verbosity=2)
