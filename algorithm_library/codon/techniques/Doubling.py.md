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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\ndef doubling(nxt:\
    \ list[int], max_steps: int) -> list[list[int]]:\n    \"\"\"dp[i][v] \u306B v\
    \ \u304B\u3089 2**i \u56DE\u9077\u79FB\u3057\u305F\u5148\u3092\u683C\u7D0D\u3059\
    \u308B\u3002\"\"\"\n    dp = [nxt[:]]\n    for _ in range(1, bit_length(max_steps)):\n\
    \        prev = dp[-1]\n        dp.append([prev[v] for v in prev])\n    return\
    \ dp\n\n\ndef query(dp: list[list[int]], v: int, k: int) -> int:\n    \"\"\"v\
    \ \u304B\u3089 k \u56DE\u9077\u79FB\u3057\u305F\u5148\u3092\u8FD4\u3059\u3002\"\
    \"\"\n    while k:\n        v = dp[k.__cttz__()][v]\n        k &= k - 1\n    return\
    \ v\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/Doubling.py
  requiredBy: []
  timestamp: '2026-12-11 16:29:36+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/Doubling.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/Doubling.py
- /library/algorithm_library/codon/techniques/Doubling.py.html
title: algorithm_library/codon/techniques/Doubling.py
---
