# DDGS MCP

Search the web and extract page content through the upstream [DDGS](https://github.com/deedy5/ddgs) MCP server.

## Runtime

The plugin runs `ddgs mcp` when it finds a `ddgs` executable on the host application's `PATH`.
Install DDGS with the `mcp` extra to use this path.
A failure to run the installed DDGS ends the launch.

Claude Code and Cursor use `python3 launch-ddgs.py` with the script path resolved from the installed plugin root.
Put Python 3.10 or later on the host application's `PATH`.
When `ddgs` is absent, the script uses `uv run` to install its inline dependencies in an isolated environment and start the DDGS MCP server.

The native Codex manifest uses POSIX `sh` on the host application's `PATH`.
When `ddgs` is absent, Codex runs `uvx --from 'ddgs[mcp]' --with pip-system-certs ddgs mcp`.

For either fallback, put uv 0.11.0 or later on the host application's `PATH`, with `uv` for Claude Code and Cursor or `uvx` for Codex.
The fallback uses system certificates for uv downloads and includes `pip-system-certs` for Python's SSL context.

Try `search_text` for a web search or `extract_content` to read a URL.

## Install

### Claude Code

```sh
claude plugin marketplace add ririnto/ddgs-plugin
claude plugin install ddgs-plugin@ddgs-plugin
```

### Codex

```sh
codex plugin marketplace add ririnto/ddgs-plugin
codex plugin add ddgs-plugin@ddgs-plugin
```

If you already use the Sinon marketplace in either client, install `ddgs-plugin@sinon`.

### Cursor

In **Customize**, choose **From GitHub Repository**, enter `https://github.com/ririnto/ddgs-plugin`, and install **DDGS MCP**.
Start a new Agent conversation after installation.

Report vulnerabilities through [private vulnerability reporting](https://github.com/ririnto/ddgs-plugin/security/advisories/new).
