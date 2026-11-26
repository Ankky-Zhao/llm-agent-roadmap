c, calls = parse_tool_calls('<tool_call>\n{"name": "multiply", "arguments": {"a": 17, "b": 23}}\n</tool_call>')
assert c == "" and calls == [{"name": "multiply", "arguments": {"a": 17, "b": 23}}]
c, calls = parse_tool_calls("The answer is 391.")
assert c == "The answer is 391." and calls == []
c, calls = parse_tool_calls('Let me check.\n<tool_call>{"name": "a", "arguments": {}}</tool_call>\n<tool_call>{"name": "b", "arguments": {"x": 1}}</tool_call>')
assert c == "Let me check." and [x["name"] for x in calls] == ["a", "b"]
c, calls = parse_tool_calls('<tool_call>{"name": "a", "arguments": {"x": 1}</tool_call>')     # a brace is missing
assert len(calls) == 1 and set(calls[0]) == {"error"} and isinstance(calls[0]["error"], str)
for bad in ('<tool_call>{"name": "a"}</tool_call>', '<tool_call>{"name": 3, "arguments": {}}</tool_call>',
            '<tool_call>{"name": "a", "arguments": "x=1"}</tool_call>', '<tool_call>[1, 2]</tool_call>'):
    assert set(parse_tool_calls(bad)[1][0]) == {"error"}, bad
print("ok")
