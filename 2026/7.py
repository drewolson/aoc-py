import re
import sys

import z3

solver = z3.Solver()

consts = {}


def get_or_const(key):
    if key in consts:
        return consts[key]
    else:
        p = z3.Real(key)
        consts[key] = p
        return p


for line in sys.stdin:
    line.rstrip()

    match = re.search(r"([a-zA-Z]+) is at ([+-]?\d+),([+-]?\d+)", line)
    if match:
        a = match.group(1)
        x = int(match.group(2))
        y = int(match.group(3))

        a_x = get_or_const(f"{a}_x")
        a_y = get_or_const(f"{a}_y")

        solver.add(a_x == x)
        solver.add(a_y == y)

        continue

    match = re.search(r"([a-zA-Z]+) is ([+-]?\d+),([+-]?\d+) from ([a-zA-Z]+)", line)
    if match:
        a = match.group(1)
        x = int(match.group(2))
        y = int(match.group(3))
        b = match.group(4)

        a_x = get_or_const(f"{a}_x")
        a_y = get_or_const(f"{a}_y")
        b_x = get_or_const(f"{b}_x")
        b_y = get_or_const(f"{b}_y")

        solver.add(a_x == b_x + x)
        solver.add(a_y == b_y + y)

        continue

    match = re.search(r"([a-zA-Z]+) is between ([a-zA-Z]+) and ([a-zA-Z]+)", line)
    if match:
        k = match.group(1)
        a = match.group(2)
        b = match.group(3)

        k_x = get_or_const(f"{k}_x")
        k_y = get_or_const(f"{k}_y")
        a_x = get_or_const(f"{a}_x")
        a_y = get_or_const(f"{a}_y")
        b_x = get_or_const(f"{b}_x")
        b_y = get_or_const(f"{b}_y")

        solver.add(k_x == (a_x + b_x) / 2)
        solver.add(k_y == (a_y + b_y) / 2)

        continue

if solver.check() == z3.sat:
    m = solver.model()

    print((m[get_or_const("SHOVEL_x")], m[get_or_const("SHOVEL_y")]))

    print((m[get_or_const("X_x")], m[get_or_const("X_y")]))
