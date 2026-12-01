from __future__ import annotations

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from ga4_seo_mcp import __version__
from ga4_seo_mcp.server import _Server


def _boom() -> str:
    """Fails like a Google/PSI call would."""
    raise RuntimeError("PageSpeed Insights error 429: quota exceeded")


async def test_tool_failure_text_reaches_the_model():
    # mcp 2.x hides the text of any non-ToolError exception; the model needs it to react.
    mcp = _Server("t", version=__version__)
    mcp.add_tool(_boom)
    with pytest.raises(ToolError) as err:
        await mcp.call_tool("_boom", {})
    # The SDK prefixes the tool name and keeps our text.
    assert (
        str(err.value) == "Error executing tool _boom: PageSpeed Insights error 429: quota exceeded"
    )


async def test_wrapped_tool_keeps_name_description_and_schema():
    mcp = _Server("t", version=__version__)
    mcp.add_tool(_boom)
    (tool,) = await mcp.list_tools()
    assert tool.name == "_boom"
    assert tool.description == "Fails like a Google/PSI call would."
    assert tool.input_schema["properties"] == {}
