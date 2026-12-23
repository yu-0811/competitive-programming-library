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
    - https://judge.yosupo.jp/problem/majority_voting
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/majority_voting\n# include: algorithm_library/codon/data_structure/Segtree.py\n\
    # include: algorithm_library/codon/data_structure/SortedSet.py\n\n\ndef combine(left:\
    \ tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:\n    v1, c1 = left\n\
    \    v2, c2 = right\n    if v1 == v2:\n        return v1, c1 + c2\n    if c1 >=\
    \ c2:\n        return v1, c1 - c2\n    return v2, c2 - c1\n\n\ndef main():\n \
    \   nq = ms()\n    q = nq[1]\n    a = ms()\n\n    init_pos: dict[int, list[int]]\
    \ = {}\n    for i, x in enumerate(a):\n        if x in init_pos:\n           \
    \ init_pos[x].append(i)\n        else:\n            init_pos[x] = [i]\n    pos:\
    \ dict[int, SortedSet] = {x: SortedSet(idxs) for x, idxs in init_pos.items()}\n\
    \n    seg = segtree([(x, 1) for x in a], combine, (0, 0))\n    ans: list[str]\
    \ = []\n    for _ in range(q):\n        qr = ms()\n        if qr[0] == 0:\n  \
    \          p, x = qr[1], qr[2]\n            old = a[p]\n            if old ==\
    \ x:\n                continue\n            pos[old].discard(p)\n            a[p]\
    \ = x\n            if x in pos:\n                pos[x].add(p)\n            else:\n\
    \                pos[x] = SortedSet([p])\n            seg.set(p, (x, 1))\n   \
    \     else:\n            l, r = qr[1], qr[2]\n            cand, cnt = seg.prod(l,\
    \ r)\n            if cnt > 0:\n                s = pos[cand]\n               \
    \ if (s.index(r) - s.index(l)) * 2 > r - l:\n                    ans.append(str(cand))\n\
    \                else:\n                    ans.append(\"-1\")\n            else:\n\
    \                ans.append(\"-1\")\n\n    if ans:\n        sys.stdout.write(\"\
    \\n\".join(ans) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/majority_voting.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/majority_voting.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/majority_voting.py
- /library/library-checker-submitcode/codon/data_structure/majority_voting.py.html
title: library-checker-submitcode/codon/data_structure/majority_voting.py
---
