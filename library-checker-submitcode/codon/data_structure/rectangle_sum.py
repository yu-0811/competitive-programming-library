# problem: https://judge.yosupo.jp/problem/rectangle_sum
# include: algorithm_library/codon/techniques/TupleSort.py
# include: algorithm_library/codon/data_structure/BIT.py
from bisect import bisect_left


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    events: list[tuple[int, int, int, int, int, int]] = []
    ys: list[int] = []
    for _ in range(n):
        p = ms()
        x, y, w = p[0], p[1], p[2]
        ys.append(y)
        events.append((x, 1, y, w, 0, 0))
    ys = sorted(set(ys))
    for i in range(q):
        qr = ms()
        l, d, r, u = qr[0], qr[1], qr[2], qr[3]
        a, b = bisect_left(ys, d), bisect_left(ys, u)
        events.append((l, 0, a, b, i, -1))
        events.append((r, 0, a, b, i, 1))

    # x が同じなら点の追加より先に区間和を求め、x 未満の点だけを数える。
    bit = BIT([0] * len(ys))
    ans = [0] * q
    for _, kind, v0, v1, v2, v3 in tuple_sort(events, 2):
        if kind:
            bit.add(bisect_left(ys, v0), v1)
        else:
            ans[v2] += v3 * bit.prod(v0, v1)
    if ans:
        sys.stdout.write("\n".join([str(x) for x in ans]) + "\n")


if __name__ == "__main__":
    main()
