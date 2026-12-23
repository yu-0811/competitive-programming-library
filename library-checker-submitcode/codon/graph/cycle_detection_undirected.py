# problem: https://judge.yosupo.jp/problem/cycle_detection_undirected
# include: algorithm_library/codon/graph/cycle_detect.py


def main():
    nm = ms()
    N, M = nm[0], nm[1]
    edges: list[tuple[int, int]] = []
    for _ in range(M):
        uv = ms()
        edges.append((uv[0], uv[1]))
    vertices, edge_ids = cycle_detect(N, edges)
    if not vertices:
        sys.stdout.write("-1\n")
        return
    sys.stdout.write(
        f"{len(vertices)}\n"
        + " ".join(str(x) for x in vertices)
        + "\n"
        + " ".join(str(x) for x in edge_ids)
        + "\n"
    )


if __name__ == "__main__":
    main()
