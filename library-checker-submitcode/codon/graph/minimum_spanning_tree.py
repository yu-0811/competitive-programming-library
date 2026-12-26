# problem: https://judge.yosupo.jp/problem/minimum_spanning_tree
# include: algorithm_library/codon/graph/UnionFind.py
# include: algorithm_library/codon/techniques/TupleSort.py


def main():
    nm = ms()
    n, m = nm[0], nm[1]
    edges: list[tuple[int, int, int, int]] = []
    for i in range(m):
        e = ms()
        edges.append((e[2], e[0], e[1], i))

    uf = UnionFind(n)
    total = 0
    chosen: list[str] = []
    for c, u, v, idx in tuple_sort(edges, 1):
        if not uf.isSame(u, v):
            uf.union(u, v)
            total += c
            chosen.append(str(idx))
            if uf.group_count() == 1:
                break

    sys.stdout.write(f"{total}\n")
    sys.stdout.write(" ".join(chosen) + "\n")


if __name__ == "__main__":
    main()
