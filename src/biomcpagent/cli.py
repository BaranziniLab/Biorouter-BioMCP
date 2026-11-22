"""Command line entry point for BioMCPAgent (the manifest's entry_point)."""

import sys

from biomcpagent.launcher import main as _launch


def main() -> None:
    sys.exit(_launch())


__all__ = ["main"]
