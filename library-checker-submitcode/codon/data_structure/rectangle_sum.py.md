---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/rectangle_sum
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/rectangle_sum\n# include: algorithm_library/codon/techniques/TupleSort.py\n\
    # include: algorithm_library/codon/data_structure/BIT.py\nfrom bisect import bisect_left\n\
    \n\ndef main():\n    nq = ms()\n    n, q = nq[0], nq[1]\n    events: list[tuple[int,\
    \ int, int, int, int, int]] = []\n    ys: list[int] = []\n    for _ in range(n):\n\
    \        p = ms()\n        x, y, w = p[0], p[1], p[2]\n        ys.append(y)\n\
    \        events.append((x, 1, y, w, 0, 0))\n    ys = sorted(set(ys))\n    for\
    \ i in range(q):\n        qr = ms()\n        l, d, r, u = qr[0], qr[1], qr[2],\
    \ qr[3]\n        a, b = bisect_left(ys, d), bisect_left(ys, u)\n        events.append((l,\
    \ 0, a, b, i, -1))\n        events.append((r, 0, a, b, i, 1))\n\n    # x \u304C\
    \u540C\u3058\u306A\u3089\u70B9\u306E\u8FFD\u52A0\u3088\u308A\u5148\u306B\u533A\
    \u9593\u548C\u3092\u6C42\u3081\u3001x \u672A\u6E80\u306E\u70B9\u3060\u3051\u3092\
    \u6570\u3048\u308B\u3002\n    bit = BIT([0] * len(ys))\n    ans = [0] * q\n  \
    \  for _, kind, v0, v1, v2, v3 in tuple_sort(events, 2):\n        if kind:\n \
    \           bit.add(bisect_left(ys, v0), v1)\n        else:\n            ans[v2]\
    \ += v3 * bit.prod(v0, v1)\n    if ans:\n        sys.stdout.write(\"\\n\".join([str(x)\
    \ for x in ans]) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/rectangle_sum.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/rectangle_sum.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/rectangle_sum.py
- /library/library-checker-submitcode/codon/data_structure/rectangle_sum.py.html
title: library-checker-submitcode/codon/data_structure/rectangle_sum.py
---
