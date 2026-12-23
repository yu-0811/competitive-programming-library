# problem: https://judge.yosupo.jp/problem/area_of_union_of_rectangles
# include: algorithm_library/python/data_structure/LazySegtree.py
# include: algorithm_library/python/techniques/TupleSort.py
from bisect import bisect_left


def main():
    n = int(readline())
    rects = []
    ys = []
    for _ in range(n):
        l, d, r, u = map(int, readline().split())
        rects.append((l, d, r, u))
        ys.append(d)
        ys.append(u)

    ys = sorted(set(ys))
    m = len(ys) - 1
    if m <= 0:
        print(0)
        return

    events = []
    for l, d, r, u in rects:
        di = bisect_left(ys, d)
        ui = bisect_left(ys, u)
        events.append((l, 1, di, ui))
        events.append((r, -1, di, ui))

    def combine(left, right):
        if left[0] < right[0]:
            return left
        if right[0] < left[0]:
            return right
        return left[0], left[1] + right[1]

    def mapping(f, v):
        return v[0] + f, v[1]

    def composition(f, g):
        return f + g

    init = [(0, ys[i + 1] - ys[i]) for i in range(m)]
    tree = lazy_segtree(init, combine, (10**18, 0), mapping, composition, 0)
    total_y = ys[-1] - ys[0]

    ans = 0
    prev_x = 0
    first = True
    for x, delta, di, ui in tuple_sort(events, 1):
        if not first and x > prev_x:
            mn, cnt = tree.prod(0, m)
            covered = total_y - (cnt if mn == 0 else 0)
            ans += covered * (x - prev_x)
        first = False
        prev_x = x
        tree.apply(di, ui, delta)

    print(ans)


if __name__ == "__main__":
    main()
