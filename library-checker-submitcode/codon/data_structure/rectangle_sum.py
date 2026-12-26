# problem: https://judge.yosupo.jp/problem/rectangle_sum
# include: algorithm_library/codon/techniques/TupleSort.py
# include: algorithm_library/codon/data_structure/BIT.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    events = List[tuple[int, int, int, int, int]](n + 2 * q)
    ys = List[int](n + 2 * q)
    for i in range(n):
        p = ms()
        x, y, w = p[0], p[1], p[2]
        ys.append(y)
        events.append((x, 1, i, w, 0))
    for i in range(q):
        qr = ms()
        l, d, r, u = qr[0], qr[1], qr[2], qr[3]
        j = len(ys)
        ys.append(d)
        ys.append(u)
        events.append((l, 0, j, i, -1))
        events.append((r, 0, j, i, 1))

    # 点とクエリの両端をまとめて圧縮する。区間は [ranks[j], ranks[j + 1])。
    ranks, values = radix_compression(ys)
    bit = BIT([0] * len(values))
    ans = [0] * q
    # x が同じなら点の追加より先に区間和を求め、x 未満の点だけを数える。
    for _, kind, j, value, sign in tuple_sort(events, 2):
        if kind:
            bit.add(ranks[j], value)
        else:
            ans[value] += sign * bit.prod(ranks[j], ranks[j + 1])
    if ans:
        sys.stdout.write("\n".join([str(x) for x in ans]) + "\n")


if __name__ == "__main__":
    main()
