# problem: https://judge.yosupo.jp/problem/static_range_mode_query
# include: algorithm_library/codon/techniques/Compression.py


def main():
    nq = ms()
    n, q = nq[0], nq[1]
    a = ms()
    if q == 0:
        return
    comp = compression(a)
    m = max(comp) + 1
    orig = [0] * m
    for i in range(n):
        orig[comp[i]] = a[i]

    block = max(1, n // max(1, int(q ** 0.5)))
    num_blocks = (n + block - 1) // block
    buckets: list[list[tuple[int, int, int]]] = [[] for _ in range(num_blocks)]
    ans_val = [0] * q
    ans_cnt = [0] * q
    freq = [0] * m

    for qi in range(q):
        lr = ms()
        l, r = lr[0], lr[1]
        bl = l // block
        border = (bl + 1) * block
        if r <= border:
            best_c = 0
            best_v = 0
            for i in range(l, r):
                v = comp[i]
                c = freq[v] + 1
                freq[v] = c
                if c > best_c:
                    best_c = c
                    best_v = v
            for i in range(l, r):
                freq[comp[i]] = 0
            ans_val[qi] = orig[best_v]
            ans_cnt[qi] = best_c
        else:
            buckets[bl].append((r, l, qi))

    for bl in range(num_blocks):
        qs = buckets[bl]
        if not qs:
            continue
        qs.sort()
        border = (bl + 1) * block
        cur_r = border
        best_c = 0
        best_v = 0
        for r, l, qi in qs:
            while cur_r < r:
                v = comp[cur_r]
                c = freq[v] + 1
                freq[v] = c
                if c > best_c:
                    best_c = c
                    best_v = v
                cur_r += 1
            tmp_c = best_c
            tmp_v = best_v
            for i in range(l, border):
                v = comp[i]
                c = freq[v] + 1
                freq[v] = c
                if c > tmp_c:
                    tmp_c = c
                    tmp_v = v
            ans_val[qi] = orig[tmp_v]
            ans_cnt[qi] = tmp_c
            for i in range(l, border):
                freq[comp[i]] -= 1
        for i in range(border, cur_r):
            freq[comp[i]] = 0

    sys.stdout.write(
        "\n".join([f"{ans_val[i]} {ans_cnt[i]}" for i in range(q)]) + "\n"
    )


if __name__ == "__main__":
    main()
