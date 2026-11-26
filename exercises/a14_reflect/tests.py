def make(drafts):
    seen = []
    def generate(task, history):
        seen.append(list(history)); return drafts[len(seen) - 1]
    return generate, seen

def evaluate(task, draft):
    problems = [w for w in ("title", "price") if w not in draft]
    return (not problems, "missing: " + ", ".join(problems) if problems else "ok")

gen, seen = make(["title price"])
r = refine(gen, evaluate, "ad")
assert r["passed"] and r["rounds"] == 1 and r["draft"] == "title price" and r["history"] == [("title price", "ok")]

gen, seen = make(["nothing", "title only", "title and price"])
r = refine(gen, evaluate, "ad")
assert r["passed"] and r["rounds"] == 3 and r["draft"] == "title and price"
assert [len(h) for h in seen] == [0, 1, 2], "each generation sees all earlier rounds and nothing else"
assert seen[2] == [("nothing", "missing: title, price"), ("title only", "missing: price")]

gen, seen = make(["a", "b", "c", "d"])
r = refine(gen, evaluate, "ad", max_rounds=2)
assert not r["passed"] and r["rounds"] == 2 and r["draft"] == "b" and len(r["history"]) == 2 and len(seen) == 2
print("ok")
