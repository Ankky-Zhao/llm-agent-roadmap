msgs = [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "What is 17 * 23?"}]
assert render_chatml(msgs) == "<|im_start|>system\nYou are a helpful assistant.<|im_end|>\n<|im_start|>user\nWhat is 17 * 23?<|im_end|>\n<|im_start|>assistant\n"

tools = [{"type": "function", "function": {"name": "multiply", "description": "Multiply two integers.",
          "parameters": {"type": "object", "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}}, "required": ["a", "b"]}}}]
msgs2 = msgs + [{"role": "assistant", "content": "", "tool_calls": [{"name": "multiply", "arguments": {"a": 17, "b": 23}}]},
                {"role": "tool", "content": "391"}]
expected = """<|im_start|>system
You are a helpful assistant.

# Tools

You may call one or more functions to assist with the user query.

You are provided with function signatures within <tools></tools> XML tags:
<tools>
{"type": "function", "function": {"name": "multiply", "description": "Multiply two integers.", "parameters": {"type": "object", "properties": {"a": {"type": "integer"}, "b": {"type": "integer"}}, "required": ["a", "b"]}}}
</tools>

For each function call, return a json object with function name and arguments within <tool_call></tool_call> XML tags:
<tool_call>
{"name": <function-name>, "arguments": <args-json-object>}
</tool_call><|im_end|>
<|im_start|>user
What is 17 * 23?<|im_end|>
<|im_start|>assistant
<tool_call>
{"name": "multiply", "arguments": {"a": 17, "b": 23}}
</tool_call><|im_end|>
<|im_start|>user
<tool_response>
391
</tool_response><|im_end|>
<|im_start|>assistant
"""
got = render_chatml(msgs2, tools)
assert got == expected, got
print("ok")
