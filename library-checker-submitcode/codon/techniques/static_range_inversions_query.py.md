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
    - https://judge.yosupo.jp/problem/static_range_inversions_query
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/static_range_inversions_query\n\
    # include: algorithm_library/codon/data_structure/BIT.py\n# include: algorithm_library/codon/techniques/Compression.py\n\
    # include: algorithm_library/codon/techniques/Mos_algorithm.py\n\n\ndef main():\n\
    \    nq = ms()\n    Q = nq[1]\n    data = compression(ms())\n    que: list[tuple[int,\
    \ int]] = []\n    for _ in range(Q):\n        lr = ms()\n        que.append((lr[0],\
    \ lr[1]))\n\n    max_val = -1\n    for x in data:\n        if x > max_val:\n \
    \           max_val = x\n    bit = BIT([0] * (max_val + 1))\n    state = [0, 0]\
    \  # [inversions, size]\n\n    def add_left(i: int):\n        x = data[i]\n  \
    \      state[0] += bit.prod0(x)\n        bit.add(x, 1)\n        state[1] += 1\n\
    \n    def add_right(i: int):\n        x = data[i]\n        state[0] += state[1]\
    \ - bit.prod0(x + 1)\n        bit.add(x, 1)\n        state[1] += 1\n\n    def\
    \ del_left(i: int):\n        x = data[i]\n        state[0] -= bit.prod0(x)\n \
    \       bit.add(x, -1)\n        state[1] -= 1\n\n    def del_right(i: int):\n\
    \        x = data[i]\n        state[0] -= state[1] - bit.prod0(x + 1)\n      \
    \  bit.add(x, -1)\n        state[1] -= 1\n\n    def answer() -> int:\n       \
    \ return state[0]\n\n    ans = mos_algorithm(data, que, add_left, add_right, del_left,\
    \ del_right, answer)\n    if ans:\n        sys.stdout.write(\"\\n\".join(str(x)\
    \ for x in ans) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/techniques/static_range_inversions_query.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/techniques/static_range_inversions_query.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/techniques/static_range_inversions_query.py
- /library/library-checker-submitcode/codon/techniques/static_range_inversions_query.py.html
title: library-checker-submitcode/codon/techniques/static_range_inversions_query.py
---
