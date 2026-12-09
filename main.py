"""Shortest Path Blitz — multi-source Dijkstra, pure stdlib.

Reads the single case file in /input (<id>.in) and writes the answers
(one per query, in input order) to /output/<id>.out.

Queries are grouped by source; one Dijkstra run per distinct source,
stopping as soon as every target asked from that source is settled.
Weights are non-negative integers (up to 1e12), so Dijkstra with a
binary heap gives exact integer distances; s == t answers 0, and a
target never reached answers -1.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_dir = "/input"
    in_name = os.listdir(in_dir)[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    in_path = os.path.join(in_dir, in_name)

    with open(in_path, "rb") as f:
        tokens = f.read().split()
    # One C-level pass converts every token; index access beats per-token
    # int() calls in Python loops on the largest cases (~280k numbers).
    nums = list(map(int, tokens))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    p = 3

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[p]
        v = nums[p + 1]
        w = nums[p + 2]
        p += 3
        adj[u].append((v, w))

    answers = [-1] * q
    # Group query indices by source; targets of one source share a run.
    by_source = {}
    for idx in range(q):
        s = nums[p]
        t = nums[p + 1]
        p += 2
        if s == t:
            answers[idx] = 0
        elif s in by_source:
            by_source[s].append((t, idx))
        else:
            by_source[s] = [(t, idx)]

    if m and by_source:
        for s, qlist in by_source.items():
            _dijkstra(s, qlist, adj, n, answers)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, case_id + ".out")
    with open(out_path, "w") as f:
        f.write("\n".join(str(a) for a in answers))
        f.write("\n")


def _dijkstra(s, qlist, adj, n, answers):
    # Targets still unsettled: node -> list of query indices, plus a
    # bytearray flag so the per-pop "is this a wanted target?" test is a
    # cheap index instead of a hash lookup.
    pending = {}
    wanted = bytearray(n)
    for t, idx in qlist:
        if wanted[t]:
            pending[t].append(idx)
        else:
            wanted[t] = 1
            pending[t] = [idx]
    remaining = len(pending)

    dist = [INF] * n
    dist[s] = 0
    heap = [(0, s)]
    heappop_local = heappop
    heappush_local = heappush
    while heap and remaining:
        d, u = heappop_local(heap)
        if d != dist[u]:
            continue
        if wanted[u]:
            wanted[u] = 0
            for idx in pending.pop(u):
                answers[idx] = d
            remaining -= 1
            if remaining == 0:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heappush_local(heap, (nd, v))


if __name__ == "__main__":
    main()
