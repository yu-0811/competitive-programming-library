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
  code: "def tention(grid: list[list[int]]) -> list[list[int]]:\n    # \u7A7A\u914D\
    \u5217\u3067\u306F\u8EE2\u7F6E\u3082\u7A7A\u3002\u884C\u306E\u9577\u3055\u304C\
    \u7570\u306A\u308B\u5834\u5408\u306F\u6700\u77ED\u884C\u307E\u3067\u3002\n   \
    \ width = min(len(row) for row in grid) if grid else 0\n    return [[row[j] for\
    \ row in grid] for j in range(width)]\n\n\ndef two_dimension_list_rotate_R90(grid:\
    \ list[list[int]]) -> list[list[int]]:\n    return tention(grid[::-1])\n\n\ndef\
    \ two_dimension_list_rotate_L90(grid: list[list[int]]) -> list[list[int]]:\n \
    \   return tention(grid)[::-1]\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/Rotate.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/Rotate.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/Rotate.py
- /library/algorithm_library/codon/techniques/Rotate.py.html
title: algorithm_library/codon/techniques/Rotate.py
---
