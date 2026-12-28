"""Fail-closed checks for importing the GPT Byggaren canonical distribution engine."""
import unittest
from pathlib import Path
from tools.build import ROOT, validate_sources

UPSTREAM = ROOT / "scripts"


class UpstreamBuilderGateTests(unittest.TestCase):
    def test_upstream_sources_present(self):
        for file in ("build_distributions.py", "validate_distributions.py",
                     "lib/project_model.py", "lib/canonical_skill_sources.py"):
            with self.subTest(file=file):
                self.assertTrue((UPSTREAM / file).is_file())

    def test_upstream_has_full_contract_requirement(self):
        code = (UPSTREAM / "build_distributions.py").read_text()
        self.assertIn('gpt-project.yaml', code)
        self.assertIn('RUNTIME_BUILDERS', code)
        self.assertIn('build_runtime_target', code)

    def test_full_schema_exists(self):
        self.assertTrue((ROOT / 'gpt-project.yaml').is_file())
        self.assertTrue((ROOT / 'src/templates/README.plugin.md').is_file())
        self.assertTrue((UPSTREAM / 'validate_generated_delivery.py').is_file())

    def test_dependency_documented(self):
        self.assertIn("PyYAML", (ROOT / "requirements-build.txt").read_text())
