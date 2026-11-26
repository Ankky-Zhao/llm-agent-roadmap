def route(llm, query, handlers, default):
    """Let the model pick a key of handlers for the query, then run that handler on the query."""
    prompt = ("Classify the request into exactly one of these categories: " + ", ".join(handlers)
              + ".\nAnswer with the category name only.\n\nRequest: " + query)
    label = llm(prompt).strip().lower()
    return handlers.get(label, default)(query)

def chain(llm, templates, x, gate=None):
    """Run the templates in order, feeding each output into the next. Return (output, steps_done)."""
    done = 0
    for i, template in enumerate(templates):
        x = llm(template.format(input=x))
        done += 1
        if gate is not None and not gate(i, x):
            break
    return x, done
