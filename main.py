# Shortest Path Blitz — Python 3.13, stdlib only.
# Single-source shortest path (Dijkstra, binary heap) on a sparse directed
# graph with non-negative weights. One Dijkstra run per distinct query
# source, stopping as soon as that source's targets are all settled.
# Grader mode: read /input/<id>.in, write /output/<id>.out.
# Fallback: read stdin, write stdout. MAKEFUN_INPUT_DIR /
# MAKEFUN_OUTPUT_DIR override the grader directories for local testing.
import os
import sys
from heapq import heappush, heappop

INF = 10 ** 30


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    # Heap ops are called ~200k times on the big tests; local bindings
    # avoid a global lookup on every push/pop.
    push = heappush
    pop = heappop
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    p = 3
    for _ in range(m):
        u, v, w = nums[p], nums[p + 1], nums[p + 2]
        p += 3
        adj[u].append((v, w))
    # Group queries by source: {source: [(target, query_index), ...]}
    by_src = {}
    queries = []
    for i in range(q):
        s, t = nums[p], nums[p + 1]
        p += 2
        queries.append((s, t))
        if s in by_src:
            by_src[s].append((t, i))
        else:
            by_src[s] = [(t, i)]
    ans = [-1] * q
    for src, qlist in by_src.items():
        # Targets still unsettled for this source, and their query indices.
        is_target = bytearray(n)
        target_qs = {}
        remaining = 0
        for t, i in qlist:
            if t == src:
                ans[i] = 0
                continue
            if t not in target_qs:
                target_qs[t] = []
                if not is_target[t]:
                    is_target[t] = 1
                    remaining += 1
            target_qs[t].append(i)
        if remaining == 0:
            continue
        dist = [INF] * n
        dist[src] = 0
        heap = [(0, src)]
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if is_target[u]:
                is_target[u] = 0
                remaining -= 1
                for i in target_qs[u]:
                    ans[i] = d
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
    return "\n".join(str(x) for x in ans) + "\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    files = []
    try:
        files = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))
    except OSError:
        files = []
    if files:
        name = files[0]
        cid = name[:-3]
        with open(os.path.join(input_dir, name), "rb") as fh:
            data = fh.read()
        out = solve(data)
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, cid + ".out"), "w") as fh:
            fh.write(out)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
