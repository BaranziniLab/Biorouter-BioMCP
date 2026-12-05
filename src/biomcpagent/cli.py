"""Command line entry point for the BioMCP extension."""

import sys

from biomcpagent.launcher import main as _launch


def main() -> None:
    sys.exit(_launch())


__all__ = ["main"]
