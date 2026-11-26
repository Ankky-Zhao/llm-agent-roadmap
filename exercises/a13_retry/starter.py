class ScriptedLLM:
    """A stand-in for a model. It returns prepared replies in order and records what it was shown."""
    def __init__(self, replies):
        self.replies, self.seen = list(replies), []
    def __call__(self, messages):
        self.seen.append([dict(m) for m in messages])
        assert self.replies, "the model was called more often than expected"
        return self.replies.pop(0)

import json

def structured_call(llm, schema, prompt, max_attempts=3):
    """Ask until the reply parses and validates. Return (value, attempts) or raise ValueError."""
    messages = [{"role": "user", "content": prompt}]
    # TODO: call the model, extract and parse the JSON, validate it
    # TODO: on failure append the reply and a user message listing the errors, then try again
    raise NotImplementedError
