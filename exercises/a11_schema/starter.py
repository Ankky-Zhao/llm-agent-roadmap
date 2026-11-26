import inspect

TYPES = {int: "integer", float: "number", str: "string", bool: "boolean", list: "array"}

def tool_schema(fn):
    """Return {"type": "function", "function": {"name", "description", "parameters"}} for fn."""
    # TODO: read the name, the first docstring line and the parameters of fn
    # TODO: "parameters" is a JSON Schema object with "type", "properties" and "required"
    raise NotImplementedError
