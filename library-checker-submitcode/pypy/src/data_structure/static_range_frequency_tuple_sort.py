# problem: https://judge.yosupo.jp/problem/static_range_frequency
# include: algorithm_library/python/techniques/TupleSort.py


def main():
    _, q = map(int, readline().split())
    events = [(x, i, 0) for i, x in enumerate(map(int, readline().split()))]
    for i in range(q):
        l, r, x = map(int, readline().split())
        # 同じ値・位置では、出現を数える前に区間端での累積個数を記録する。
        events.append((x, l, ~(2 * i)))
        events.append((x, r, ~(2 * i + 1)))

    prefix = [0] * (2 * q)
    prev = -1
    for x, _, event in tuple_sort(events):
        if x != prev:
            prev = x
            count = 0
        if event < 0:
            prefix[~event] = count
        else:
            count += 1
    ans = [str(prefix[i + 1] - prefix[i]) for i in range(0, 2 * q, 2)]
    sys.stdout.write("\n".join(ans) + ("\n" if ans else ""))


if __name__ == "__main__":
    main()
