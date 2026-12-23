# problem: https://judge.yosupo.jp/problem/static_range_frequency
# include: algorithm_library/codon/techniques/TupleSort.py


def main():
    nq = ms()
    q = nq[1]
    events: list[tuple[int, int, int]] = [(x, i, 0) for i, x in enumerate(ms())]
    for i in range(q):
        qr = ms()
        l, r, x = qr[0], qr[1], qr[2]
        # 同じ値・位置では、出現を数える前に区間端での累積個数を記録する。
        events.append((x, l, ~(2 * i)))
        events.append((x, r, ~(2 * i + 1)))

    prefix = [0] * (2 * q)
    prev = -1
    count = 0
    for x, _, event in tuple_sort(events):
        if x != prev:
            prev = x
            count = 0
        if event < 0:
            prefix[~event] = count
        else:
            count += 1
    ans = [str(prefix[i + 1] - prefix[i]) for i in range(0, 2 * q, 2)]
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
