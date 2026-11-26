def trim_history(messages, budget, count):
    """Keep the head and as many of the most recent whole turns as fit into the budget."""
    # TODO: head = leading system message (if any) + first user message
    # TODO: group the rest into turns (assistant message + its tool messages)
    # TODO: keep turns from the end while the total stays within the budget
    raise NotImplementedError
