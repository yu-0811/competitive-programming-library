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
  code: "from operator import itemgetter\n\n\ndef tuple_sort(a, k=None):\n    \"\"\
    \"\u540C\u3058\u9577\u3055\u306E2\u30FB3\u8981\u7D20\u30BF\u30D7\u30EB\u3092\u5148\
    \u982D k \u6210\u5206\u306E\u8F9E\u66F8\u9806\u3067\u5B89\u5B9A\u30BD\u30FC\u30C8\
    \u3057\u3001a \u81EA\u8EAB\u3092\u8FD4\u3059\u3002\n    k \u7701\u7565\u6642\u306F\
    \u5168\u6210\u5206\u3002\u6574\u6570\u30AD\u30FC\u306F PyPy \u5411\u3051\u306E\
    \u57FA\u6570\u30BD\u30FC\u30C8\u3067\u51E6\u7406\u3059\u308B\u3002\n    \"\"\"\
    \n    n = len(a)\n    if not n:\n        return a\n    m = len(a[0])\n    if k\
    \ is None:\n        k = m\n    if not 1 <= k <= m:\n        raise ValueError(\"\
    k must be between 1 and the tuple length\")\n\n    def builtin_sort():\n     \
    \   if k == m:\n            a.sort()\n        else:\n            a.sort(key=itemgetter(*range(k)))\n\
    \        return a\n\n    if n < 1024:\n        return builtin_sort()\n\n    #\
    \ \u4E0B\u4F4D s \u30D3\u30C3\u30C8\u306B\u5143\u306E\u6DFB\u5B57\u3001\u6B8B\u308A\
    \u306B\u30AD\u30FC\u306E\u4E00\u90E8\u3092\u5165\u308C\u3066\u7B26\u53F7\u4ED8\
    \u304D64\u30D3\u30C3\u30C8\u306B\u53CE\u3081\u308B\u3002\n    s = (n - 1).bit_length()\n\
    \    mask = (1 << s) - 1\n    width = 63 - s\n    p, q = list(range(n)), [0] *\
    \ n\n    for j in range(k - 1, -1, -1):\n        v = [t[j] for t in a]\n     \
    \   lo = hi = v[0]\n        for x in v:\n            if type(x) is not int:\n\
    \                return builtin_sort()\n            lo = min(lo, x)\n        \
    \    hi = max(hi, x)\n\n        # \u6700\u5C0F\u5024\u3092\u5F15\u3044\u3066\u8CA0\
    \u6570\u306B\u3082\u5BFE\u5FDC\u3002\u5E83\u3044\u30AD\u30FC\u306F\u4E0B\u4F4D\
    \u304B\u3089 width \u30D3\u30C3\u30C8\u305A\u3064\u51E6\u7406\u3059\u308B\u3002\
    \n        bits = (hi - lo).bit_length()\n        for off in range(0, bits, width):\n\
    \            size = min(width, bits - off)\n            part = (1 << size) - 1\n\
    \            for i, z in enumerate(p):\n                idx = z & mask\n     \
    \           key = ((v[idx] - lo) >> off) & part\n                p[i] = (key <<\
    \ s) | idx\n\n            # \u5404\u6841\u3092\u5B89\u5B9A\u306B\u6570\u3048\u4E0A\
    \u3052\u30BD\u30FC\u30C8\u3002\u6DFB\u5B57\u306F\u6BD4\u8F03\u306B\u4F7F\u308F\
    \u306A\u3044\u3002\n            for d in range(0, size, 11):\n               \
    \ shift = s + d\n                base = 1 << min(11, size - d)\n             \
    \   digit = base - 1\n                cnt = [0] * base\n                for z\
    \ in p:\n                    cnt[(z >> shift) & digit] += 1\n                pos\
    \ = 0\n                for i, c in enumerate(cnt):\n                    cnt[i]\
    \ = pos\n                    pos += c\n                for z in p:\n         \
    \           b = (z >> shift) & digit\n                    q[cnt[b]] = z\n    \
    \                cnt[b] += 1\n                p, q = q, p\n    a[:] = [a[z & mask]\
    \ for z in p]\n    return a\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/techniques/TupleSort.py
  requiredBy: []
  timestamp: '2026-12-12 19:58:26+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/techniques/TupleSort.py
layout: document
redirect_from:
- /library/algorithm_library/python/techniques/TupleSort.py
- /library/algorithm_library/python/techniques/TupleSort.py.html
title: algorithm_library/python/techniques/TupleSort.py
---
