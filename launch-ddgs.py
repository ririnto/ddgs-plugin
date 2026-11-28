# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "ddgs[mcp]>=9.16.1",
#   "pip-system-certs",
# ]
# ///

import os
import shutil
import sys


def main() -> None:
    if sys.argv[1:] == ["--serve"]:
        import asyncio

        from ddgs.api_server.mcp import mcp

        asyncio.run(mcp.run_stdio_async())
        return

    ddgs = shutil.which("ddgs")
    if ddgs is not None:
        os.execv(ddgs, ["ddgs", "mcp"])

    script = os.path.abspath(__file__)
    os.execvp("uv", ["uv", "run", "--system-certs", "--script", script, "--serve"])


if __name__ == "__main__":
    main()
