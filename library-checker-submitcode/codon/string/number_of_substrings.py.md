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
    - https://judge.yosupo.jp/problem/number_of_substrings
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/number_of_substrings\n# include:\
    \ algorithm_library/codon/string/SuffixArray.py\n\n\ndef main():\n    S = input()\n\
    \    sa = suffix_array(S)\n    n = len(S)\n    ans = n * (n + 1) // 2 - sum(lcp_array(S,\
    \ sa))\n    sys.stdout.write(f\"{ans}\\n\")\n\n\nif __name__ == \"__main__\":\n\
    \    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/string/number_of_substrings.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/string/number_of_substrings.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/string/number_of_substrings.py
- /library/library-checker-submitcode/codon/string/number_of_substrings.py.html
title: library-checker-submitcode/codon/string/number_of_substrings.py
---
