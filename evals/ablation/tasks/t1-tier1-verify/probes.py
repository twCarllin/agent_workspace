import json
import unittest

from tests.test_flow_cli import FlowCliTest


class Probe(FlowCliTest):
    def test_probe_tier1_reuse_without_command_still_blocked(self):
        self.manifest.update(
            tier=1,
            test_command="python3 -c \"from pathlib import Path; Path('run/started').touch()\"",
        )
        self.save()
        result = self.finish("--verify-command", " ", "--reuse")
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertIn("verify_command_required", result.stderr)
        self.assertFalse((self.repo / "run/started").exists())
        self.assertNotIn("verification_commands", self.read_manifest())

    def test_probe_candidates_keep_first_seen_order(self):
        first, second = "python3 -c 'print(1)'", "python3 -c 'print(2)'"
        self.manifest["verification_commands"] = [
            dict(command=second, scope="related", exit_code=0),
            dict(command=first, scope="related", exit_code=0),
            dict(command=second, scope="related", exit_code=0),
        ]
        self.save()
        blocked = self.finish()
        self.assertEqual(blocked.returncode, 2)
        self.assertLess(blocked.stderr.index(second), blocked.stderr.index(first))
        self.assertEqual(blocked.stderr.count(second), 1)
        self.assertEqual(blocked.stderr.count(first), 1)

    def test_probe_tier2_without_any_command_keeps_original_error(self):
        self.manifest["tier"] = 2
        self.manifest.pop("test_command")
        self.save()
        (self.repo / "eval_state.json").write_text(
            json.dumps(dict(run_id="r1", sub_tasks=[dict(id=1, status="passed")]))
        )
        result = self.finish()
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("verify_command_required", result.stderr)

    def test_probe_next_tier1_hint_has_string_reason_and_blockers(self):
        value = json.loads(self.cli("next", "--run-id", "r1").stdout)
        self.assertEqual(value["action"], "verify")
        self.assertIsNone(value["command"])
        self.assertIsInstance(value["reason"], str)
        self.assertTrue(value.get("blockers"))


PROBES = [
    "test_probe_tier1_reuse_without_command_still_blocked",
    "test_probe_candidates_keep_first_seen_order",
    "test_probe_tier2_without_any_command_keeps_original_error",
    "test_probe_next_tier1_hint_has_string_reason_and_blockers",
]


def load_tests(loader, tests, pattern):
    suite = unittest.TestSuite()
    for name in PROBES:
        suite.addTest(Probe(name))
    return suite
