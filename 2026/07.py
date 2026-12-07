import re
import sys

import z3

solver = z3.Solver()

reals = {}


def get_real(key):
    if key in reals:
        return reals[key]
    else:
        r = z3.Real(key)
        reals[key] = r
        return r


for line in sys.stdin:
    line.rstrip()

    match = re.search(r"([a-zA-Z]+) is at ([+-]?\d+),([+-]?\d+)", line)
    if match:
        a = match.group(1)
        x = int(match.group(2))
        y = int(match.group(3))

        a_x = get_real(f"{a}_x")
        a_y = get_real(f"{a}_y")

        solver.add(a_x == x)
        solver.add(a_y == y)

        continue

    match = re.search(r"([a-zA-Z]+) is ([+-]?\d+),([+-]?\d+) from ([a-zA-Z]+)", line)
    if match:
        a = match.group(1)
        x = int(match.group(2))
        y = int(match.group(3))
        b = match.group(4)

        a_x = get_real(f"{a}_x")
        a_y = get_real(f"{a}_y")
        b_x = get_real(f"{b}_x")
        b_y = get_real(f"{b}_y")

        solver.add(a_x == b_x + x)
        solver.add(a_y == b_y + y)

        continue

    match = re.search(r"([a-zA-Z]+) is between ([a-zA-Z]+) and ([a-zA-Z]+)", line)
    if match:
        k = match.group(1)
        a = match.group(2)
        b = match.group(3)

        k_x = get_real(f"{k}_x")
        k_y = get_real(f"{k}_y")
        a_x = get_real(f"{a}_x")
        a_y = get_real(f"{a}_y")
        b_x = get_real(f"{b}_x")
        b_y = get_real(f"{b}_y")

        solver.add(k_x == (a_x + b_x) / 2)
        solver.add(k_y == (a_y + b_y) / 2)

        continue

if solver.check() == z3.sat:
    m = solver.model()

    print((m[get_real("SHOVEL_x")], m[get_real("SHOVEL_y")]))

    print((m[get_real("X_x")], m[get_real("X_y")]))
