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
    - https://judge.yosupo.jp/problem/static_range_mode_query
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/static_range_mode_query\n# include:\
    \ algorithm_library/codon/techniques/Compression.py\n\n\ndef main():\n    nq =\
    \ ms()\n    n, q = nq[0], nq[1]\n    a = ms()\n    if q == 0:\n        return\n\
    \    comp = compression(a)\n    m = max(comp) + 1\n    orig = [0] * m\n    for\
    \ i in range(n):\n        orig[comp[i]] = a[i]\n\n    block = max(1, n // max(1,\
    \ int(q ** 0.5)))\n    num_blocks = (n + block - 1) // block\n    buckets: list[list[tuple[int,\
    \ int, int]]] = [[] for _ in range(num_blocks)]\n    ans_val = [0] * q\n    ans_cnt\
    \ = [0] * q\n    freq = [0] * m\n\n    for qi in range(q):\n        lr = ms()\n\
    \        l, r = lr[0], lr[1]\n        bl = l // block\n        border = (bl +\
    \ 1) * block\n        if r <= border:\n            best_c = 0\n            best_v\
    \ = 0\n            for i in range(l, r):\n                v = comp[i]\n      \
    \          c = freq[v] + 1\n                freq[v] = c\n                if c\
    \ > best_c:\n                    best_c = c\n                    best_v = v\n\
    \            for i in range(l, r):\n                freq[comp[i]] = 0\n      \
    \      ans_val[qi] = orig[best_v]\n            ans_cnt[qi] = best_c\n        else:\n\
    \            buckets[bl].append((r, l, qi))\n\n    for bl in range(num_blocks):\n\
    \        qs = buckets[bl]\n        if not qs:\n            continue\n        qs.sort()\n\
    \        border = (bl + 1) * block\n        cur_r = border\n        best_c = 0\n\
    \        best_v = 0\n        for r, l, qi in qs:\n            while cur_r < r:\n\
    \                v = comp[cur_r]\n                c = freq[v] + 1\n          \
    \      freq[v] = c\n                if c > best_c:\n                    best_c\
    \ = c\n                    best_v = v\n                cur_r += 1\n          \
    \  tmp_c = best_c\n            tmp_v = best_v\n            for i in range(l, border):\n\
    \                v = comp[i]\n                c = freq[v] + 1\n              \
    \  freq[v] = c\n                if c > tmp_c:\n                    tmp_c = c\n\
    \                    tmp_v = v\n            ans_val[qi] = orig[tmp_v]\n      \
    \      ans_cnt[qi] = tmp_c\n            for i in range(l, border):\n         \
    \       freq[comp[i]] -= 1\n        for i in range(border, cur_r):\n         \
    \   freq[comp[i]] = 0\n\n    sys.stdout.write(\n        \"\\n\".join([f\"{ans_val[i]}\
    \ {ans_cnt[i]}\" for i in range(q)]) + \"\\n\"\n    )\n\n\nif __name__ == \"__main__\"\
    :\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/techniques/static_range_mode_query.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/techniques/static_range_mode_query.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/techniques/static_range_mode_query.py
- /library/library-checker-submitcode/codon/techniques/static_range_mode_query.py.html
title: library-checker-submitcode/codon/techniques/static_range_mode_query.py
---
