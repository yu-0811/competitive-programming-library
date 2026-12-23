# problem: https://judge.yosupo.jp/problem/bipartitematching
# include: algorithm_library/codon/graph/hopcroft_karp.py


def main():
    nme = ms()
    n, m, e = nme[0], nme[1], nme[2]
    g: list[list[int]] = [[] for _ in range(n)]
    for _ in range(e):
        uv = ms()
        g[uv[0]].append(uv[1])
    p = hopcroft_karp(g, m)
    ans: list[str] = [f"{u} {v}" for u, v in enumerate(p) if v >= 0]
    sys.stdout.write(f"{len(ans)}\n")
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
