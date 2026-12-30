"""Transport options passed to FastMCP by the CLI."""

from unittest.mock import patch

import pytest

from openwebui_mcp.__main__ import main


@pytest.mark.parametrize("transport", ["stdio", "sse", "streamable-http"])
def test_run_options(monkeypatch: pytest.MonkeyPatch, transport: str) -> None:
    monkeypatch.setenv("OPENWEBUI_BASE_URL", "http://localhost:8080")
    monkeypatch.delenv("OPENWEBUI_MCP_TRANSPORT", raising=False)
    monkeypatch.delenv("OWUI_MCP_TRANSPORT", raising=False)
    args = ["--host", "localhost", "--port", "8123"]
    if transport != "stdio":
        args.extend(["--transport", transport])

    with patch("openwebui_mcp.__main__.create_server") as create:
        assert main(args) == 0

    if transport == "stdio":
        create.return_value.run.assert_called_once_with(transport="stdio")
    else:
        create.return_value.run.assert_called_once_with(
            transport=transport, host="localhost", port=8123
        )
