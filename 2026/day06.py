# %%

import networkx as nx

with open("input/day06", "r") as f:
    lines = list(filter(lambda x: x != "", f.read().split("\n")))


G = nx.Graph()
for l in lines:
    u, vs = l.split("-")
    for v in vs.split(","):
        G.add_edge(u, v)

# %%
rings = []

while len(G.nodes) > 1:
    num_neighbours_nodes = {2: set(), 3: set(), 4: set()}
    for n in G.nodes:
        num_neighbours_nodes[len(list(G.neighbors(n)))].add(n)
    ring = []
    for n in num_neighbours_nodes[2]:
        ring.append(n)
        G.remove_node(n)
    for n in num_neighbours_nodes[3]:
        ring.append(n)
        G.remove_node(n)
    rings.append(ring)

centre = next(iter(G.nodes))
print(f"Centre: {centre}")


# %%
G = nx.Graph()
for l in lines:
    u, vs = l.split("-")
    for v in vs.split(","):
        G.add_edge(u, v)


for i, ring in enumerate(rings):
    if "1" in ring:
        print(f"1 in ring {i}, ring: {len(ring) / 4}")
    if "2" in ring:
        print(f"2 in ring {i}, ring: {len(ring) / 4}")
    if "3" in ring:
        print(f"3 in ring {i}, ring: {len(ring) / 4}")
    if "2026" in ring:
        print(f"2026 in ring {i}, ring: {len(ring) / 4}")

# %%
# Light 1 and light 3 both at ring 4
# Light 1: (47, 30), light 3: (56, 35)
# Light 2 at right 7, coord (29, 59)

# Ring 4, bottom left corner is (56, 30),
# its opposite is (56-32, 30+32) = (24, 62)

# Ring 7, bottom left corner is (56-3, 30+3) = (53, 33),
# its opposite is (53-26, 33+26) = (27, 59)

# Ring 14, bottom left corner is (56-10, 30+10) = (46, 40),
# its opposite is (46-12, 40+12) = (34, 52)


# %%
# Find the corner that light 1 and 3 eventually meet

ring_4_G = G.subgraph(rings[4])


def get_reachable_from_in_steps(start, ring, steps):
    reachable_from_in_steps = set(start)
    for _ in range(steps):
        new_reachable_from_in_steps = reachable_from_in_steps.copy()
        for n in reachable_from_in_steps:
            neighbours = list(ring.neighbors(n))
            new_reachable_from_in_steps.update(neighbours)
        reachable_from_in_steps = new_reachable_from_in_steps
    return reachable_from_in_steps


reachable_from_1_in_9_steps = get_reachable_from_in_steps("1", ring_4_G, 9)
reachable_from_3_in_5_steps = get_reachable_from_in_steps("3", ring_4_G, 5)
intersection = reachable_from_1_in_9_steps.intersection(
    reachable_from_3_in_5_steps
)
print(f"Ring 4 bottom left corner: {intersection}")  # this is 516


# %%
# get its opposite corner
for c in set(rings[4][:4]):
    if c != "516":
        print(f"{c} to 516: {len(nx.shortest_path(ring_4_G, c, "516"))}")
# 509 is the opposite corner of 516

# Get the top left corner of ring 14
print(
    get_reachable_from_in_steps("1", ring_4_G, 32 - 9).intersection(
        set(rings[4][:4])
    )
    - intersection
)
# 178 is the top left corner of ring 14


# %%
# Time to go from ring 4 to ring 14
def go_down_the_corner_from(corner: str, ring_start: int, ring_end: int):
    for i in range(ring_start, ring_end):
        ring_n_G = G.subgraph(rings[i])
        n1, n2 = ring_n_G.neighbors(corner)
        next_left_corner = set(G.neighbors(n1)).intersection(
            set(G.neighbors(n2))
        ) - {corner}
        corner = next_left_corner.pop()
    return corner


ring_14_bot_left_corner = go_down_the_corner_from("516", 4, 14)
ring_14_top_right_corner = go_down_the_corner_from("509", 4, 14)
ring_14_top_left_corner = go_down_the_corner_from("178", 4, 14)

print(
    f"Ring 14 bot left corner: {ring_14_bot_left_corner}, "
    f"top right corner: {ring_14_top_right_corner}, "
    f"top left corner: {ring_14_top_left_corner}"
)
# Be sure these two are actually the corners of ring 14
ring_14_G = G.subgraph(rings[14])
corner_14 = rings[14][:4]
print(corner_14)


# %%
# Recall the bottom left corner of ring 14 is at (46, 40)
# and the top right corner is at (34, 52)

l1 = len(nx.shortest_path(ring_14_G, ring_14_bot_left_corner, "2026")) - 1
l2 = len(nx.shortest_path(ring_14_G, ring_14_top_right_corner, "2026")) - 1
l3 = len(nx.shortest_path(ring_14_G, ring_14_top_left_corner, "2026")) - 1

print(
    f"Len of path from bottom left corner {ring_14_bot_left_corner} to 2026: "
    f"{l1}, bottom left corner coord: (46, 40)"
)  # 455 (46, 40) -> 2026 (x, y): 21
print(
    f"Len of path from top right corner {ring_14_top_right_corner} to 2026: "
    f"{l2}, top right corner coord: (34, 52)"
)  # 629 (34, 52) -> 2026 (x, y): 3
print(
    f"Len of path from top left corner {ring_14_top_left_corner} to 2026: "
    f"{l3}, top left corner coord: ({46 - 12}, 40)"
)  # 539 (34, 40) -> 2026 (x, y): 15


# %%

from sympy import Abs, symbols

x, y = symbols("x y", integer=True)

equations = [
    Abs(46 - x) + Abs(40 - y) - 21,  # 455 to 2026: 21
    Abs(34 - x) + Abs(52 - y) - 3,  # 629 to 2026: 3
    Abs(34 - x) + Abs(40 - y) - 15, # 539 to 2026: 15
]

solutions = [
    (xi, yi)
    for xi in range(0, 100)
    for yi in range(0, 100)
    if all(eq.subs({x: xi, y: yi}) == 0 for eq in equations)
]

print(solutions)

# %%
