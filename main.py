# Minimum Spanning Tree Blitz — fast exact Kruskal solver.
#
# Reads the single graph file in /input/<id>.in and writes the total
# weight of a minimum spanning tree (or -1 when the graph is not
# connected) to /output/<id>.out.  Pure Python 3.13 standard library.
#
# Algorithm: Kruskal with union-find (path halving + union by size).
# Input is parsed in bulk (bytes -> split -> map(int, ...)) and the
# edges are sorted as (weight, u, v) tuples, so the sort key is the
# weight and equal weights keep a deterministic order.  All arithmetic
# is exact Python integers: weights run to 2**62 - 1 and totals can
# pass 2**63, so no floats and no fixed-width integers anywhere.

import os


def solve(in_path, out_path):
    with open(in_path, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    n = nums[0]
    m = nums[1]
    # Edge triples start at index 2: u, v, w per edge.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = list(zip(ws, us, vs))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        # Find with path halving, inlined for speed.
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break
    answer = total if taken == need else -1
    with open(out_path, "w") as fh:
        fh.write(str(answer) + "\n")


def main():
    # The grader mounts the case input at /input and the output at
    # /output, and passes those paths in MAKEFUN_INPUT_DIR /
    # MAKEFUN_OUTPUT_DIR (on a containerized driver they are the
    # literal /input and /output; on the process driver they are the
    # host directories).  Default to the container paths.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    in_name = names[0]
    stem = in_name[:-3]
    os.makedirs(out_dir, exist_ok=True)
    solve(os.path.join(in_dir, in_name), os.path.join(out_dir, stem + ".out"))


if __name__ == "__main__":
    main()
