# problem: https://judge.yosupo.jp/problem/static_range_sum_with_upper_bound
# include: algorithm_library/python/techniques/TupleSort.py
# include: algorithm_library/python/data_structure/BIT.py


def main():
    n, q = map(int, readline().split())
    a = list(map(int, readline().split()))
    events = [(val, 0, i, 0, 0) for i, val in enumerate(a)]
    for i in range(q):
        l, r, x = map(int, readline().split())
        events.append((x, 1, l, r, i))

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
        print("\n".join(f"{ans_cnt[i]} {ans_sum[i]}" for i in range(q)))


if __name__ == "__main__":
    main()
