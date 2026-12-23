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
    - https://judge.yosupo.jp/problem/static_range_frequency
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/static_range_frequency\n# include:\
    \ algorithm_library/codon/techniques/TupleSort.py\n\n\ndef main():\n    nq = ms()\n\
    \    q = nq[1]\n    events: list[tuple[int, int, int]] = [(x, i, 0) for i, x in\
    \ enumerate(ms())]\n    for i in range(q):\n        qr = ms()\n        l, r, x\
    \ = qr[0], qr[1], qr[2]\n        # \u540C\u3058\u5024\u30FB\u4F4D\u7F6E\u3067\u306F\
    \u3001\u51FA\u73FE\u3092\u6570\u3048\u308B\u524D\u306B\u533A\u9593\u7AEF\u3067\
    \u306E\u7D2F\u7A4D\u500B\u6570\u3092\u8A18\u9332\u3059\u308B\u3002\n        events.append((x,\
    \ l, ~(2 * i)))\n        events.append((x, r, ~(2 * i + 1)))\n\n    prefix = [0]\
    \ * (2 * q)\n    prev = -1\n    count = 0\n    for x, _, event in tuple_sort(events):\n\
    \        if x != prev:\n            prev = x\n            count = 0\n        if\
    \ event < 0:\n            prefix[~event] = count\n        else:\n            count\
    \ += 1\n    ans = [str(prefix[i + 1] - prefix[i]) for i in range(0, 2 * q, 2)]\n\
    \    if ans:\n        sys.stdout.write(\"\\n\".join(ans) + \"\\n\")\n\n\nif __name__\
    \ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/static_range_frequency_tuple_sort.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/static_range_frequency_tuple_sort.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/static_range_frequency_tuple_sort.py
- /library/library-checker-submitcode/codon/data_structure/static_range_frequency_tuple_sort.py.html
title: library-checker-submitcode/codon/data_structure/static_range_frequency_tuple_sort.py
---
