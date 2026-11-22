"""One gene and one trial query through the real server. Needs the network.

Set BRXT_OFFLINE=1 to skip.
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from mcp_stdio import McpStdio, clean_env, text_of  # noqa: E402


@unittest.skipIf(os.environ.get("BRXT_OFFLINE") == "1", "BRXT_OFFLINE=1")
class Queries(unittest.TestCase):
    def test_gene_and_trial(self):
        with tempfile.TemporaryDirectory() as tmp:
            # A private HOME keeps BioMCP's HTTP cache out of the real one.
            env = clean_env({"HOME": tmp, "XDG_CACHE_HOME": str(Path(tmp) / "cache")})
            with McpStdio(
                [sys.executable, "-m", "biomcpagent"], env=env, cwd=tmp, timeout=180, stderr_path=Path(tmp) / "err.log"
            ) as client:
                gene = client.call_tool("get", {"entity": "gene", "id": "BRAF"})
                trials = client.call_tool("search", {"entity": "trial", "condition": "melanoma", "limit": 3})
                refused = client.call_tool("biomcp", {"command": "biomcp update"})
        self.assertFalse(gene.get("isError"), text_of(gene))
        self.assertIn("BRAF", text_of(gene))
        self.assertIn("Entrez ID: 673", text_of(gene))
        self.assertFalse(trials.get("isError"), text_of(trials))
        self.assertRegex(text_of(trials), r"NCT\d{8}")
        self.assertTrue(refused.get("isError"))
        self.assertIn("read-only", text_of(refused))


if __name__ == "__main__":
    unittest.main()
