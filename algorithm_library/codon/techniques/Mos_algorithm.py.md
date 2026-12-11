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
  code: "from math import ceil, sqrt\n\n\n# \u5404\u66F4\u65B0\u95A2\u6570\u306B\u306F\
    \ data \u306E\u6DFB\u5B57\u30921\u3064\u6E21\u3059\u3002que \u306E\u533A\u9593\
    \u306F\u534A\u958B [l, r)\u3002\ndef mos_algorithm(data, que, add_left, add_right,\
    \ del_left, del_right, answer):\n    n, q = len(data), len(que)\n    if not q:\n\
    \        return []\n    width = max(1, ceil(sqrt(1.5) * n / sqrt(q)))\n    order\
    \ = sorted(range(q), key=lambda i: (\n        que[i][0] // width,\n        -que[i][1]\
    \ if (que[i][0] // width) & 1 else que[i][1],\n    ))\n    l = r = 0\n    result\
    \ = []\n    for i in order:\n        lo, hi = que[i]\n        for j in range(l\
    \ - 1, lo - 1, -1):\n            add_left(j)\n        for j in range(r, hi):\n\
    \            add_right(j)\n        for j in range(l, lo):\n            del_left(j)\n\
    \        for j in range(r - 1, hi - 1, -1):\n            del_right(j)\n      \
    \  l, r = lo, hi\n        value = answer()\n        if not result:\n         \
    \   result = [value] * q\n        result[i] = value\n    return result\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/Mos_algorithm.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/Mos_algorithm.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/Mos_algorithm.py
- /library/algorithm_library/codon/techniques/Mos_algorithm.py.html
title: algorithm_library/codon/techniques/Mos_algorithm.py
---
