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
    - https://judge.yosupo.jp/problem/longest_increasing_subsequence
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/longest_increasing_subsequence\n\
    # include: algorithm_library/codon/data_structure/Segtree.py\n# include: algorithm_library/codon/techniques/Compression.py\n\
    \n\ndef combine(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:\n\
    \    return left if left[0] >= right[0] else right\n\n\ndef main():\n    n = ii()\n\
    \    a = ms()\n    comp = compression(a)\n    m = max(comp) + 1\n\n    seg = segtree([(0,\
    \ -1)] * m, combine, (0, -1))\n    prev = [-1] * n\n    for i in range(n):\n \
    \       c = comp[i]\n        best_len, best_idx = seg.prod(0, c)\n        new_len\
    \ = best_len + 1\n        prev[i] = best_idx\n        if new_len > seg.get(c)[0]:\n\
    \            seg.set(c, (new_len, i))\n\n    best_len, cur = seg.prod(0, m)\n\
    \    path: list[int] = []\n    while cur != -1:\n        path.append(cur)\n  \
    \      cur = prev[cur]\n    path.reverse()\n    sys.stdout.write(f\"{best_len}\\\
    n\")\n    sys.stdout.write(\" \".join([str(x) for x in path]) + \"\\n\")\n\n\n\
    if __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/techniques/longest_increasing_subsequence.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/techniques/longest_increasing_subsequence.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/techniques/longest_increasing_subsequence.py
- /library/library-checker-submitcode/codon/techniques/longest_increasing_subsequence.py.html
title: library-checker-submitcode/codon/techniques/longest_increasing_subsequence.py
---
