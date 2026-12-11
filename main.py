"""Minimum spanning tree solver (Kruskal + union-find, exact integers).

Reads one graph from /input/<id>.in (the only file in /input) and writes the
total weight of its minimum spanning tree, or -1 when the graph is not
connected, to /output/<id>.out. Standard input and standard output are not
used. Python 3.13, standard library only.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Return the MST total weight (int) or -1 for a disconnected graph."""
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = sorted(zip(ws, us, vs))

    parent = list(range(n))
    size = [1] * n

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    in_path = os.path.join(INPUT_DIR, names[0])
    with open(in_path, "rb") as f:
        data = f.read()
    answer = solve(data)
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]
    out_path = os.path.join(OUTPUT_DIR, case_id + ".out")
    with open(out_path, "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
