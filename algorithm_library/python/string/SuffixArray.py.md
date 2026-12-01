---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "from bisect import bisect_left\nfrom itertools import accumulate\n\n\n# SA-IS\u3002\
    0 <= s[i] <= upper \u306E\u6574\u6570\u5217\u306B\u5BFE\u3057\u3066 O(n + upper)\u3002\
    \ndef sa_is(s, upper):\n    n = len(s)\n    if n < 2:\n        return list(range(n))\n\
    \    # \u53F3\u96A3\u304C S \u578B\u306A\u3089\u540C\u3058\u6587\u5B57\u3082 S\
    \ \u578B\u3002S \u578B\u306E c \u306F -1-c \u3067\u8A18\u9332\u3002\n    typed,\
    \ count = [0] * n, [0] * (upper + 1)\n    threshold = -1\n    for i in reversed(range(n)):\n\
    \        c = s[i]\n        is_s = c < threshold\n        typed[i] = -1 - c if\
    \ is_s else c\n        threshold = c + is_s\n        count[c] += 1\n    lms =\
    \ [i for i in range(1, n) if typed[i] < 0 <= typed[i - 1]]\n    if not lms and\
    \ typed[0] >= 0:  # \u6587\u5B57\u304C\u5358\u8ABF\u975E\u5897\u52A0\n       \
    \ return list(range(n - 1, -1, -1))\n    bounds = list(accumulate(count, initial=1))\n\
    \n    def induce(order):\n        sa = [-1] * (n + 1)\n        sa[0] = n  # \u756A\
    \u5175\n        # \u6587\u5B57 c \u306E\u30D0\u30B1\u30C3\u30C8\u306F [bounds[c],\
    \ bounds[c + 1])\u3002\n        # \u5DE6\u7AEF\u306F c\u3001\u53F3\u7AEF\u306E\
    \u4E00\u3064\u5148\u306F -1-c \u3067\u5F15\u304F\u3002\n        head, tail = bounds[:-1],\
    \ bounds[:0:-1]\n        seed = tail[:]\n        for i in reversed(order):\n \
    \           c = typed[i]\n            seed[c] -= 1\n            sa[seed[c]] =\
    \ i\n        for j in sa:\n            if j > 0 and (c := typed[j - 1]) >= 0:\n\
    \                sa[head[c]] = j - 1\n                head[c] += 1\n        for\
    \ j in reversed(sa):\n            if j > 0 and (c := typed[j - 1]) < 0:\n    \
    \            tail[c] -= 1\n                sa[tail[c]] = j - 1\n        return\
    \ sa\n\n    sa = induce(lms)\n    if len(lms) > 1:\n        # LMS \u90E8\u5206\
    \u6587\u5B57\u5217\u306F\u6B21\u306E LMS \u4F4D\u7F6E\u306E\u6587\u5B57\u307E\u3067\
    \u542B\u3081\u3066\u6BD4\u8F03\u3059\u308B\u3002\n        # \u5404\u533A\u9593\
    \u3092\u4E00\u5EA6\u305A\u3064\u5207\u308A\u51FA\u3059\u306E\u3067\u3001\u30B9\
    \u30E9\u30A4\u30B9\u306E\u5408\u8A08\u9577\u306F O(n)\u3002\n        names = [0]\
    \ * (n + 1)\n        for i, j in zip(lms, lms[1:] + [n]):\n            names[i]\
    \ = j + 1\n        order = [i for i in sa if names[i]]\n        prev, rank = s[:0],\
    \ -1\n        for i in order:\n            part = s[i : names[i]]\n          \
    \  rank += part != prev\n            prev, names[i] = part, rank\n        if rank\
    \ + 1 < len(lms):\n            order = [lms[i] for i in sa_is([names[j] for j\
    \ in lms], rank)]\n        sa = induce(order)\n    return sa[1:]\n\n\n# 0 <= s[i]\
    \ <= upper \u306E\u6574\u6570\u5217\u306E\u63A5\u5C3E\u8F9E\u914D\u5217\u3092\u4F5C\
    \u308B\u3002\ndef suffix_array_upper(s, upper):\n    assert upper >= 0 and all(0\
    \ <= c <= upper for c in s)\n    return sa_is(s, upper)\n\n\n# SA = suffix_array(S)\
    \ \u3067\u3001S[SA[i]:] \u304C\u8F9E\u66F8\u9806\u3067 i \u756A\u76EE\u306E\u63A5\
    \u5C3E\u8F9E\u306B\u306A\u308B\u3002\ndef suffix_array(s) -> list[int]:\n    #\
    \ 1 \u6587\u5B57 1 \u30D0\u30A4\u30C8\u306B\u3067\u304D\u308B\u3068\u304D\u306F\
    \u5EA7\u6A19\u5727\u7E2E\u3092\u7701\u304F\u3002\n    if isinstance(s, str) and\
    \ (s.isascii() or max(s) <= \"\\xff\"):\n        s = s.encode(\"latin1\")\n  \
    \  if isinstance(s, (bytes, bytearray)):\n        return sa_is(s, 255)\n    idx\
    \ = sorted(range(len(s)), key=s.__getitem__)\n    ranks, rank = [0] * len(s),\
    \ 0\n    for i, j in zip(idx, idx[1:]):\n        rank += s[i] != s[j]\n      \
    \  ranks[j] = rank\n    return sa_is(ranks, rank)\n\n\n# lcp[i] \u306F s[sa[i]:]\
    \ \u3068 s[sa[i+1]:] \u306E\u5171\u901A\u63A5\u982D\u8F9E\u306E\u9577\u3055\u3002\
    \ndef lcp_array(s: str, sa: list[int]) -> list[int]:\n    n = len(s)\n    assert\
    \ n >= 1\n    if isinstance(s, str) and s.isascii():\n        s = s.encode()\n\
    \    rnk = [0] * n\n    for i, v in enumerate(sa):\n        rnk[v] = i\n    lcp,\
    \ h = [0] * (n - 1), 0\n    for i, r in enumerate(rnk):\n        h = max(0, h\
    \ - 1)\n        if r:\n            j = sa[r - 1]\n            # \u4E00\u81F4\u3057\
    \u305F\u307E\u307E\u5148\u306B\u672B\u5C3E\u306B\u9054\u3059\u308B\u306E\u306F\
    \u8F9E\u66F8\u9806\u3067\u524D\u306E j\u3002\n            while j + h < n and\
    \ s[i + h] == s[j + h]:\n                h += 1\n            lcp[r - 1] = h\n\
    \    return lcp\n\n\n# T <= S[SA[i] : SA[i] + len(T)] \u3092\u6E80\u305F\u3059\
    \u6700\u5C0F\u306E i \u3092\u8FD4\u3059\u3002\n# \u8A72\u5F53\u3059\u308B i \u304C\
    \u306A\u3051\u308C\u3070 len(SA) \u3092\u8FD4\u3059\u3002\ndef suffix_array_bisect(S,\
    \ SA, T):\n    return bisect_left(SA, T, key=lambda i: S[i : i + len(T)])\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/string/SuffixArray.py
  requiredBy: []
  timestamp: '2026-12-01 12:41:24+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/string/SuffixArray.py
layout: document
redirect_from:
- /library/algorithm_library/python/string/SuffixArray.py
- /library/algorithm_library/python/string/SuffixArray.py.html
title: algorithm_library/python/string/SuffixArray.py
---
