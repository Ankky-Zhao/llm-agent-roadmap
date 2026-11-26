import inspect

TYPES = {int: "integer", float: "number", str: "string", bool: "boolean", list: "array"}

def tool_schema(fn):
    """Return {"type": "function", "function": {"name", "description", "parameters"}} for fn."""
    props, required = {}, []
    for name, p in inspect.signature(fn).parameters.items():
        props[name] = {"type": TYPES[p.annotation]}
        if p.default is inspect.Parameter.empty:
            required.append(name)
    doc = (fn.__doc__ or "").strip().split("\n")[0]
    return {"type": "function", "function": {"name": fn.__name__, "description": doc,
            "parameters": {"type": "object", "properties": props, "required": required}}}
