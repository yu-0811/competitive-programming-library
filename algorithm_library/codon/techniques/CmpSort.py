def cmp_sort(a, cmp):
    """比較関数 cmp に従ってリスト a を破壊的に安定ソートする。
    時間 O(n log n)、追加領域 O(n)。整列済み・狭義逆順なら O(n)。
    """
    n = len(a)
    # 全体が昇順または狭義降順なら O(n) で終了する。
    if n > 1:
        d = cmp(a[0], a[1]) > 0
        r = 2
        while r < n and (cmp(a[r - 1], a[r]) > 0) == d:
            r += 1
        if r == n:
            if d:
                a.reverse()
            return a

    # 補助配列を 1 回だけ確保し、幅 w の整列済み区間を交互にマージする。
    src = a
    dst = a[:]
    w = 1
    while w < n:
        for l in range(0, n, 2 * w):
            m = l + w
            if m >= n:
                for k in range(l, n):
                    dst[k] = src[k]
                break
            r = min(l + 2 * w, n)
            if cmp(src[m - 1], src[m]) <= 0:
                for k in range(l, r):
                    dst[k] = src[k]
                continue
            i, j, k = l, m, l
            while i < m and j < r:
                if cmp(src[i], src[j]) <= 0:
                    dst[k] = src[i]
                    i += 1
                else:
                    dst[k] = src[j]
                    j += 1
                k += 1
            while i < m:
                dst[k] = src[i]
                i += 1
                k += 1
            while j < r:
                dst[k] = src[j]
                j += 1
                k += 1
        src, dst = dst, src
        w *= 2
    if src is not a:
        a[:] = src
    return a
