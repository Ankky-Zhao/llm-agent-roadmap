def refine(generate, evaluate, task, max_rounds=3):
    """Generate, evaluate, and regenerate with feedback until the evaluator passes or the rounds run out."""
    history = []
    draft, passed = None, False
    for _ in range(max_rounds):
        draft = generate(task, list(history))
        passed, feedback = evaluate(task, draft)
        history.append((draft, feedback))
        if passed:
            break
    return {"draft": draft, "passed": passed, "rounds": len(history), "history": history}
