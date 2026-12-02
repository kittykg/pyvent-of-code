# %%
from collections import Counter

with open("input/day02", "r") as f:
    full_command = next(filter(lambda x: x != "", f.read().split("\n")))
base = "roygbv"


# %%
def compute_distance(curr_col: str, c: str):
    curr_idx = base.index(curr_col)
    next_idx = base.index(c)
    if curr_idx < next_idx:
        return next_idx - curr_idx
    else:
        return len(base) - curr_idx + next_idx


curr_col = base[0]
d = 0
for c in full_command:
    d += compute_distance(curr_col, c)
    curr_col = c
print(d)

# %%
counter = Counter(full_command)
order = base[:1] + base[:0:-1]
curr_col = base[0]
d = 0
for c in order:
    if c not in counter:
        continue
    d += compute_distance(curr_col, c) + (counter[c] - 1) * len(base)
    curr_col = c

print(d)

# %%
