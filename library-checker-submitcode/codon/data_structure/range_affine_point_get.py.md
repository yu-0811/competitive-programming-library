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
    - https://judge.yosupo.jp/problem/range_affine_point_get
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/range_affine_point_get\n# include:\
    \ algorithm_library/codon/data_structure/LazySegtree.py\n\n\ndef combine(left:\
    \ int, right: int) -> int:\n    return 0\n\n\ndef mapping(f: tuple[int, int],\
    \ x: int) -> int:\n    return (f[0] * x + f[1]) % mod\n\n\ndef composition(f:\
    \ tuple[int, int], g: tuple[int, int]) -> tuple[int, int]:\n    return f[0] *\
    \ g[0] % mod, (f[0] * g[1] + f[1]) % mod\n\n\ndef main():\n    nq = ms()\n   \
    \ q = nq[1]\n    a = ms()\n    tree = lazy_segtree(a, combine, 0, mapping, composition,\
    \ (1, 0))\n    ans: list[str] = []\n    for _ in range(q):\n        qr = ms()\n\
    \        if qr[0] == 0:\n            tree.apply(qr[1], qr[2], (qr[3], qr[4]))\n\
    \        else:\n            ans.append(str(tree.get(qr[1])))\n    if ans:\n  \
    \      sys.stdout.write(\"\\n\".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\"\
    :\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/range_affine_point_get.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/range_affine_point_get.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/range_affine_point_get.py
- /library/library-checker-submitcode/codon/data_structure/range_affine_point_get.py.html
title: library-checker-submitcode/codon/data_structure/range_affine_point_get.py
---
