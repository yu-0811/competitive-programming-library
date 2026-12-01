from bisect import bisect_left
from itertools import accumulate


# SA-IS。0 <= s[i] <= upper の整数列に対して O(n + upper)。
def sa_is(s, upper):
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
    if not lms and typed[0] >= 0:  # 文字が単調非増加
        return list(range(n - 1, -1, -1))
    bounds = list(accumulate(count, initial=1))

    def induce(order):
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
        # 各区間を一度ずつ切り出すので、スライスの合計長は O(n)。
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
            order = [lms[i] for i in sa_is([names[j] for j in lms], rank)]
        sa = induce(order)
    return sa[1:]


# 0 <= s[i] <= upper の整数列の接尾辞配列を作る。
def suffix_array_upper(s, upper):
    assert upper >= 0 and all(0 <= c <= upper for c in s)
    return sa_is(s, upper)


# SA = suffix_array(S) で、S[SA[i]:] が辞書順で i 番目の接尾辞になる。
def suffix_array(s) -> list[int]:
    # 1 文字 1 バイトにできるときは座標圧縮を省く。
    if isinstance(s, str) and (s.isascii() or max(s) <= "\xff"):
        s = s.encode("latin1")
    if isinstance(s, (bytes, bytearray)):
        return sa_is(s, 255)
    idx = sorted(range(len(s)), key=s.__getitem__)
    ranks, rank = [0] * len(s), 0
    for i, j in zip(idx, idx[1:]):
        rank += s[i] != s[j]
        ranks[j] = rank
    return sa_is(ranks, rank)


# lcp[i] は s[sa[i]:] と s[sa[i+1]:] の共通接頭辞の長さ。
def lcp_array(s: str, sa: list[int]) -> list[int]:
    n = len(s)
    assert n >= 1
    if isinstance(s, str) and s.isascii():
        s = s.encode()
    rnk = [0] * n
    for i, v in enumerate(sa):
        rnk[v] = i
    lcp, h = [0] * (n - 1), 0
    for i, r in enumerate(rnk):
        h = max(0, h - 1)
        if r:
            j = sa[r - 1]
            # 一致したまま先に末尾に達するのは辞書順で前の j。
            while j + h < n and s[i + h] == s[j + h]:
                h += 1
            lcp[r - 1] = h
    return lcp


# T <= S[SA[i] : SA[i] + len(T)] を満たす最小の i を返す。
# 該当する i がなければ len(SA) を返す。
def suffix_array_bisect(S, SA, T):
    return bisect_left(SA, T, key=lambda i: S[i : i + len(T)])
