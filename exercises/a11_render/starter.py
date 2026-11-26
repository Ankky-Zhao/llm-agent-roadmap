import json

TOOLS_HEAD = "\n\n# Tools\n\nYou may call one or more functions to assist with the user query.\n\nYou are provided with function signatures within <tools></tools> XML tags:\n<tools>"
TOOLS_TAIL = "\n</tools>\n\nFor each function call, return a json object with function name and arguments within <tool_call></tool_call> XML tags:\n<tool_call>\n{\"name\": <function-name>, \"arguments\": <args-json-object>}\n</tool_call>"

def render_chatml(messages, tools=None):
    """Turn a message list (and optional tool descriptions) into the text that Qwen2.5 reads."""
    out = ""
    # TODO: write every message as <|im_start|>role\ncontent<|im_end|>\n
    # TODO: with tools, append TOOLS_HEAD, one json line per tool and TOOLS_TAIL to the system content
    # TODO: assistant messages with "tool_calls" become <tool_call> blocks, tool messages become <tool_response> under the user role
    # TODO: end with the generation prompt
    raise NotImplementedError
