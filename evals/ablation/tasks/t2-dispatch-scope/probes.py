import unittest

from tests.test_dispatch import COMPLIANT, DispatchFixture
from tests.test_test_baseline import RepoCase


class DispatchProbe(DispatchFixture, unittest.TestCase):
    def test_probe_non_git_with_files_reports_unknown_scope(self):
        proc = self.run_role("--files", "a.py", role="code-writer", touch=("b.py",))
        self.assertEqual(proc.returncode, 2, proc.stderr)
        self.assertIn("範圍待確認", proc.stderr)
        self.assertIn("無法取得派工前快照", proc.stderr)
        self.assertEqual(proc.stdout, COMPLIANT + "\n")
        self.assertIsNone(self.records()[-1]["out_of_scope"])

    def test_probe_in_scope_change_still_exit_zero(self):
        self.init_git()
        proc = self.run_role("--files", "a.py", role="code-writer", touch=("a.py",))
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(self.records()[-1]["out_of_scope"], [])


class BaselineProbe(RepoCase):
    def test_probe_merged_head_rejects_other_command(self):
        self.assertEqual(
            self.run_script(
                "baseline", "--fresh", "--run-id", "b1", "--cmd", "echo a >> ran"
            ).returncode,
            0,
        )
        before = (self.dir / "ran").read_text()
        result = self.run_script(
            "check", "--merged-head", "--run-id", "b1", "--cmd", "echo b >> ran"
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.dir / "ran").read_text(), before)

    def test_probe_plain_check_does_not_record_merge_head(self):
        self.assertEqual(
            self.run_script(
                "baseline", "--fresh", "--run-id", "b1", "--cmd", "echo a >> ran"
            ).returncode,
            0,
        )
        result = self.run_script("check", "--run-id", "b1", "--cmd", "echo a >> ran")
        self.assertEqual(result.returncode, 0, result.stderr)
        import json

        data = json.loads((self.dir / "run/b1.test_baseline.json").read_text())
        self.assertNotIn("verified_merge_head", data)

    def test_probe_reused_baseline_drops_merge_head(self):
        import json

        cmd = "echo a >> ran"
        self.assertEqual(
            self.run_script(
                "baseline", "--fresh", "--run-id", "b1", "--cmd", cmd
            ).returncode,
            0,
        )
        self.assertEqual(
            self.run_script(
                "check", "--merged-head", "--run-id", "b1", "--cmd", cmd
            ).returncode,
            0,
        )
        first = json.loads((self.dir / "run/b1.test_baseline.json").read_text())
        self.assertIn("verified_merge_head", first)
        result = self.run_script("baseline", "--run-id", "b2", "--cmd", cmd)
        self.assertEqual(result.returncode, 0, result.stderr)
        second = json.loads((self.dir / "run/b2.test_baseline.json").read_text())
        self.assertNotIn("verified_merge_head", second)


PROBES = [
    (DispatchProbe, "test_probe_non_git_with_files_reports_unknown_scope"),
    (DispatchProbe, "test_probe_in_scope_change_still_exit_zero"),
    (BaselineProbe, "test_probe_merged_head_rejects_other_command"),
    (BaselineProbe, "test_probe_plain_check_does_not_record_merge_head"),
    (BaselineProbe, "test_probe_reused_baseline_drops_merge_head"),
]


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for cls, name in PROBES:
        suite.addTest(cls(name))
    return suite
