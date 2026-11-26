def validate(schema, value, path="$"):
    """Return a list of error strings, each starting with the path of the problem. Empty means valid."""
    errors = []
    # TODO: check "type" (a bool is neither an integer nor a number)
    # TODO: check "enum"
    # TODO: objects: "required", "additionalProperties": False, then recurse into "properties"
    # TODO: arrays: recurse into every element with "items"
    raise NotImplementedError
