# problem: https://judge.yosupo.jp/problem/unionfind_with_potential
# include: algorithm_library/codon/graph/PotentialUnionFind.py


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    uf = PotentialUnionFind(N)
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        t, u, v = q[0], q[1], q[2]
        # Library Checker asks for a[u] - a[v]; dist(x, y) returns a[y] - a[x].
        distance = uf.dist(v, u)
        if t == 0:
            x = q[3]
            if distance == uf.inf:
                uf.union(v, u, x)
                ans.append("1")
            else:
                d = distance % mod
                if d < 0:
                    d += mod
                ans.append("1" if d == x else "0")
        else:
            if distance == uf.inf:
                ans.append("-1")
            else:
                d = distance % mod
                if d < 0:
                    d += mod
                ans.append(str(d))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
