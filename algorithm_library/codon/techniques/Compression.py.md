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
  code: "# \u5EA7\u6A19\u5727\u7E2E\n# \u6574\u6570\u5217\u3067\u5FA9\u5143\u7528\u306E\
    \u6607\u9806\u306E\u5024\u3082\u5FC5\u8981\u306A\u3089 TupleSort.py \u306E radix_compression\
    \ \u3092\u4F7F\u3048\u308B\u3002\n# ex. A=[2,9,9,7,9,2,4] -> \u8FD4\u308A\u5024\
    =[0,3,3,2,3,0,1]\ndef compression(A):\n    Adic = {x: i for i, x in enumerate(sorted(set(A)))}\n\
    \    return [Adic[A[i]] for i in range(len(A))]\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/Compression.py
  requiredBy: []
  timestamp: '2026-12-26 10:05:07+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/Compression.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/Compression.py
- /library/algorithm_library/codon/techniques/Compression.py.html
title: algorithm_library/codon/techniques/Compression.py
---
