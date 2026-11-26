schema = {"type": "object", "required": ["city", "days"], "additionalProperties": False,
          "properties": {"city": {"type": "string"}, "days": {"type": "integer"}}}

llm = ScriptedLLM(['{"city": "Lisbon", "days": 3}'])
assert structured_call(llm, schema, "plan") == ({"city": "Lisbon", "days": 3}, 1)

llm = ScriptedLLM(['Here is the plan:\n```json\n{"city": "Lisbon", "days": 3}\n```\nEnjoy.'])
assert structured_call(llm, schema, "plan") == ({"city": "Lisbon", "days": 3}, 1), "fences and remarks around the JSON are tolerated"

llm = ScriptedLLM(['{"city": "Lisbon", "days": "three"}', '{"city": "Lisbon", "days": 3'  , '{"city": "Lisbon", "days": 3}'])
value, attempts = structured_call(llm, schema, "plan")
assert value == {"city": "Lisbon", "days": 3} and attempts == 3
second = llm.seen[1]
assert [m["role"] for m in second] == ["user", "assistant", "user"]
assert second[1]["content"] == '{"city": "Lisbon", "days": "three"}', "the model sees its own failed output"
assert "$.days" in second[2]["content"], "the feedback names the path of the error"
assert len(llm.seen[2]) == 5

llm = ScriptedLLM(["I cannot do that."] * 2)
try:
    structured_call(llm, schema, "plan", max_attempts=2)
    raise AssertionError("expected ValueError")
except ValueError:
    pass
assert len(llm.seen) == 2
print("ok")
