"""Exercise the review helper from outside a new Git checkout."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


HELPER = Path(__file__).with_name("static_checks.py")


class WorkingSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.git("init", "-q")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True)

    def run_check(self, mode="--worktree", *args):
        return subprocess.run(
            [sys.executable, str(HELPER), "--repo", str(self.root), mode, *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_checks_unborn_checkout(self):
        (self.root / "index.html").write_text("<main>Example</main>\n")
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("[PASS] diff whitespace", result.stdout)
        self.assertIn("[PASS] secret heuristics", result.stdout)

    def test_tracks_staged_paths_and_scans_final_local_content(self):
        source = self.root / "local config.js"
        source.write_text("const port = 3000\n")
        self.git("add", "--", source.name)
        credential = "fixture" + "Q" * 24
        source.write_text('const password = "' + credential + '" \n')
        result = self.run_check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("[FAIL] diff whitespace", result.stdout)
        self.assertIn("'local config.js':1: possible hard-coded credential", result.stdout)
        self.assertNotIn(credential, result.stdout + result.stderr)

    def test_redacts_untracked_token_values(self):
        token = "ghp_" + "Z" * 36
        (self.root / "sample.txt").write_text(token)
        result = self.run_check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("'sample.txt':1: provider-token pattern", result.stdout)
        self.assertNotIn(token, result.stdout + result.stderr)

    def test_does_not_read_symlink_targets(self):
        source = self.root / "local.txt"
        source.write_text("ghp_" + "Z" * 36)
        (self.root / ".gitignore").write_text("local.txt\n")
        (self.root / "link.txt").symlink_to(source)
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_ref_is_reported_as_blocked(self):
        result = self.run_check("--commit", "missing")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("[BLOCKED]", result.stdout)


if __name__ == "__main__":
    unittest.main()
