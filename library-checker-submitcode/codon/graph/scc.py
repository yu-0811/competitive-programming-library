# problem: https://judge.yosupo.jp/problem/scc
# include: algorithm_library/codon/graph/SCC.py


def main():
    nm = ms()
    N, M = nm[0], nm[1]
    edges: list[tuple[int, int]] = []
    for _ in range(M):
        uv = ms()
        edges.append((uv[0], uv[1]))
    groups, _ = scc_dag(N, edges)
    ans: list[str] = [str(len(groups))]
    for group in groups:
        ans.append(f"{len(group)} " + " ".join(str(x) for x in group))
    sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
