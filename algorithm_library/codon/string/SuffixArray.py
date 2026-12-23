# SA-IS。0 <= s[i] <= upper の整数列に対して O(n + upper)。
def suffix_array_upper(s: list[int], upper: int) -> list[int]:
    n = len(s)
    if n < 2:
        return list(range(n))
    # 右隣が S 型なら同じ文字も S 型。S 型の c は ~c (= -1-c) で記録。
    typed = [0] * n
    count = [0] * (upper + 1)
    threshold = -1
    for i in range(n - 1, -1, -1):
        c = s[i]
        is_s = c < threshold
        typed[i] = ~c if is_s else c
        threshold = c + (1 if is_s else 0)
        count[c] += 1
    lms = [i for i in range(1, n) if typed[i] < 0 <= typed[i - 1]]
    if not lms and typed[0] >= 0:
        return list(range(n - 1, -1, -1))
    bounds = [1] * (upper + 2)
    acc = 1
    for c in range(upper + 1):
        acc += count[c]
        bounds[c + 1] = acc

    def induce(order: list[int]) -> list[int]:
        sa = [-1] * (n + 1)
        sa[0] = n  # 番兵
        # 文字 c のバケットは [bounds[c], bounds[c + 1])。
        head = bounds[: upper + 1]
        tail = bounds[1:]
        seed = tail[:]
        for k in range(len(order) - 1, -1, -1):
            i = order[k]
            c = ~typed[i]
            p = seed[c] - 1
            seed[c] = p
            sa[p] = i
        for k in range(n + 1):
            j = sa[k]
            if j > 0:
                c = typed[j - 1]
                if c >= 0:
                    p = head[c]
                    sa[p] = j - 1
                    head[c] = p + 1
        for k in range(n, -1, -1):
            j = sa[k]
            if j > 0:
                c = typed[j - 1]
                if c < 0:
                    c = ~c
                    p = tail[c] - 1
                    tail[c] = p
                    sa[p] = j - 1
        return sa

    sa = induce(lms)
    if len(lms) > 1:
        # LMS 部分文字列は次の LMS 位置の文字まで含めて比較する。
        names = [0] * (n + 1)
        for k in range(len(lms) - 1):
            names[lms[k]] = lms[k + 1] + 1
        names[lms[-1]] = n + 1
        order = [i for i in sa if names[i]]
        prev_l = -1
        prev_r = -1
        rank = -1
        for i in order:
            r = names[i]
            same = False
            if prev_l >= 0 and (r - i) == (prev_r - prev_l) and r <= n and prev_r <= n:
                same = True
                a, b = i, prev_l
                while a < r:
                    if s[a] != s[b]:
                        same = False
                        break
                    a += 1
                    b += 1
            if not same:
                rank += 1
                prev_l = i
                prev_r = r
            names[i] = rank
        if rank + 1 < len(lms):
            order = [lms[i] for i in suffix_array_upper([names[j] for j in lms], rank)]
        sa = induce(order)
    return sa[1:]


# Codon 0.19.3 の str をバイト列として扱う。返り値もバイト位置。
def suffix_array(s: str) -> list[int]:
    n = len(s)
    p = s.ptr
    return suffix_array_upper([int(p[i]) for i in range(n)], 255)


# lcp[i] は s[sa[i]:] と s[sa[i+1]:] の共通接頭辞の長さ。
def lcp_array(s: str, sa: list[int]) -> list[int]:
    n = len(s)
    p = s.ptr
    ranks = [0] * n
    for i in range(n):
        ranks[sa[i]] = i
    lcp = [0] * max(0, n - 1)
    h = 0
    for i in range(n):
        r = ranks[i]
        if h > 0:
            h -= 1
        if r:
            j = sa[r - 1]
            while i + h < n and j + h < n and p[i + h] == p[j + h]:
                h += 1
            lcp[r - 1] = h
    return lcp


# pattern 以上の接尾辞が始まる順位。比較する添字はバイト単位。
def suffix_array_bisect(s: str, sa: list[int], pattern: str) -> int:
    l, r = 0, len(sa)
    while l < r:
        m = (l + r) // 2
        start = sa[m]
        if s[start:start + len(pattern)] < pattern:
            l = m + 1
        else:
            r = m
    return l
