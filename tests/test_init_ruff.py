import os
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib
import unittest


ROOT = Path(__file__).resolve().parents[1]


class InitRuffTest(unittest.TestCase):
    def test_install_reuse_and_lint_through_compatibility_entry(self):
        with tempfile.TemporaryDirectory(prefix="ruff install ") as directory:
            root = Path(directory)
            cache = root / "cache"
            project = root / "project"
            env = {**os.environ, "XDG_CACHE_HOME": str(cache), "CODEX_HOME": str(root)}
            result = subprocess.run(
                ["bash", str(ROOT / "init.sh"), "--target", str(project)],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            python = cache / "agent-workspace/tools/bin/python"
            settings = tomllib.loads(
                (ROOT / "skills/eval-flow/assets/ruff.toml").read_text()
            )
            result = subprocess.run(
                [str(python), "-m", "ruff", "--version"], capture_output=True, text=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                result.stdout.strip(), "ruff " + settings["required-version"]
            )
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "install_codex.py"),
                    "--target",
                    str(project),
                ],
                env={**env, "PIP_NO_INDEX": "1"},
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            source = project / "sample.py"
            source.write_text("undefined_name\n")
            result = subprocess.run(
                [
                    str(python),
                    "-m",
                    "ruff",
                    "check",
                    "--config",
                    str(project / ".agents/skills/eval-flow/assets/ruff.toml"),
                    str(source),
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn("F821", result.stdout)

    def test_preview_hook_modes_and_failed_install_preserve_target(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cache = root / "cache"
            project = root / "project"
            project.mkdir()
            subprocess.run(["git", "init", "-q", str(project)], check=True)
            marker = project / "AGENTS.md"
            marker.write_text("Project instructions\n")
            env = {
                **os.environ,
                "XDG_CACHE_HOME": str(cache),
                "CODEX_HOME": str(root),
                "PIP_NO_INDEX": "1",
            }
            for arguments in (("--dry-run",), ("--git-hook-only",), ("--attach",)):
                with self.subTest(arguments=arguments):
                    result = subprocess.run(
                        [
                            "bash",
                            str(ROOT / "init.sh"),
                            "--target",
                            str(project),
                            *arguments,
                        ],
                        env=env,
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(
                        result.returncode, 0, result.stdout + result.stderr
                    )
                    self.assertFalse(cache.exists())
                    self.assertEqual(marker.read_text(), "Project instructions\n")
            result = subprocess.run(
                ["bash", str(ROOT / "init.sh"), "--target", str(project)],
                env=env,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((project / ".agent-flow").exists())
            self.assertEqual(marker.read_text(), "Project instructions\n")
