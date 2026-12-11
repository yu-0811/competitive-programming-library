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
    - https://github.com/yu-0811/competitive-programming-library
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# library: https://github.com/yu-0811/competitive-programming-library\nimport\
    \ sys\n\n\ndef bit_length(n: int) -> int:\n    return 64 - abs(n).__ctlz__()\n\
    \n\nstdin_lines = iter(sys.stdin)\n\n\ndef readline() -> str:\n    return next(stdin_lines,\
    \ \"\")\n\n\ndef input() -> str:\n    return readline().rstrip()\n\n\ndef ii()\
    \ -> int:\n    return int(input())\n\n\ndef ms() -> list[int]:\n    return list(map(int,\
    \ readline().split()))\n\n\ndef li() -> list[int]:\n    return ms()\n\n\ninf =\
    \ 10**18\nmod = 998244353\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/template.py
  requiredBy: []
  timestamp: '2026-12-11 16:29:36+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/template.py
layout: document
redirect_from:
- /library/algorithm_library/codon/template.py
- /library/algorithm_library/codon/template.py.html
title: algorithm_library/codon/template.py
---
