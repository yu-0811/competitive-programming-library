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
  code: "import internal.static as _tuple_sort_static\n\n\ndef _tuple_sort_u64_bit_length(x:\
    \ u64) -> int:\n    if (x >> u64(63)) != u64(0):\n        return 64\n    return\
    \ 64 - int(x).__ctlz__()\n\n\ndef _tuple_sort_radix(\n    p: list[int], q: list[int],\
    \ keys: list[u64]\n) -> tuple[list[int], list[int]]:\n    n = len(p)\n    lo =\
    \ keys[0]\n    hi = keys[0]\n    for x in keys:\n        if x < lo:\n        \
    \    lo = x\n        if x > hi:\n            hi = x\n    span = hi - lo\n    if\
    \ span == u64(0):\n        return p, q\n    bits = _tuple_sort_u64_bit_length(span)\n\
    \    pk = [keys[idx] - lo for idx in p]\n    qk = [u64(0)] * n\n    d = 0\n  \
    \  while d < bits:\n        w = 11 if bits - d >= 11 else bits - d\n        base\
    \ = 1 << w\n        mask = u64(base - 1)\n        shift = u64(d)\n        cnt\
    \ = [0] * base\n        for kv in pk:\n            cnt[int((kv >> shift) & mask)]\
    \ += 1\n        pos = 0\n        for i in range(base):\n            c = cnt[i]\n\
    \            cnt[i] = pos\n            pos += c\n        for i in range(n):\n\
    \            kv = pk[i]\n            b = int((kv >> shift) & mask)\n         \
    \   dst = cnt[b]\n            q[dst] = p[i]\n            qk[dst] = kv\n      \
    \      cnt[b] = dst + 1\n        p, q = q, p\n        pk, qk = qk, pk\n      \
    \  d += w\n    return p, q\n\n\ndef _tuple_sort_merge(\n    p: list[int], q: list[int],\
    \ a, col: Static[int]\n) -> tuple[list[int], list[int]]:\n    n = len(p)\n   \
    \ w = 1\n    while w < n:\n        for l in range(0, n, 2 * w):\n            m\
    \ = min(l + w, n)\n            r = min(l + 2 * w, n)\n            i, j, k = l,\
    \ m, l\n            while i < m and j < r:\n                if a[p[i]][col] <=\
    \ a[p[j]][col]:\n                    q[k] = p[i]\n                    i += 1\n\
    \                else:\n                    q[k] = p[j]\n                    j\
    \ += 1\n                k += 1\n            while i < m:\n                q[k]\
    \ = p[i]\n                i += 1\n                k += 1\n            while j\
    \ < r:\n                q[k] = p[j]\n                j += 1\n                k\
    \ += 1\n        p, q = q, p\n        w *= 2\n    return p, q\n\n\ndef _tuple_sort_col(\n\
    \    p: list[int], q: list[int], a, col: Static[int]\n) -> tuple[list[int], list[int]]:\n\
    \    if isinstance(a[0][col], int) and len(a) >= 256:\n        sign = u64(1) <<\
    \ u64(63)\n        return _tuple_sort_radix(p, q, [u64(t[col]) ^ sign for t in\
    \ a])\n    return _tuple_sort_merge(p, q, a, col)\n\n\ndef tuple_sort(a, k: int\
    \ = -1):\n    \"\"\"\u540C\u3058\u9577\u3055\u306E\u30BF\u30D7\u30EB\u3092\u5148\
    \u982D k \u6210\u5206\u306E\u8F9E\u66F8\u9806\u3067\u5B89\u5B9A\u30BD\u30FC\u30C8\
    \u3057\u3001a \u81EA\u8EAB\u3092\u8FD4\u3059\u3002\n    k \u7701\u7565\u6642\u306F\
    \u5168\u6210\u5206\u3002\u6574\u6570\u30AD\u30FC\u306F\u57FA\u6570\u30BD\u30FC\
    \u30C8\u3067\u51E6\u7406\u3059\u308B\u3002\n    \"\"\"\n    n = len(a)\n    if\
    \ n <= 1:\n        return a\n    m = _tuple_sort_static.len(a[0])\n    if k ==\
    \ -1:\n        k = m\n    if not (1 <= k <= m):\n        raise ValueError(\"k\
    \ must be between 1 and the tuple length\")\n    p = list(range(n))\n    q = [0]\
    \ * n\n    if _tuple_sort_static.len(a[0]) >= 4:\n        if k >= 4:\n       \
    \     p, q = _tuple_sort_col(p, q, a, 3)\n    if _tuple_sort_static.len(a[0])\
    \ >= 3:\n        if k >= 3:\n            p, q = _tuple_sort_col(p, q, a, 2)\n\
    \    if _tuple_sort_static.len(a[0]) >= 2:\n        if k >= 2:\n            p,\
    \ q = _tuple_sort_col(p, q, a, 1)\n    if _tuple_sort_static.len(a[0]) >= 1:\n\
    \        if k >= 1:\n            p, q = _tuple_sort_col(p, q, a, 0)\n    a[:]\
    \ = [a[i] for i in p]\n    return a\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/TupleSort.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/TupleSort.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/TupleSort.py
- /library/algorithm_library/codon/techniques/TupleSort.py.html
title: algorithm_library/codon/techniques/TupleSort.py
---
