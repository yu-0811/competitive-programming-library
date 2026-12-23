# problem: https://judge.yosupo.jp/problem/tree_path_composite_sum
# include: algorithm_library/codon/graph/Rerooting.py


def main():
    N = ii()
    values = ms()
    g: list[list[tuple[int, tuple[int, int]]]] = [[] for _ in range(N)]
    for _ in range(N - 1):
        e = ms()
        u, v, b, c = e[0], e[1], e[2], e[3]
        g[u].append((v, (b, c)))
        g[v].append((u, (b, c)))

    def merge(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return (a[0] + b[0]) % mod, a[1] + b[1]

    def add_vertex(x: tuple[int, int], v: int) -> tuple[int, int]:
        return (x[0] + values[v]) % mod, x[1] + 1

    def add_edge(x: tuple[int, int], weight: tuple[int, int]) -> tuple[int, int]:
        return (weight[0] * x[0] + weight[1] * x[1]) % mod, x[1]

    ans = rerooting(g, (0, 0), merge, add_vertex, add_edge, return_subtrees=False)
    sys.stdout.write(" ".join(str(x[0]) for x in ans) + "\n")


if __name__ == "__main__":
    main()
