# problem: https://judge.yosupo.jp/problem/range_set_range_composite
# include: algorithm_library/python/data_structure/LazySegtree.py


def main():
    n, q = map(int, readline().split())
    values = []
    for _ in range(n):
        a, b = map(int, readline().split())
        values.append((a, b, 1))

    pow_a = [0] * 21
    pow_b = [0] * 21
    cache_c = -2
    cache_d = -2
    cache_max = 0

    def combine(left, right):
        a1, b1, l1 = left
        a2, b2, l2 = right
        return a2 * a1 % mod, (a2 * b1 + b2) % mod, l1 + l2

    def mapping(f, v):
        nonlocal cache_c, cache_d, cache_max
        c, d = f
        if c == -1:
            return v
        length = v[2]
        if length == 0:
            return 1, 0, 0
        if length == 1:
            return c, d, 1
        if c != cache_c or d != cache_d:
            cache_c = c
            cache_d = d
            pow_a[0] = c
            pow_b[0] = d
            cache_max = 0
        need = length.bit_length() - 1
        while cache_max < need:
            pa = pow_a[cache_max]
            pb = pow_b[cache_max]
            cache_max += 1
            pow_a[cache_max] = pa * pa % mod
            pow_b[cache_max] = (pa * pb + pb) % mod
        if (length & (length - 1)) == 0:
            return pow_a[need], pow_b[need], length
        ra, rb = 1, 0
        k = length
        bit = 0
        while k:
            if k & 1:
                pa = pow_a[bit]
                pb = pow_b[bit]
                ra = pa * ra % mod
                rb = (pa * rb + pb) % mod
            k >>= 1
            bit += 1
        return ra, rb, length

    def composition(f, g):
        return g if f[0] == -1 else f

    tree = lazy_segtree(values, combine, (1, 0, 0), mapping, composition, (-1, 0))
    ans = []
    for _ in range(q):
        query = list(map(int, readline().split()))
        if query[0] == 0:
            tree.apply(query[1], query[2], (query[3], query[4]))
        else:
            a, b, _ = tree.prod(query[1], query[2])
            ans.append(str((a * query[3] + b) % mod))
    if ans:
        print("\n".join(ans))


if __name__ == "__main__":
    main()
