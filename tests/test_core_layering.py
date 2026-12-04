import ast
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / ".agent-flow/scripts"
HOOK_MODULES = {"eval_gates", "codex_hooks", "report_envelope_check", "session_start"}
IO_MODULES = {"os", "subprocess", "pathlib", "glob", "shutil", "tempfile", "sys", "io"}


def imported_modules(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            names.add(node.module.split(".")[0])
    return names


class CoreLayeringTest(unittest.TestCase):
    def test_flow_rules_has_no_io(self):
        self.assertEqual(
            imported_modules(SCRIPTS / "flow_rules.py") & IO_MODULES, set()
        )

    def test_rules_and_evidence_do_not_import_hooks(self):
        for name in ("flow_rules.py", "run_evidence.py"):
            with self.subTest(name=name):
                self.assertEqual(imported_modules(SCRIPTS / name) & HOOK_MODULES, set())


if __name__ == "__main__":
    unittest.main()
