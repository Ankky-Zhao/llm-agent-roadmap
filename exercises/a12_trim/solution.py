def trim_history(messages, budget, count):
    """Keep the head and as many of the most recent whole turns as fit into the budget."""
    n_head = 2 if messages[0]["role"] == "system" else 1
    head, rest = messages[:n_head], messages[n_head:]
    turns = []
    for m in rest:
        if m["role"] == "assistant" or not turns:
            turns.append([])
        turns[-1].append(m)
    used = sum(count(m) for m in head)
    kept = []
    for t in reversed(turns):
        size = sum(count(m) for m in t)
        if used + size > budget:
            break
        used += size
        kept.insert(0, t)
    return head + [m for t in kept for m in t]
