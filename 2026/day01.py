# %%
with open("input/day01", "r") as f:
    lines = list(filter(lambda x: x != "", f.read().split("\n")))

# %%
from collections import Counter
from functools import reduce

counter = Counter[int](int(l) for l in lines)
print(reduce(lambda x, y: x * y, [n for n, _ in counter.most_common(3)]))

r_counter = Counter[int]({n: -c for n, c in counter.items()})
print(abs(reduce(lambda x, y: x * y, [n for n, _ in r_counter.most_common(3)])))
