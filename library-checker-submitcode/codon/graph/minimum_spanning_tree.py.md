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
    - https://judge.yosupo.jp/problem/minimum_spanning_tree
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/minimum_spanning_tree\n# include:\
    \ algorithm_library/codon/graph/UnionFind.py\n# include: algorithm_library/codon/techniques/TupleSort.py\n\
    \n\ndef main():\n    nm = ms()\n    n, m = nm[0], nm[1]\n    edges: list[tuple[int,\
    \ int, int, int]] = []\n    for i in range(m):\n        e = ms()\n        edges.append((e[2],\
    \ e[0], e[1], i))\n\n    uf = UnionFind(n)\n    total = 0\n    chosen: list[str]\
    \ = []\n    for c, u, v, idx in tuple_sort(edges, 1):\n        if not uf.isSame(u,\
    \ v):\n            uf.union(u, v)\n            total += c\n            chosen.append(str(idx))\n\
    \            if uf.group_count() == 1:\n                break\n\n    sys.stdout.write(f\"\
    {total}\\n\")\n    sys.stdout.write(\" \".join(chosen) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/graph/minimum_spanning_tree.py
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/graph/minimum_spanning_tree.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/graph/minimum_spanning_tree.py
- /library/library-checker-submitcode/codon/graph/minimum_spanning_tree.py.html
title: library-checker-submitcode/codon/graph/minimum_spanning_tree.py
---
