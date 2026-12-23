# problem: https://judge.yosupo.jp/problem/bipartitematching
# include: algorithm_library/codon/graph/maxflow.py


def main():
    lrm = ms()
    L, R, M = lrm[0], lrm[1], lrm[2]
    source, sink = L + R, L + R + 1
    flow = maximum_flow(L + R + 2)
    edges: list[tuple[int, int, maxflow_edge]] = []
    for _ in range(M):
        uv = ms()
        u, v = uv[0], uv[1]
        flow.add_edge(u, L + v, 1)
        edges.append((u, v, flow.G[u][-1]))
    for u in range(L):
        flow.add_edge(source, u, 1)
    for v in range(R):
        flow.add_edge(L + v, sink, 1)
    ans: list[str] = [str(flow.maxflow(source, sink))]
    for u, v, edge in edges:
        if edge.cap == 0:
            ans.append(f"{u} {v}")
    sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
