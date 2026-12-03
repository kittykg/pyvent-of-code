# %%
import numpy as np
from itertools import combinations

with open("input/day03", "r") as f:
    lines = list(filter(lambda x: x != "", f.read().split("\n")))
grid = np.array([list(l) for l in lines])
max_x, max_y = grid.shape
tree_locs = np.where(grid == "#")
tree_locs = [(int(x), int(y)) for x, y in zip(tree_locs[0], tree_locs[1])]


def valid_tree(x, y):
    return 0 <= x < max_x and 0 <= y < max_y and grid[x, y] == "#"


# %%
square_part_1 = set()
squares_part_2 = set()

for (tx1, ty1), (tx2, ty2) in combinations(tree_locs, 2):
    x1, y1 = tx1, ty1
    x2, y2 = tx2, ty2
    dx, dy = x2 - x1, y2 - y1
    x3, y3 = x2 + dy, y2 - dx
    x4, y4 = x3 - dx, y3 - dy

    corners = [(x1, y1), (x2, y2), (x3, y3), (x4, y4)]
    if all(valid_tree(c[0], c[1]) for c in corners):
        if x1 == x2 or y1 == y2:
            square_part_1.add(frozenset(corners))
        squares_part_2.add(frozenset(corners))

print(len(square_part_1))
print(len(squares_part_2))

#  %%
