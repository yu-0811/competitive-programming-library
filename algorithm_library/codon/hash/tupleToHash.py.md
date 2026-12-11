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
  code: "# \u5404\u6210\u5206\u306F 0 \u4EE5\u4E0A 2^22 \u672A\u6E80\u3002\u5168\u4F53\
    \u3067 66 \u30D3\u30C3\u30C8\u4F7F\u3046\u3002\ndef to_hash(x: int, y: int, z:\
    \ int) -> UInt[128]:\n    return (UInt[128](x) << UInt[128](44)) | (UInt[128](y)\
    \ << UInt[128](22)) | UInt[128](z)\n\n\ndef rev(h: UInt[128]) -> tuple[int, int,\
    \ int]:\n    mask = UInt[128]((1 << 22) - 1)\n    return int((h >> UInt[128](44))\
    \ & mask), int((h >> UInt[128](22)) & mask), int(h & mask)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/hash/tupleToHash.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/hash/tupleToHash.py
layout: document
redirect_from:
- /library/algorithm_library/codon/hash/tupleToHash.py
- /library/algorithm_library/codon/hash/tupleToHash.py.html
title: algorithm_library/codon/hash/tupleToHash.py
---
