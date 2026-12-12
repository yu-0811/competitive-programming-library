from operator import itemgetter


def tuple_sort(a, k=None):
    """同じ長さの2・3要素タプルを先頭 k 成分の辞書順で安定ソートし、a 自身を返す。
    k 省略時は全成分。整数キーは PyPy 向けの基数ソートで処理する。
    """
    n = len(a)
    if not n:
        return a
    m = len(a[0])
    if k is None:
        k = m
    if not 1 <= k <= m:
        raise ValueError("k must be between 1 and the tuple length")

    def builtin_sort():
        if k == m:
            a.sort()
        else:
            a.sort(key=itemgetter(*range(k)))
        return a

    if n < 1024:
        return builtin_sort()

    # 下位 s ビットに元の添字、残りにキーの一部を入れて符号付き64ビットに収める。
    s = (n - 1).bit_length()
    mask = (1 << s) - 1
    width = 63 - s
    p, q = list(range(n)), [0] * n
    for j in range(k - 1, -1, -1):
        v = [t[j] for t in a]
        lo = hi = v[0]
        for x in v:
            if type(x) is not int:
                return builtin_sort()
            lo = min(lo, x)
            hi = max(hi, x)

        # 最小値を引いて負数にも対応。広いキーは下位から width ビットずつ処理する。
        bits = (hi - lo).bit_length()
        for off in range(0, bits, width):
            size = min(width, bits - off)
            part = (1 << size) - 1
            for i, z in enumerate(p):
                idx = z & mask
                key = ((v[idx] - lo) >> off) & part
                p[i] = (key << s) | idx

            # 各桁を安定に数え上げソート。添字は比較に使わない。
            for d in range(0, size, 11):
                shift = s + d
                base = 1 << min(11, size - d)
                digit = base - 1
                cnt = [0] * base
                for z in p:
                    cnt[(z >> shift) & digit] += 1
                pos = 0
                for i, c in enumerate(cnt):
                    cnt[i] = pos
                    pos += c
                for z in p:
                    b = (z >> shift) & digit
                    q[cnt[b]] = z
                    cnt[b] += 1
                p, q = q, p
    a[:] = [a[z & mask] for z in p]
    return a
