# problem: https://judge.yosupo.jp/problem/predecessor_problem
# include: algorithm_library/codon/data_structure/BIT.py


def main():
    nq = ms()
    N, Q = nq[0], nq[1]
    raw = input()
    T: list[u8] = [u8(1) if raw[i] == "1" else u8(0) for i in range(N)]
    bit = RangeAddBIT(N)
    l = 0
    for r in range(N + 1):
        if r == N or T[r] == u8(0):
            if l < r:
                bit.rangeadd(l, r, 1)
            l = r + 1
    ans: list[str] = []
    for _ in range(Q):
        q = ms()
        t, k = q[0], q[1]
        if t < 2:
            value = 1 - t
            if int(T[k]) != value:
                bit.rangeadd(k, k + 1, 2 * value - 1)
                T[k] = u8(value)
        elif t == 2:
            ans.append("1" if T[k] != u8(0) else "0")
        elif t == 3:
            x = bit.lower_bound(bit._sum(k) + 1)
            ans.append(str(x if x < N else -1))
        else:
            w = bit._sum(k + 1)
            ans.append(str(bit.lower_bound(w) if w else -1))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
