import json, re

def parse_tool_calls(text):
    """Return (content, calls). Each call is {"name", "arguments"} or {"error": str}."""
    pattern = r"<tool_call>(.*?)</tool_call>"
    calls = []
    for block in re.findall(pattern, text, flags=re.S):
        try:
            obj = json.loads(block)
        except json.JSONDecodeError as e:
            calls.append({"error": f"invalid JSON in tool call: {e}"})
            continue
        if not (isinstance(obj, dict) and isinstance(obj.get("name"), str) and isinstance(obj.get("arguments"), dict)):
            calls.append({"error": "a tool call needs a string 'name' and an object 'arguments'"})
            continue
        calls.append({"name": obj["name"], "arguments": obj["arguments"]})
    return re.sub(pattern, "", text, flags=re.S).strip(), calls
