class ScriptedLLM:
    """A stand-in for a model. It returns prepared replies in order and records what it was shown."""
    def __init__(self, replies):
        self.replies, self.seen = list(replies), []
    def __call__(self, messages):
        self.seen.append([dict(m) for m in messages])
        assert self.replies, "the model was called more often than expected"
        return self.replies.pop(0)


def run_agent(llm, tools, user, system=None, max_turns=8):
    """Run the loop until the model answers without tool calls. Return (answer, messages)."""
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": user})
    for _ in range(max_turns):
        reply = llm(messages)
        messages.append({"role": "assistant", "content": reply["content"], "tool_calls": reply["tool_calls"]})
        if not reply["tool_calls"]:
            return reply["content"], messages
        for c in reply["tool_calls"]:
            name = c["name"]
            if name not in tools:
                result = f"error: unknown tool {name}"
            else:
                try:
                    result = str(tools[name](**c["arguments"]))
                except Exception as e:
                    result = f"error: {type(e).__name__}: {e}"
            messages.append({"role": "tool", "name": name, "content": result})
    return None, messages
