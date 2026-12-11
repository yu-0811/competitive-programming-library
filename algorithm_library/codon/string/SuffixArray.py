# SA-IS。0 <= s[i] <= upper の整数列に対して O(n + upper)。
def suffix_array_upper(s: list[int], upper: int) -> list[int]:
    n = len(s)
    if n < 2:
        return list(range(n))
    # 右隣が S 型なら同じ文字も S 型。S 型の c は -1-c で記録。
    typed, count = [0] * n, [0] * (upper + 1)
    threshold = -1
    for i in reversed(range(n)):
        c = s[i]
        is_s = c < threshold
        typed[i] = -1 - c if is_s else c
        threshold = c + is_s
        count[c] += 1
    lms = [i for i in range(1, n) if typed[i] < 0 <= typed[i - 1]]
    if not lms and typed[0] >= 0:
        return list(range(n - 1, -1, -1))
    bounds = [1]
    for frequency in count:
        bounds.append(bounds[-1] + frequency)

    def induce(order: list[int]) -> list[int]:
        sa = [-1] * (n + 1)
        sa[0] = n  # 番兵
        # 文字 c のバケットは [bounds[c], bounds[c + 1])。
        # 左端は c、右端の一つ先は -1-c で引く。
        head, tail = bounds[:-1], bounds[:0:-1]
        seed = tail[:]
        for i in reversed(order):
            c = typed[i]
            seed[c] -= 1
            sa[seed[c]] = i
        for j in sa:
            if j > 0 and (c := typed[j - 1]) >= 0:
                sa[head[c]] = j - 1
                head[c] += 1
        for j in reversed(sa):
            if j > 0 and (c := typed[j - 1]) < 0:
                tail[c] -= 1
                sa[tail[c]] = j - 1
        return sa

    sa = induce(lms)
    if len(lms) > 1:
        # LMS 部分文字列は次の LMS 位置の文字まで含めて比較する。
        names = [0] * (n + 1)
        for i, j in zip(lms, lms[1:] + [n]):
            names[i] = j + 1
        order = [i for i in sa if names[i]]
        prev, rank = s[:0], -1
        for i in order:
            part = s[i : names[i]]
            rank += part != prev
            prev, names[i] = part, rank
        if rank + 1 < len(lms):
            order = [lms[i] for i in suffix_array_upper([names[j] for j in lms], rank)]
        sa = induce(order)
    return sa[1:]


# Codon 0.19.3 の str をバイト列として扱う。返り値もバイト位置。
def suffix_array(s: str) -> list[int]:
    return suffix_array_upper([ord(c) for c in s], 255)


# lcp[i] は s[sa[i]:] と s[sa[i+1]:] の共通接頭辞の長さ。
def lcp_array(s: str, sa: list[int]) -> list[int]:
    n = len(s)
    ranks = [0] * n
    for i, v in enumerate(sa):
        ranks[v] = i
    lcp, h = [0] * max(0, n - 1), 0
    for i, r in enumerate(ranks):
        h = max(0, h - 1)
        if r:
            j = sa[r - 1]
            while j + h < n and s[i + h] == s[j + h]:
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
