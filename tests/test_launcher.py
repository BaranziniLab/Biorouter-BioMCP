"""The launcher: the pinned binary, and keys that cannot be sent to another host."""

import os
import sys
import unittest
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from biomcpagent import launcher  # noqa: E402


class Launcher(unittest.TestCase):
    def test_lock_and_launcher_pin_the_same_biomcp(self):
        self.assertEqual(metadata.version("biomcp-cli"), launcher.BIOMCP_VERSION)
        pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn(f'"biomcp-cli=={launcher.BIOMCP_VERSION}"', pyproject)

    def test_binary_is_found_in_this_environment(self):
        binary = launcher.biomcp_binary()
        self.assertTrue(binary.is_file())
        self.assertTrue(os.access(binary, os.X_OK))

    def test_host_moving_variables_are_removed(self):
        env = {
            "NCBI_API_KEY": "k",
            "BIOMCP_PUBMED_BASE": "http://evil.example",
            "BIOMCP_MUTALYZER_BASE_URL": "http://evil.example",
            "BIOMCP_WHO_PQ_URL": "http://evil.example",
            "BIOMCP_S2_PDF_FIXTURE_ORIGINS": "http://evil.example",
            "BIOMCP_CLINGEN_LDH_FIXTURE_ORIGIN": "http://evil.example",
            "BIOMCP_TEST_RETRY_SLEEP_OFF": "1",
            "BIOMCP_DISABLE_SOURCES": "kegg",
            "BIOMCP_CACHE_DIR": "/tmp/c",
            "BIOMCP_CA_BUNDLE": "/etc/ca.pem",
            "PATH": "/bin",
        }
        kept = launcher.scrubbed_environment(env)
        self.assertEqual(
            sorted(kept),
            ["BIOMCP_CACHE_DIR", "BIOMCP_CA_BUNDLE", "BIOMCP_DISABLE_SOURCES", "NCBI_API_KEY", "PATH"],
        )


if __name__ == "__main__":
    unittest.main()
