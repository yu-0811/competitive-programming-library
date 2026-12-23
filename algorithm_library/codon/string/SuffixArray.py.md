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
  code: "# SA-IS\u30020 <= s[i] <= upper \u306E\u6574\u6570\u5217\u306B\u5BFE\u3057\
    \u3066 O(n + upper)\u3002\ndef suffix_array_upper(s: list[int], upper: int) ->\
    \ list[int]:\n    n = len(s)\n    if n < 2:\n        return list(range(n))\n \
    \   # \u53F3\u96A3\u304C S \u578B\u306A\u3089\u540C\u3058\u6587\u5B57\u3082 S\
    \ \u578B\u3002S \u578B\u306E c \u306F ~c (= -1-c) \u3067\u8A18\u9332\u3002\n \
    \   typed = [0] * n\n    count = [0] * (upper + 1)\n    threshold = -1\n    for\
    \ i in range(n - 1, -1, -1):\n        c = s[i]\n        is_s = c < threshold\n\
    \        typed[i] = ~c if is_s else c\n        threshold = c + (1 if is_s else\
    \ 0)\n        count[c] += 1\n    lms = [i for i in range(1, n) if typed[i] < 0\
    \ <= typed[i - 1]]\n    if not lms and typed[0] >= 0:\n        return list(range(n\
    \ - 1, -1, -1))\n    bounds = [1] * (upper + 2)\n    acc = 1\n    for c in range(upper\
    \ + 1):\n        acc += count[c]\n        bounds[c + 1] = acc\n\n    def induce(order:\
    \ list[int]) -> list[int]:\n        sa = [-1] * (n + 1)\n        sa[0] = n  #\
    \ \u756A\u5175\n        # \u6587\u5B57 c \u306E\u30D0\u30B1\u30C3\u30C8\u306F\
    \ [bounds[c], bounds[c + 1])\u3002\n        head = bounds[: upper + 1]\n     \
    \   tail = bounds[1:]\n        seed = tail[:]\n        for k in range(len(order)\
    \ - 1, -1, -1):\n            i = order[k]\n            c = ~typed[i]\n       \
    \     p = seed[c] - 1\n            seed[c] = p\n            sa[p] = i\n      \
    \  for k in range(n + 1):\n            j = sa[k]\n            if j > 0:\n    \
    \            c = typed[j - 1]\n                if c >= 0:\n                  \
    \  p = head[c]\n                    sa[p] = j - 1\n                    head[c]\
    \ = p + 1\n        for k in range(n, -1, -1):\n            j = sa[k]\n       \
    \     if j > 0:\n                c = typed[j - 1]\n                if c < 0:\n\
    \                    c = ~c\n                    p = tail[c] - 1\n           \
    \         tail[c] = p\n                    sa[p] = j - 1\n        return sa\n\n\
    \    sa = induce(lms)\n    if len(lms) > 1:\n        # LMS \u90E8\u5206\u6587\u5B57\
    \u5217\u306F\u6B21\u306E LMS \u4F4D\u7F6E\u306E\u6587\u5B57\u307E\u3067\u542B\u3081\
    \u3066\u6BD4\u8F03\u3059\u308B\u3002\n        names = [0] * (n + 1)\n        for\
    \ k in range(len(lms) - 1):\n            names[lms[k]] = lms[k + 1] + 1\n    \
    \    names[lms[-1]] = n + 1\n        order = [i for i in sa if names[i]]\n   \
    \     prev_l = -1\n        prev_r = -1\n        rank = -1\n        for i in order:\n\
    \            r = names[i]\n            same = False\n            if prev_l >=\
    \ 0 and (r - i) == (prev_r - prev_l) and r <= n and prev_r <= n:\n           \
    \     same = True\n                a, b = i, prev_l\n                while a <\
    \ r:\n                    if s[a] != s[b]:\n                        same = False\n\
    \                        break\n                    a += 1\n                 \
    \   b += 1\n            if not same:\n                rank += 1\n            \
    \    prev_l = i\n                prev_r = r\n            names[i] = rank\n   \
    \     if rank + 1 < len(lms):\n            order = [lms[i] for i in suffix_array_upper([names[j]\
    \ for j in lms], rank)]\n        sa = induce(order)\n    return sa[1:]\n\n\n#\
    \ Codon 0.19.3 \u306E str \u3092\u30D0\u30A4\u30C8\u5217\u3068\u3057\u3066\u6271\
    \u3046\u3002\u8FD4\u308A\u5024\u3082\u30D0\u30A4\u30C8\u4F4D\u7F6E\u3002\ndef\
    \ suffix_array(s: str) -> list[int]:\n    n = len(s)\n    p = s.ptr\n    return\
    \ suffix_array_upper([int(p[i]) for i in range(n)], 255)\n\n\n# lcp[i] \u306F\
    \ s[sa[i]:] \u3068 s[sa[i+1]:] \u306E\u5171\u901A\u63A5\u982D\u8F9E\u306E\u9577\
    \u3055\u3002\ndef lcp_array(s: str, sa: list[int]) -> list[int]:\n    n = len(s)\n\
    \    p = s.ptr\n    ranks = [0] * n\n    for i in range(n):\n        ranks[sa[i]]\
    \ = i\n    lcp = [0] * max(0, n - 1)\n    h = 0\n    for i in range(n):\n    \
    \    r = ranks[i]\n        if h > 0:\n            h -= 1\n        if r:\n    \
    \        j = sa[r - 1]\n            while i + h < n and j + h < n and p[i + h]\
    \ == p[j + h]:\n                h += 1\n            lcp[r - 1] = h\n    return\
    \ lcp\n\n\n# pattern \u4EE5\u4E0A\u306E\u63A5\u5C3E\u8F9E\u304C\u59CB\u307E\u308B\
    \u9806\u4F4D\u3002\u6BD4\u8F03\u3059\u308B\u6DFB\u5B57\u306F\u30D0\u30A4\u30C8\
    \u5358\u4F4D\u3002\ndef suffix_array_bisect(s: str, sa: list[int], pattern: str)\
    \ -> int:\n    l, r = 0, len(sa)\n    while l < r:\n        m = (l + r) // 2\n\
    \        start = sa[m]\n        if s[start:start + len(pattern)] < pattern:\n\
    \            l = m + 1\n        else:\n            r = m\n    return l\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/string/SuffixArray.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/string/SuffixArray.py
layout: document
redirect_from:
- /library/algorithm_library/codon/string/SuffixArray.py
- /library/algorithm_library/codon/string/SuffixArray.py.html
title: algorithm_library/codon/string/SuffixArray.py
---
