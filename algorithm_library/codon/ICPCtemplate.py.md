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
  code: "# \u5165\u51FA\u529B\u3068\u5171\u901A\u5B9A\u6570\u306F template.py \u3092\
    \u5148\u306B\u8CBC\u308B\u3002\n\n\n# \u30CF\u30C3\u30B7\u30E5\u53EF\u80FD\u306A\
    \u4F4D\u7F6E\u5F15\u6570\u306E\u30BF\u30D7\u30EB\u578B\u3068\u623B\u308A\u5024\
    \u306E\u578B\u3092\u6307\u5B9A\u3059\u308B\u3002\ndef cache(f, Key: type, Value:\
    \ type):\n    memo: dict[Key, Value] = {}\n\n    def call(*args):\n        if\
    \ args not in memo:\n            memo[args] = f(*args)\n        return memo[args]\n\
    \n    return call\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/ICPCtemplate.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/ICPCtemplate.py
layout: document
redirect_from:
- /library/algorithm_library/codon/ICPCtemplate.py
- /library/algorithm_library/codon/ICPCtemplate.py.html
title: algorithm_library/codon/ICPCtemplate.py
---
