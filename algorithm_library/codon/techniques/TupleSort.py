import internal.static as _tuple_sort_static


def _tuple_sort_u64_bit_length(x: u64) -> int:
    if (x >> u64(63)) != u64(0):
        return 64
    return 64 - int(x).__ctlz__()


def _tuple_sort_radix(
    p: list[int], q: list[int], keys: list[u64]
) -> tuple[list[int], list[int]]:
    n = len(p)
    lo = keys[0]
    hi = keys[0]
    for x in keys:
        if x < lo:
            lo = x
        if x > hi:
            hi = x
    span = hi - lo
    if span == u64(0):
        return p, q
    bits = _tuple_sort_u64_bit_length(span)
    pk = [keys[idx] - lo for idx in p]
    qk = [u64(0)] * n
    d = 0
    while d < bits:
        w = 11 if bits - d >= 11 else bits - d
        base = 1 << w
        mask = u64(base - 1)
        shift = u64(d)
        cnt = [0] * base
        for kv in pk:
            cnt[int((kv >> shift) & mask)] += 1
        pos = 0
        for i in range(base):
            c = cnt[i]
            cnt[i] = pos
            pos += c
        for i in range(n):
            kv = pk[i]
            b = int((kv >> shift) & mask)
            dst = cnt[b]
            q[dst] = p[i]
            qk[dst] = kv
            cnt[b] = dst + 1
        p, q = q, p
        pk, qk = qk, pk
        d += w
    return p, q


def _tuple_sort_merge(
    p: list[int], q: list[int], a, col: Static[int]
) -> tuple[list[int], list[int]]:
    n = len(p)
    w = 1
    while w < n:
        for l in range(0, n, 2 * w):
            m = min(l + w, n)
            r = min(l + 2 * w, n)
            i, j, k = l, m, l
            while i < m and j < r:
                if a[p[i]][col] <= a[p[j]][col]:
                    q[k] = p[i]
                    i += 1
                else:
                    q[k] = p[j]
                    j += 1
                k += 1
            while i < m:
                q[k] = p[i]
                i += 1
                k += 1
            while j < r:
                q[k] = p[j]
                j += 1
                k += 1
        p, q = q, p
        w *= 2
    return p, q


def _tuple_sort_col(
    p: list[int], q: list[int], a, col: Static[int]
) -> tuple[list[int], list[int]]:
    if isinstance(a[0][col], int) and len(a) >= 256:
        sign = u64(1) << u64(63)
        return _tuple_sort_radix(p, q, [u64(t[col]) ^ sign for t in a])
    return _tuple_sort_merge(p, q, a, col)


def tuple_sort(a, k: int = -1):
    """同じ長さのタプルを先頭 k 成分の辞書順で安定ソートし、a 自身を返す。
    k 省略時は全成分。整数キーは基数ソートで処理する。
    """
    n = len(a)
    if n <= 1:
        return a
    m = _tuple_sort_static.len(a[0])
    if k == -1:
        k = m
    if not (1 <= k <= m):
        raise ValueError("k must be between 1 and the tuple length")
    p = list(range(n))
    q = [0] * n
    if _tuple_sort_static.len(a[0]) >= 4:
        if k >= 4:
            p, q = _tuple_sort_col(p, q, a, 3)
    if _tuple_sort_static.len(a[0]) >= 3:
        if k >= 3:
            p, q = _tuple_sort_col(p, q, a, 2)
    if _tuple_sort_static.len(a[0]) >= 2:
        if k >= 2:
            p, q = _tuple_sort_col(p, q, a, 1)
    if _tuple_sort_static.len(a[0]) >= 1:
        if k >= 1:
            p, q = _tuple_sort_col(p, q, a, 0)
    a[:] = [a[i] for i in p]
    return a
