def route(llm, query, handlers, default):
    """Let the model pick a key of handlers for the query, then run that handler on the query."""
    # TODO: build a prompt listing the categories, call llm, normalize the label, dispatch
    raise NotImplementedError

def chain(llm, templates, x, gate=None):
    """Run the templates in order, feeding each output into the next. Return (output, steps_done)."""
    # TODO: fill {input}, call llm, check the gate after every step
    raise NotImplementedError
