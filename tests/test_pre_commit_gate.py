import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class PreCommitGateTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="ruff hook ")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.run_command("git", "init", "-q")
        self.run_command("git", "config", "user.name", "Hook Test")
        self.run_command("git", "config", "user.email", "test@example.invalid")
        self.run_command(
            sys.executable,
            str(ROOT / "install_harness.py"),
            "--attach",
            "--target",
            str(self.root),
        )

    def run_command(self, *argv, check=True, cwd=None, env=None):
        result = subprocess.run(
            argv, cwd=cwd or self.root, env=env, capture_output=True, text=True
        )
        if check:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def test_commit_uses_index_and_preserves_partial_staging(self):
        source = self.root / "odd name.py"
        for bad in ("value=1\n", "missing_name\n"):
            with self.subTest(bad=bad):
                source.write_text(bad)
                self.run_command("git", "add", "--", source.name)
                source.write_text("value = 1\n")
                index = self.run_command("git", "ls-files", "--stage").stdout
                result = self.run_command("git", "commit", "-m", "reject", check=False)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(source.read_text(), "value = 1\n")
                self.assertEqual(
                    self.run_command("git", "ls-files", "--stage").stdout, index
                )
        self.run_command("git", "add", "--", source.name)
        source.write_text("unstaged_error\n")
        self.run_command("git", "commit", "-m", "accept staged version")
        self.assertEqual(
            self.run_command("git", "show", "HEAD:odd name.py").stdout, "value = 1\n"
        )
        self.assertEqual(source.read_text(), "unstaged_error\n")
        result = self.run_command(
            "git",
            "commit",
            "--allow-empty",
            "-m",
            "missing tool",
            check=False,
            env={**os.environ, "XDG_CACHE_HOME": str(self.root / "missing-cache")},
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        source.write_text("value = 2\n")
        self.run_command("git", "add", "--", source.name)
        result = self.run_command(
            "git",
            "commit",
            "-m",
            "tool required",
            check=False,
            env={**os.environ, "XDG_CACHE_HOME": str(self.root / "missing-cache")},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("[ruff-gate]", result.stdout + result.stderr)

    def test_staged_project_settings_override_worktree_and_default(self):
        config = self.root / "ruff.toml"
        source = self.root / "example.py"
        config.write_text('[lint]\nselect = ["F"]\nignore = ["F821"]\n')
        source.write_text("missing_name\n")
        self.run_command("git", "add", ".")
        config.write_text('[lint]\nselect = ["F"]\n')
        self.run_command("git", "commit", "-m", "staged config permits F821")
        self.assertIn(
            'ignore = ["F821"]',
            self.run_command("git", "show", "HEAD:ruff.toml").stdout,
        )
        self.run_command("git", "add", "ruff.toml")
        source.write_text("another_missing_name\n")
        self.run_command("git", "add", "example.py")
        config.write_text('[lint]\nselect = ["F"]\nignore = ["F821"]\n')
        result = self.run_command(
            "git", "commit", "-m", "reject staged config", check=False
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("F821", result.stdout + result.stderr)

    def test_worktree_rename_delete_and_non_python_commit(self):
        source = self.root / "valid.py"
        source.write_text("value = 1\n")
        self.run_command("git", "add", ".")
        self.run_command("git", "commit", "-m", "initial")
        checkout = self.root / "linked"
        self.run_command("git", "worktree", "add", "-q", "-b", "feature", str(checkout))
        self.run_command("git", "mv", "valid.py", "renamed.py", cwd=checkout)
        (checkout / "renamed.py").write_text("missing_name\n")
        self.run_command("git", "add", ".", cwd=checkout)
        result = self.run_command(
            "git", "commit", "-m", "reject", cwd=checkout, check=False
        )
        self.assertNotEqual(result.returncode, 0)
        self.run_command("git", "rm", "-f", "renamed.py", cwd=checkout)
        (checkout / "notes.txt").write_text("non Python\n")
        self.run_command("git", "add", ".", cwd=checkout)
        self.run_command("git", "commit", "-m", "delete Python", cwd=checkout)
        self.assertIn(
            "notes.txt",
            self.run_command(
                "git", "ls-tree", "--name-only", "HEAD", cwd=checkout
            ).stdout,
        )

    def test_installer_preserves_existing_pre_commit(self):
        hook = self.root / ".git/hooks/pre-commit"
        hook.write_text("#!/bin/sh\nexit 7\n")
        hook.chmod(0o755)
        result = self.run_command(
            sys.executable,
            str(ROOT / "install_harness.py"),
            "--attach",
            "--target",
            str(self.root),
        )
        self.assertEqual(hook.read_text(), "#!/bin/sh\nexit 7\n")
        self.assertIn("pre_commit_gate.py", result.stdout)
        self.run_command("git", "config", "core.hooksPath", "custom-hooks")
        result = self.run_command(
            sys.executable,
            str(ROOT / "install_harness.py"),
            "--attach",
            "--target",
            str(self.root),
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(
            self.run_command("git", "config", "core.hooksPath").stdout.strip(),
            "custom-hooks",
        )
        self.assertFalse((self.root / "custom-hooks").exists())
        self.assertIn("pre_commit_gate.py", result.stdout)
