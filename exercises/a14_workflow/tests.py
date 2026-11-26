class Rec:
    def __init__(self, replies): self.replies, self.prompts = list(replies), []
    def __call__(self, text):
        self.prompts.append(text); return self.replies.pop(0)

handlers = {"refund": lambda q: "R:" + q, "shipping": lambda q: "S:" + q}
llm = Rec([" Refund\n"])
assert route(llm, "money back please", handlers, lambda q: "D:" + q) == "R:money back please"
assert "refund" in llm.prompts[0] and "shipping" in llm.prompts[0] and "money back please" in llm.prompts[0]
assert route(Rec(["shipping"]), "where is it", handlers, lambda q: "D:" + q) == "S:where is it"
assert route(Rec(["I think this is about billing"]), "hm", handlers, lambda q: "D:" + q) == "D:hm"

llm = Rec(["outline", "draft", "final"])
out, n = chain(llm, ["Outline: {input}", "Write from: {input}", "Polish: {input}"], "topic")
assert (out, n) == ("final", 3) and llm.prompts == ["Outline: topic", "Write from: outline", "Polish: draft"]

llm = Rec(["bad outline", "draft"]); seen = []
out, n = chain(llm, ["Outline: {input}", "Write from: {input}"], "topic", gate=lambda i, o: (seen.append((i, o)), "bad" not in o)[1])
assert (out, n) == ("bad outline", 1) and len(llm.prompts) == 1 and seen == [(0, "bad outline")]
print("ok")
