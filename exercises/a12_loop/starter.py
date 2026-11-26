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
    # TODO: start the history
    # TODO: call the model, append its message, stop if there are no tool calls
    # TODO: execute every tool call and append one tool message per call (errors included)
    # TODO: give up after max_turns
    raise NotImplementedError
