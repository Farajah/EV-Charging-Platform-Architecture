"""E1: Session Service must not reference vendor-specific code."""

import ast
import re
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
FORBIDDEN = re.compile(r"vendor_integration|Vendor[A-Z](Adapter|ProtocolClient)|vendor_[a-z]_")


def violations(source: str) -> list[str]:
    """Return every imported or referenced name that is vendor-specific."""
    names = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names += [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names.append(node.module or "")
            names += [alias.name for alias in node.names]
        elif isinstance(node, ast.Name):
            names.append(node.id)
        elif isinstance(node, ast.Attribute):
            names.append(node.attr)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            if "." in node.value and " " not in node.value:  # dynamic imports
                names.append(node.value)
    return [name for name in names if FORBIDDEN.search(name)]


class ArchitectureTest(unittest.TestCase):
    def test_session_service_has_no_vendor_references(self):
        files = list((SRC / "session_service").rglob("*.py"))
        self.assertTrue(files, "no Session Service files found")
        found = {
            str(path.relative_to(SRC)): bad
            for path in files
            if (bad := violations(path.read_text(encoding="utf-8")))
        }
        self.assertEqual(found, {}, "vendor-specific references in core code")

    def test_checker_detects_a_violation(self):
        for source in (
            "from vendor_integration.vendor_a_adapter import VendorAAdapter",
            "import vendor_integration",
            "adapter = VendorBAdapter()",
            "importlib.import_module('vendor_integration.vendor_a_adapter')",
        ):
            self.assertTrue(violations(source), source)


if __name__ == "__main__":
    unittest.main()
