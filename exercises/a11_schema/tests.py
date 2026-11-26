def multiply(a: int, b: int):
    """Multiply two integers.

    More text that must not appear."""
    return a * b

def search(query: str, top_k: int = 5, exact: bool = False):
    """Search the notes."""

s = tool_schema(multiply)
assert s == {"type": "function", "function": {"name": "multiply", "description": "Multiply two integers.",
    "parameters": {"type": "object", "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}}, "required": ["a", "b"]}}}, s
p = tool_schema(search)["function"]["parameters"]
assert p["properties"] == {"query": {"type": "string"}, "top_k": {"type": "integer"}, "exact": {"type": "boolean"}}
assert p["required"] == ["query"]
def bare(x: float, items: list): pass
b = tool_schema(bare)["function"]
assert b["description"] == "" and b["parameters"]["properties"] == {"x": {"type": "number"}, "items": {"type": "array"}}
print("ok")
