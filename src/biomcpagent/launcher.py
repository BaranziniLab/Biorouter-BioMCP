"""Start the pinned BioMCP binary as an MCP server over stdio.

BioMCP (https://github.com/genomoncology/biomcp, MIT) ships as the
``biomcp-cli`` wheel: one native binary, no Python code. uv.lock pins it, with
a SHA-256 for every platform's wheel, so this launcher only has to find the
binary installed in its own environment and replace itself with
``biomcp mcp``. BioMCP's MCP mode is read only: it refuses mutations, binary
downloads and self-update.

Before it starts BioMCP, the launcher removes every variable that would point
BioMCP at another host (``BIOMCP_*_BASE``, ``*_URL``, ``*_ORIGIN`` and test
fixtures), so an API key you set always goes to the service it belongs to.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import sysconfig
from importlib import metadata
from pathlib import Path
from typing import Mapping, Optional

BIOMCP_VERSION = "0.9.3"
REDIRECTING = re.compile(r"^BIOMCP_(?:TEST_.*|.*FIXTURE.*|.*_(?:BASE|BASE_URL|URL|ORIGIN|ORIGINS)[A-Z]*)$")


def scrubbed_environment(environ: Mapping[str, str]) -> dict[str, str]:
    """The environment BioMCP gets: everything except variables that move a host."""

    return {key: value for key, value in environ.items() if not REDIRECTING.match(key)}


def biomcp_binary() -> Path:
    installed = metadata.version("biomcp-cli")
    if installed != BIOMCP_VERSION:
        raise RuntimeError(f"biomcp-cli {installed} is installed, but this release pins {BIOMCP_VERSION}. Run uv sync.")
    name = "biomcp.exe" if os.name == "nt" else "biomcp"
    for scheme_dir in {sysconfig.get_path("scripts"), str(Path(sys.executable).parent)}:
        candidate = Path(scheme_dir) / name
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"the {name} binary of biomcp-cli {BIOMCP_VERSION} was not found next to {sys.executable}")


def main(argv: Optional[list[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        binary = biomcp_binary()
    except (RuntimeError, FileNotFoundError, metadata.PackageNotFoundError) as error:
        sys.stderr.write(f"biomcpagent: {error}\n")
        return 1
    env = scrubbed_environment(os.environ)
    args = [str(binary), "mcp", *argv]
    if os.name == "nt":
        return subprocess.call(args, env=env)
    os.execve(str(binary), args, env)
    return 0  # not reached
