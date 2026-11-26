import json, re

def parse_tool_calls(text):
    """Return (content, calls). Each call is {"name", "arguments"} or {"error": str}."""
    # TODO: find the <tool_call>...</tool_call> blocks
    # TODO: parse each block as JSON and check its shape
    # TODO: content is the text with the blocks removed
    raise NotImplementedError
