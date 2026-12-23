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
  code: "def cmp_sort(a, cmp):\n    \"\"\"\u6BD4\u8F03\u95A2\u6570 cmp \u306B\u5F93\
    \u3063\u3066\u30EA\u30B9\u30C8 a \u3092\u7834\u58CA\u7684\u306B\u5B89\u5B9A\u30BD\
    \u30FC\u30C8\u3059\u308B\u3002\n    \u6642\u9593 O(n log n)\u3001\u8FFD\u52A0\u9818\
    \u57DF O(n)\u3002\u6574\u5217\u6E08\u307F\u30FB\u72ED\u7FA9\u9006\u9806\u306A\u3089\
    \ O(n)\u3002\n    \"\"\"\n    n = len(a)\n    # \u5168\u4F53\u304C\u6607\u9806\
    \u307E\u305F\u306F\u72ED\u7FA9\u964D\u9806\u306A\u3089 O(n) \u3067\u7D42\u4E86\
    \u3059\u308B\u3002\n    if n > 1:\n        d = cmp(a[0], a[1]) > 0\n        r\
    \ = 2\n        while r < n and (cmp(a[r - 1], a[r]) > 0) == d:\n            r\
    \ += 1\n        if r == n:\n            if d:\n                a.reverse()\n \
    \           return a\n\n    # \u88DC\u52A9\u914D\u5217\u3092 1 \u56DE\u3060\u3051\
    \u78BA\u4FDD\u3057\u3001\u5E45 w \u306E\u6574\u5217\u6E08\u307F\u533A\u9593\u3092\
    \u4EA4\u4E92\u306B\u30DE\u30FC\u30B8\u3059\u308B\u3002\n    src = a\n    dst =\
    \ a[:]\n    w = 1\n    while w < n:\n        for l in range(0, n, 2 * w):\n  \
    \          m = l + w\n            if m >= n:\n                for k in range(l,\
    \ n):\n                    dst[k] = src[k]\n                break\n          \
    \  r = min(l + 2 * w, n)\n            if cmp(src[m - 1], src[m]) <= 0:\n     \
    \           for k in range(l, r):\n                    dst[k] = src[k]\n     \
    \           continue\n            i, j, k = l, m, l\n            while i < m and\
    \ j < r:\n                if cmp(src[i], src[j]) <= 0:\n                    dst[k]\
    \ = src[i]\n                    i += 1\n                else:\n              \
    \      dst[k] = src[j]\n                    j += 1\n                k += 1\n \
    \           while i < m:\n                dst[k] = src[i]\n                i +=\
    \ 1\n                k += 1\n            while j < r:\n                dst[k]\
    \ = src[j]\n                j += 1\n                k += 1\n        src, dst =\
    \ dst, src\n        w *= 2\n    if src is not a:\n        a[:] = src\n    return\
    \ a\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/CmpSort.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/CmpSort.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/CmpSort.py
- /library/algorithm_library/codon/techniques/CmpSort.py.html
title: algorithm_library/codon/techniques/CmpSort.py
---
