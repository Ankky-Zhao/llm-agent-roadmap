count = lambda m: len(m["content"].split())
S = {"role": "system", "content": "s " * 10}
U = {"role": "user", "content": "u " * 10}
def turn(i, n_tools, words=10):
    return [{"role": "assistant", "content": f"a{i} " * words}] + [{"role": "tool", "content": f"t{i} " * words} for _ in range(n_tools)]
t1, t2, t3, t4 = turn(1, 1), turn(2, 2), turn(3, 1), turn(4, 0)
msgs = [S, U] + t1 + t2 + t3 + t4          # 20 + 20 + 30 + 20 + 10 = 100 tokens

assert trim_history(msgs, 100, count) == msgs
assert trim_history(msgs, 99, count) == [S, U] + t2 + t3 + t4
assert trim_history(msgs, 75, count) == [S, U] + t3 + t4, "turn 2 has three messages and is dropped as a whole"
assert trim_history(msgs, 50, count) == [S, U] + t3 + t4
assert trim_history(msgs, 49, count) == [S, U] + t4
assert trim_history(msgs, 5, count) == [S, U], "the head is kept even when it exceeds the budget"
assert trim_history([U] + t1 + t2, 40, count) == [U] + t2, "works without a system message"
out = trim_history(msgs, 100, count); assert out is not msgs
# a small recent turn must not let an older turn slip back in after a larger one was dropped
big = turn(5, 3, words=20)
assert trim_history([S, U] + t1 + big + t4, 55, count) == [S, U] + t4
print("ok")
