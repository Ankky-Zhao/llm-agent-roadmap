def multiply(a, b): return a * b
def divide(a, b): return a / b
TOOLS = {"multiply": multiply, "divide": divide}
call = lambda name, **kw: {"content": "", "tool_calls": [{"name": name, "arguments": kw}]}
say = lambda text: {"content": text, "tool_calls": []}

llm = ScriptedLLM([call("multiply", a=17, b=23), say("17 * 23 = 391")])
answer, msgs = run_agent(llm, TOOLS, "What is 17 * 23?", system="Use the tools.")
assert answer == "17 * 23 = 391"
assert [m["role"] for m in msgs] == ["system", "user", "assistant", "tool", "assistant"]
assert msgs[3] == {"role": "tool", "name": "multiply", "content": "391"}
assert llm.seen[1][-1]["content"] == "391", "the second model call must see the tool result"

llm = ScriptedLLM([say("hello")])
answer, msgs = run_agent(llm, TOOLS, "hi")
assert answer == "hello" and [m["role"] for m in msgs] == ["user", "assistant"]

llm = ScriptedLLM([{"content": "", "tool_calls": [{"name": "multiply", "arguments": {"a": 2, "b": 3}}, {"name": "sqrt", "arguments": {"x": 4}}]},
                   call("divide", a=1, b=0), say("done")])
answer, msgs = run_agent(llm, TOOLS, "go")
tool_msgs = [m["content"] for m in msgs if m["role"] == "tool"]
assert tool_msgs == ["6", "error: unknown tool sqrt", "error: ZeroDivisionError: division by zero"], tool_msgs
assert answer == "done"

llm = ScriptedLLM([call("multiply", a=1, b=1)] * 5)
answer, msgs = run_agent(llm, TOOLS, "loop forever", max_turns=3)
assert answer is None and len(llm.seen) == 3 and sum(m["role"] == "tool" for m in msgs) == 3
print("ok")
