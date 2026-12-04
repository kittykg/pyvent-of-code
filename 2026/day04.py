# %%
from itertools import product
from collections import Counter
from tqdm import tqdm

with open("input/day04", "r") as f:
    lines = list(filter(lambda x: x != "", f.read().split("\n")))


def is_repeat(substring: str, full_string: str) -> bool:
    m = len(full_string) // len(substring)
    n = len(full_string) % len(substring)
    return substring * m + substring[:n] == full_string


def fill_string(s: str, product: tuple[str, ...]) -> str:
    j = 0
    filled_string = ""
    for i in range(len(s)):
        if s[i] == "?":
            filled_string += product[j]
            j += 1
        else:
            filled_string += s[i]
    return filled_string


def find_shortest_substring(full_string: str, colours: list[str]) -> str | None:
    for i in range(1, len(full_string) + 1):
        for candidate in product(colours, repeat=i):
            candidate_string = "".join(candidate)
            if is_repeat(candidate_string, full_string):
                return candidate_string
    return None


total = 0
results = []
for s in tqdm(lines):
    if s == "?" * len(s):
        results.append("i")
        total += 1
        continue

    counter = Counter(s)
    if counter["?"] == 0:
        ss = find_shortest_substring(s, counter.keys())
        results.append(ss)
        total += len(ss)
        continue

    colours = list(counter.keys())
    colours.remove("?")
    candidates = []
    for p in product(colours, repeat=counter["?"]):
        filled_s = fill_string(s, p)
        ss = find_shortest_substring(filled_s, colours)
        if ss is not None:
            candidates.append(ss)

    min_length = min(len(c) for c in candidates)
    results.append([ss for ss in candidates if len(ss) == min_length])
    total += min_length


# %%
import time

start = time.time()
big_boy = "".join(lines)

for i in range(10, len(big_boy)):
    sub_string = list(big_boy[:i])
    valid = True
    for j in range(i, len(big_boy)):
        if all([c != "?" for c in sub_string]):
            break
        if big_boy[j] != "?":
            k = j % i
            if sub_string[k] != "?" and big_boy[j] != sub_string[k]:
                valid = False
                break
            sub_string[k] = big_boy[j]

    if not valid:
        continue

    for k in range(len(big_boy)):
        if big_boy[k] == "?":
            continue
        p_loc = k % i
        if big_boy[k] != sub_string[p_loc]:
            valid = False
            break

    if valid:
        print(i)
        print(time.time() - start)
        break

# %%
