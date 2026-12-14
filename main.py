#!/usr/bin/env python3
"""Exact minimum vertex cover solver (revised version).

Reads the only file in /input, writes answers to /output/<id>.out.
Answer per graph = N - size of a maximum independent set (MIS).

Per connected component:
1. Peel vertices of degree <= 1: such a vertex belongs to some MIS,
   so take it and delete it and its (at most one) neighbour. This
   collapses trees/forests and sparse fringes exactly.
2. On the remaining core (minimum degree >= 2) compute the MIS as a
   maximum clique of the complement graph with the classic Tomita
   branch-and-bound: candidates are greedily coloured (in the
   complement) so colour numbers give a tight upper bound, and the
   search expands the highest-colour candidate first.
Both steps are exact; no heuristic result is ever returned.
"""
import os
import sys
from pathlib import Path

sys.setrecursionlimit(10000)


def _max_clique_size(comp_adj, k):
    """Maximum clique size in complement of comp_adj (k x k bitmasks
    over local indices 0..k-1, comp_adj[i] = neighbours in G)."""
    # complement adjacency (no self loops)
    full = (1 << k) - 1
    cadj = [full & ~comp_adj[i] & ~(1 << i) for i in range(k)]
    best = [0]

    # greedy initial clique in complement (min-degree-in-G first)
    P = full
    cnt = 0
    while P:
        bv, bd = -1, 1 << 30
        q = P
        while q:
            lsb = q & -q
            v = lsb.bit_length() - 1
            d = (comp_adj[v] & P).bit_count()
            if d < bd:
                bd, bv = d, v
                if d == 0:
                    break
            q ^= lsb
        cnt += 1
        P &= cadj[bv]
    best[0] = cnt

    def colour_sort(cands):
        """cands: list of vertices. Returns (order, colours) with
        colours non-decreasing, greedy colouring in complement graph."""
        order = []
        colours = []
        uncoloured = list(cands)
        colour = 0
        while uncoloured:
            colour += 1
            avail = list(uncoloured)
            chosen = []
            while avail:
                v = avail.pop()
                chosen.append(v)
                nv = cadj[v]
                avail = [x for x in avail if not (nv >> x) & 1]
            for v in chosen:
                order.append(v)
                colours.append(colour)
                uncoloured.remove(v)
        return order, colours

    def expand(cands, depth):
        if not cands:
            if depth > best[0]:
                best[0] = depth
            return
        order, colours = colour_sort(cands)
        for i in range(len(order) - 1, -1, -1):
            if depth + colours[i] <= best[0]:
                return
            v = order[i]
            nv = cadj[v]
            new = [x for x in order[:i] if (nv >> x) & 1]
            expand(new, depth + 1)

    expand(list(range(k)), 0)
    return best[0]


def _component_cover(adj, comp):
    """Exact MVC size for one connected component (bitmask comp)."""
    verts = []
    q = comp
    while q:
        lsb = q & -q
        verts.append(lsb.bit_length() - 1)
        q ^= lsb
    k = len(verts)
    if k == 1:
        return 0  # single vertex with a self-free edge set: no edges inside a 1-comp from split (isolated handled earlier)
    idx = {v: i for i, v in enumerate(verts)}
    ladj = [0] * k
    for i, v in enumerate(verts):
        nb = adj[v] & comp
        m = 0
        while nb:
            lsb = nb & -nb
            m |= 1 << idx[lsb.bit_length() - 1]
            nb ^= lsb
        ladj[i] = m
    # Peel degree <= 1 vertices (taken into the independent set).
    alive = (1 << k) - 1
    taken = 0
    changed = True
    while changed and alive:
        changed = False
        q = alive
        while q:
            lsb = q & -q
            i = lsb.bit_length() - 1
            d = ladj[i] & alive
            dc = d.bit_count()
            if dc <= 1:
                taken += 1
                alive &= ~lsb
                alive &= ~d
                changed = True
                break
            q ^= lsb
    if not alive:
        alpha = taken
        return k - alpha
    # Remap the core to contiguous indices.
    core = []
    q = alive
    while q:
        lsb = q & -q
        core.append(lsb.bit_length() - 1)
        q ^= lsb
    ck = len(core)
    if ck == 1:
        return k - (taken + 1)
    remap = {old: new for new, old in enumerate(core)}
    cadj_local = [0] * ck
    for new, old in enumerate(core):
        nb = ladj[old] & alive
        m = 0
        while nb:
            lsb = nb & -nb
            m |= 1 << remap[lsb.bit_length() - 1]
            nb ^= lsb
        cadj_local[new] = m
    alpha = taken + _max_clique_size(cadj_local, ck)
    return k - alpha


def solve_one(n, adj):
    if not any(adj):
        return 0
    active = 0
    for v in range(n):
        if adj[v]:
            active |= 1 << v
    total = 0
    remaining = active
    while remaining:
        lsb = remaining & -remaining
        comp = 0
        seen = lsb
        stack = [lsb.bit_length() - 1]
        while stack:
            x = stack.pop()
            comp |= 1 << x
            nb = adj[x] & remaining & ~seen
            while nb:
                l2 = nb & -nb
                seen |= l2
                stack.append(l2.bit_length() - 1)
                nb ^= l2
        total += _component_cover(adj, comp)
        remaining &= ~comp
    return total


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    files = sorted(in_dir.glob("*.in"))
    if not files:
        return
    src = files[0]
    data = list(map(int, src.read_bytes().split()))
    pos = 0
    t = data[pos]; pos += 1
    out = []
    for _ in range(t):
        n = data[pos]; m = data[pos + 1]; pos += 2
        adj = [0] * n
        for _ in range(m):
            u = data[pos]; v = data[pos + 1]; pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve_one(n, adj)))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / (src.stem + ".out")).write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
