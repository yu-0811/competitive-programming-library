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
    - https://judge.yosupo.jp/problem/range_set_range_composite
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/range_set_range_composite\n# include:\
    \ algorithm_library/codon/data_structure/LazySegtree.py\n\n\npow_a = [0] * 21\n\
    pow_b = [0] * 21\ncache_state = [-2, -2, 0]\n\n\ndef combine(left: tuple[int,\
    \ int, int], right: tuple[int, int, int]) -> tuple[int, int, int]:\n    a1, b1,\
    \ l1 = left\n    a2, b2, l2 = right\n    return a2 * a1 % mod, (a2 * b1 + b2)\
    \ % mod, l1 + l2\n\n\ndef mapping(f: tuple[int, int], v: tuple[int, int, int])\
    \ -> tuple[int, int, int]:\n    c, d = f\n    if c == -1:\n        return v\n\
    \    length = v[2]\n    if length == 0:\n        return 1, 0, 0\n    if length\
    \ == 1:\n        return c, d, 1\n    if c != cache_state[0] or d != cache_state[1]:\n\
    \        cache_state[0] = c\n        cache_state[1] = d\n        pow_a[0] = c\n\
    \        pow_b[0] = d\n        cache_state[2] = 0\n    need = 0\n    tmp = length\
    \ >> 1\n    while tmp:\n        need += 1\n        tmp >>= 1\n    cmax = cache_state[2]\n\
    \    while cmax < need:\n        pa = pow_a[cmax]\n        pb = pow_b[cmax]\n\
    \        cmax += 1\n        pow_a[cmax] = pa * pa % mod\n        pow_b[cmax] =\
    \ (pa * pb + pb) % mod\n    cache_state[2] = cmax\n    if (length & (length -\
    \ 1)) == 0:\n        return pow_a[need], pow_b[need], length\n    ra, rb = 1,\
    \ 0\n    k = length\n    bit = 0\n    while k:\n        if k & 1:\n          \
    \  pa = pow_a[bit]\n            pb = pow_b[bit]\n            ra = pa * ra % mod\n\
    \            rb = (pa * rb + pb) % mod\n        k >>= 1\n        bit += 1\n  \
    \  return ra, rb, length\n\n\ndef composition(f: tuple[int, int], g: tuple[int,\
    \ int]) -> tuple[int, int]:\n    return g if f[0] == -1 else f\n\n\ndef main():\n\
    \    nq = ms()\n    n, q = nq[0], nq[1]\n    values: list[tuple[int, int, int]]\
    \ = []\n    for _ in range(n):\n        ab = ms()\n        values.append((ab[0],\
    \ ab[1], 1))\n    tree = lazy_segtree(values, combine, (1, 0, 0), mapping, composition,\
    \ (-1, 0))\n    ans: list[str] = []\n    for _ in range(q):\n        qr = ms()\n\
    \        if qr[0] == 0:\n            tree.apply(qr[1], qr[2], (qr[3], qr[4]))\n\
    \        else:\n            a, b, _ = tree.prod(qr[1], qr[2])\n            ans.append(str((a\
    \ * qr[3] + b) % mod))\n    if ans:\n        sys.stdout.write(\"\\n\".join(ans)\
    \ + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/range_set_range_composite.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/range_set_range_composite.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/range_set_range_composite.py
- /library/library-checker-submitcode/codon/data_structure/range_set_range_composite.py.html
title: library-checker-submitcode/codon/data_structure/range_set_range_composite.py
---
