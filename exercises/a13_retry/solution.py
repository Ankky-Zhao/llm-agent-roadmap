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
    errors = []
    for attempt in range(1, max_attempts + 1):
        text = llm(messages)
        start, end = text.find("{"), text.rfind("}")
        if start == -1 or end < start:
            errors = ["no JSON object found in the reply"]
        else:
            try:
                value = json.loads(text[start:end + 1])
                errors = validate(schema, value)
                if not errors:
                    return value, attempt
            except json.JSONDecodeError as e:
                errors = [f"invalid JSON: {e}"]
        messages.append({"role": "assistant", "content": text})
        messages.append({"role": "user", "content": "The reply was not accepted. Problems:\n- " + "\n- ".join(errors)
                         + "\nReturn the corrected JSON object only."})
    raise ValueError(f"no valid reply after {max_attempts} attempts: {errors}")
