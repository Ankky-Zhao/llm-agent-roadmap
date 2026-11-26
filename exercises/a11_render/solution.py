import json

TOOLS_HEAD = "\n\n# Tools\n\nYou may call one or more functions to assist with the user query.\n\nYou are provided with function signatures within <tools></tools> XML tags:\n<tools>"
TOOLS_TAIL = "\n</tools>\n\nFor each function call, return a json object with function name and arguments within <tool_call></tool_call> XML tags:\n<tool_call>\n{\"name\": <function-name>, \"arguments\": <args-json-object>}\n</tool_call>"

def render_chatml(messages, tools=None):
    """Turn a message list (and optional tool descriptions) into the text that Qwen2.5 reads."""
    out = ""
    for m in messages:
        role, content = m["role"], m.get("content") or ""
        if role == "system" and tools:
            content += TOOLS_HEAD + "".join("\n" + json.dumps(t) for t in tools) + TOOLS_TAIL
        if role == "assistant" and m.get("tool_calls"):
            blocks = ["<tool_call>\n" + json.dumps({"name": c["name"], "arguments": c["arguments"]}) + "\n</tool_call>"
                      for c in m["tool_calls"]]
            content = "\n".join(([content] if content else []) + blocks)
        if role == "tool":
            role, content = "user", "<tool_response>\n" + content + "\n</tool_response>"
        out += "<|im_start|>" + role + "\n" + content + "<|im_end|>\n"
    return out + "<|im_start|>assistant\n"
