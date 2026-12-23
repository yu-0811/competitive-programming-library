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
    - https://judge.yosupo.jp/problem/associative_array
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/associative_array\n# include:\
    \ algorithm_library/codon/techniques/TupleSort.py\n\n\ndef main():\n    Q = ii()\n\
    \    ops: list[tuple[int, int]] = []\n    ans: list[int] = []\n    for _ in range(Q):\n\
    \        op = ms()\n        if op[0] == 0:\n            ops.append((op[1], op[2]))\n\
    \        else:\n            # \u66F8\u304D\u8FBC\u3080\u5024\u306F\u975E\u8CA0\
    \u306A\u306E\u3067\u3001\u8AAD\u307F\u51FA\u3057\u306F\u51FA\u529B\u5148\u3092\
    \u8CA0\u6570\u3067\u8A18\u9332\u3059\u308B\u3002\n            ops.append((op[1],\
    \ ~len(ans)))\n            ans.append(0)\n\n    # \u540C\u3058\u30AD\u30FC\u306E\
    \u64CD\u4F5C\u306F\u5165\u529B\u9806\u306E\u307E\u307E\u51E6\u7406\u3059\u308B\
    \u3002\n    prev = -1\n    value = 0\n    for key, x in tuple_sort(ops, 1):\n\
    \        if key != prev:\n            prev = key\n            value = 0\n    \
    \    if x < 0:\n            ans[~x] = value\n        else:\n            value\
    \ = x\n    if ans:\n        sys.stdout.write(\"\\n\".join([str(x) for x in ans])\
    \ + \"\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/data_structure/associative_array.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/data_structure/associative_array.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/data_structure/associative_array.py
- /library/library-checker-submitcode/codon/data_structure/associative_array.py.html
title: library-checker-submitcode/codon/data_structure/associative_array.py
---
