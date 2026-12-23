# problem: https://judge.yosupo.jp/problem/static_range_sum_with_upper_bound
# include: algorithm_library/codon/techniques/TupleSort.py
# include: algorithm_library/codon/data_structure/BIT.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    a = ms()
    events: list[tuple[int, int, int, int, int]] = [
        (a[i], 0, i, 0, 0) for i in range(n)
    ]
    for i in range(q):
        qr = ms()
        events.append((qr[2], 1, qr[0], qr[1], i))

    cnt_bit = BIT([0] * n)
    sum_bit = BIT([0] * n)
    ans_cnt = [0] * q
    ans_sum = [0] * q
    for val, kind, v0, v1, idx in tuple_sort(events, 2):
        if kind == 0:
            cnt_bit.add(v0, 1)
            sum_bit.add(v0, val)
        else:
            ans_cnt[idx] = cnt_bit.prod(v0, v1)
            ans_sum[idx] = sum_bit.prod(v0, v1)

    if q:
        sys.stdout.write(
            "\n".join([f"{ans_cnt[i]} {ans_sum[i]}" for i in range(q)]) + "\n"
        )


if __name__ == "__main__":
    main()
