# %%
from functools import reduce
from itertools import product

with open("input/day05", "r") as f:
    line = next(filter(lambda x: x != "", f.read().split("\n")))
bs = [b.strip("[]") for b in line.split(" ")]


def press_button(v: str, button: str) -> str:
    if button == "bksp":  # [bksp]
        out = "0" if len(v) == 1 else v[:-1]
    elif button == "oct":  # [oct]
        out = f"{int(v):o}"
    elif button[0] == "/":  # [/A]
        out = str(int(v) // int(button[1:]))
    elif button[0] == "*":  # [*A]
        out = str(int(v) * int(button[1:]))
    elif "->" in button:  # [A->B]
        out = v.replace(*button.split("->"))
    else:  # [A]
        out = button if v == "0" else v + button
    if len(out) > 4:
        return v
    return out


# %%
rs = set([int(reduce(press_button, p, "0")) for p in product(bs, repeat=3)])
print(sum(rs))

# %%
while True:
    new_rs = rs.copy()
    for i in rs:
        for b in bs:
            out = press_button(str(i), b)
            if int(out) != i:
                new_rs.add(int(out))
    if len(new_rs) == len(rs):
        break
    rs = new_rs
print(sum(rs))

# %%
