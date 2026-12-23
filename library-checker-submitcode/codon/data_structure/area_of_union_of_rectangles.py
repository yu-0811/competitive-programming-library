# problem: https://judge.yosupo.jp/problem/area_of_union_of_rectangles
# include: algorithm_library/codon/data_structure/LazySegtree.py
# include: algorithm_library/codon/techniques/TupleSort.py
from bisect import bisect_left


def combine(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    if left[0] < right[0]:
        return left
    if right[0] < left[0]:
        return right
    return left[0], left[1] + right[1]


def mapping(f: int, v: tuple[int, int]) -> tuple[int, int]:
    return v[0] + f, v[1]


def composition(f: int, g: int) -> int:
    return f + g


def main():
    n = ii()
    rects: list[tuple[int, int, int, int]] = []
    ys: list[int] = []
    for _ in range(n):
        r = ms()
        rects.append((r[0], r[1], r[2], r[3]))
        ys.append(r[1])
        ys.append(r[3])

    ys = sorted(set(ys))
    m = len(ys) - 1
    if m <= 0:
        sys.stdout.write("0\n")
        return

    events: list[tuple[int, int, int, int]] = []
    for l, d, r, u in rects:
        di = bisect_left(ys, d)
        ui = bisect_left(ys, u)
        events.append((l, 1, di, ui))
        events.append((r, -1, di, ui))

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

    sys.stdout.write(f"{ans}\n")


if __name__ == "__main__":
    main()
