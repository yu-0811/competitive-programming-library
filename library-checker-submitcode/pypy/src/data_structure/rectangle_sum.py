# problem: https://judge.yosupo.jp/problem/rectangle_sum
# include: algorithm_library/python/techniques/TupleSort.py
# include: algorithm_library/python/data_structure/BIT.py:BIT:1


def main():
    n, q = map(int, readline().split())
    events = []
    ys = []
    for _ in range(n):
        x, y, w = map(int, readline().split())
        ys.append(y)
        events.append((x, 1, (y, w)))
    ys = sorted(set(ys))
    for i in range(q):
        l, d, r, u = map(int, readline().split())
        a, b = bisect_left(ys, d), bisect_left(ys, u)
        events.append((l, 0, (a, b, i, -1)))
        events.append((r, 0, (a, b, i, 1)))

    # x が同じなら点の追加より先に区間和を求め、x 未満の点だけを数える。
    bit = BIT([0] * len(ys))
    ans = [0] * q
    for _, kind, data in tuple_sort(events, 2):
        if kind:
            y, w = data
            bit.add(bisect_left(ys, y), w)
        else:
            a, b, i, sign = data
            ans[i] += sign * bit.prod(a, b)
    sys.stdout.write("\n".join(map(str, ans)) + "\n")


if __name__ == "__main__":
    main()
