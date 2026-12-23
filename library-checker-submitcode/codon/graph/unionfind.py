# problem: https://judge.yosupo.jp/problem/unionfind
# include: algorithm_library/codon/graph/UnionFind.py


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    uf = UnionFind(N)
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        t, u, v = q[0], q[1], q[2]
        if t == 0:
            uf.union(u, v)
        else:
            ans.append("1" if uf.isSame(u, v) else "0")
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
