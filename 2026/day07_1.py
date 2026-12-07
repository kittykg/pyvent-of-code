# %%
with open("input/day07", "r") as f:
    lines = list(filter(lambda x: x != "", f.read().split("\n")))

known_locations = {}


for l in lines:
    if "is at " in l:
        n, c = l.split(" is at ")
        cx, cy = c.split(",")
        known_locations[n] = (int(cx), int(cy))


def get_dependencies(p: str) -> tuple[str, tuple[int, int]] | list[str]:
    for l in lines:
        if not l.startswith(p + " is "):
            continue
        l_prime = l.removeprefix(p + " is ")
        if "from" in l_prime:
            c, n = l_prime.split(" from ")
            cx, cy = c.split(",")
            return (n, (int(cx), int(cy)))
        else:
            return l_prime.split("between ")[1].split(" and ")


def compute_from(p: str, d: tuple[int, int]) -> tuple[int, int]:
    # call this only if p in known_locations
    sx, sy = known_locations[p]
    return (sx + d[0], sy + d[1])


def compute_between(p1: str, p2: str) -> tuple[int, int]:
    # call this only if p1 and p2 in known_locations
    sx1, sy1 = known_locations[p1]
    sx2, sy2 = known_locations[p2]
    return ((sx1 + sx2) // 2, (sy1 + sy2) // 2)


def compute_coordinates(p: str):
    if p in known_locations:
        return known_locations[p]

    d = get_dependencies(p)

    if isinstance(d, tuple):
        t = d[0]
        if t not in known_locations:
            compute_coordinates(t)
        p_coord = compute_from(*d)
    else:
        p1, p2 = d
        if p1 not in known_locations:
            compute_coordinates(p1)
        if p2 not in known_locations:
            compute_coordinates(p2)
        p_coord = compute_between(p1, p2)

    known_locations[p] = p_coord
    return p_coord


print(compute_coordinates("SHOVEL"))
# %%
