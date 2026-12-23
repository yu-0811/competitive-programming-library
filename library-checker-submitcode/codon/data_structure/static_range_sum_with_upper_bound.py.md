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
    - https://judge.yosupo.jp/problem/static_range_sum_with_upper_bound
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/static_range_sum_with_upper_bound\n\
    # include: algorithm_library/codon/techniques/TupleSort.py\n# include: algorithm_library/codon/data_structure/BIT.py\n\
    \n\ndef main():\n    nq = ms()\n    n, q = nq[0], nq[1]\n    a = ms()\n    events:\
    \ list[tuple[int, int, int, int, int]] = [\n        (a[i], 0, i, 0, 0) for i in\
    \ range(n)\n    ]\n    for i in range(q):\n        qr = ms()\n        events.append((qr[2],\
    \ 1, qr[0], qr[1], i))\n\n    cnt_bit = BIT([0] * n)\n    sum_bit = BIT([0] *\
    \ n)\n    ans_cnt = [0] * q\n    ans_sum = [0] * q\n    for val, kind, v0, v1,\
    \ idx in tuple_sort(events, 2):\n        if kind == 0:\n            cnt_bit.add(v0,\
    \ 1)\n            sum_bit.add(v0, val)\n        else:\n            ans_cnt[idx]\
    \ = cnt_bit.prod(v0, v1)\n            ans_sum[idx] = sum_bit.prod(v0, v1)\n\n\
    \    if q:\n        sys.stdout.write(\n            \"\\n\".join([f\"{ans_cnt[i]}\
    \ {ans_sum[i]}\" for i in range(q)]) + \"\\n\"\n        )\n\n\nif __name__ ==\
    \ \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/static_range_sum_with_upper_bound.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/static_range_sum_with_upper_bound.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/static_range_sum_with_upper_bound.py
- /library/library-checker-submitcode/codon/data_structure/static_range_sum_with_upper_bound.py.html
title: library-checker-submitcode/codon/data_structure/static_range_sum_with_upper_bound.py
---
