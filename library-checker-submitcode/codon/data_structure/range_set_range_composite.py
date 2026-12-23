# problem: https://judge.yosupo.jp/problem/range_set_range_composite
# include: algorithm_library/codon/data_structure/LazySegtree.py


pow_a = [0] * 21
pow_b = [0] * 21
cache_state = [-2, -2, 0]


def combine(left: tuple[int, int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:
    a1, b1, l1 = left
    a2, b2, l2 = right
    return a2 * a1 % mod, (a2 * b1 + b2) % mod, l1 + l2


def mapping(f: tuple[int, int], v: tuple[int, int, int]) -> tuple[int, int, int]:
    c, d = f
    if c == -1:
        return v
    length = v[2]
    if length == 0:
        return 1, 0, 0
    if length == 1:
        return c, d, 1
    if c != cache_state[0] or d != cache_state[1]:
        cache_state[0] = c
        cache_state[1] = d
        pow_a[0] = c
        pow_b[0] = d
        cache_state[2] = 0
    need = 0
    tmp = length >> 1
    while tmp:
        need += 1
        tmp >>= 1
    cmax = cache_state[2]
    while cmax < need:
        pa = pow_a[cmax]
        pb = pow_b[cmax]
        cmax += 1
        pow_a[cmax] = pa * pa % mod
        pow_b[cmax] = (pa * pb + pb) % mod
    cache_state[2] = cmax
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


def composition(f: tuple[int, int], g: tuple[int, int]) -> tuple[int, int]:
    return g if f[0] == -1 else f


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    values: list[tuple[int, int, int]] = []
    for _ in range(n):
        ab = ms()
        values.append((ab[0], ab[1], 1))
    tree = lazy_segtree(values, combine, (1, 0, 0), mapping, composition, (-1, 0))
    ans: list[str] = []
    for _ in range(q):
        qr = ms()
        if qr[0] == 0:
            tree.apply(qr[1], qr[2], (qr[3], qr[4]))
        else:
            a, b, _ = tree.prod(qr[1], qr[2])
            ans.append(str((a * qr[3] + b) % mod))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
