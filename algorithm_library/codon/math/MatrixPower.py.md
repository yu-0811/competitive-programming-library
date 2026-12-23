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
  code: "# Codon \u306E % \u306F\u8CA0\u306E\u4F59\u308A\u3092\u8FD4\u3057\u5F97\u308B\
    \u306E\u3067 [0, mod) \u306B\u305D\u308D\u3048\u308B\u3002\ndef _matrix_mod(x:\
    \ int, mod: int):\n    if 0 <= x < mod:\n        return x\n    r = x % mod\n \
    \   return r + mod if r < 0 else r\n\n\n# \u53F3\u8FBA\u306F\u5404\u8981\u7D20\
    \u304C 30 \u30D3\u30C3\u30C8\u306B\u53CE\u307E\u308C\u3070\u305D\u306E\u307E\u307E\
    \u4F7F\u3046\u3002\n# \u305D\u308C\u4EE5\u5916\u306F\u5270\u4F59\u3092\u53D6\u308B\
    \u3002\u884C\u5217\u540C\u58EB\u306E\u7A4D\u3067\u306F\u5168\u884C\u3067\u4F7F\
    \u3044\u56DE\u3059\u3002\ndef _matrix_rhs(M: list[list[int]], mod: int):\n   \
    \ if mod > 1 << 30:\n        return M\n    mask = 0\n    for row in M:\n     \
    \   assert len(row) == len(M[0])\n        for x in row:\n            mask |= x\n\
    \    if 0 <= mask < 1 << 30:\n        return M\n    return [[_matrix_mod(x, mod)\
    \ for x in row] for row in M]\n\n\ndef _vec_mul(v: list[int], M: list[list[int]],\
    \ mod: int):\n    k = len(v)\n    assert k == len(M)\n    n = len(M[0]) if M else\
    \ 0\n    res = [0] * n\n    if mod > 1 << 30:\n        # 64 \u30D3\u30C3\u30C8\
    \u306B\u7A4D\u548C\u304C\u53CE\u307E\u3089\u306A\u3044\u5834\u5408\u3082\u3001\
    \u5165\u529B\u3092\u72ED\u3044\u578B\u306B\u5207\u308A\u8A70\u3081\u306A\u3044\
    \u3002\n        for i in range(k):\n            if v[i]:\n                a, row\
    \ = Int[128](v[i]), M[i]\n                for j in range(n):\n               \
    \     t = Int[128](res[j]) + a * Int[128](row[j])\n                    r = int(t\
    \ % Int[128](mod))\n                    res[j] = r + mod if r < 0 else r\n   \
    \     return res\n\n    # 4 \u9805\u306E\u548C\u306F bound \u672A\u6E80\u3002\u7D2F\
    \u7A4D\u5024\u3082 bound \u672A\u6E80\u306B\u4FDD\u3064\u3068\u3001\n    # \u52A0\
    \u7B97\u76F4\u5F8C\u3067\u3082 2**63 \u672A\u6E80\u306B\u306A\u308A\u3001\u5270\
    \u4F59\u6F14\u7B97\u3092\u6700\u5F8C\u306E 1 \u56DE\u306B\u3067\u304D\u308B\u3002\
    \n    bound = mod << 32\n    out = res.arr.ptr\n    rem = k & 3\n    for i in\
    \ range(rem):\n        a = _matrix_mod(v[i], mod)\n        row = M[i].arr.ptr\n\
    \        for j in range(n):\n            out[j] += a * row[j]\n    for i in range(rem,\
    \ k, 4):\n        a, b = _matrix_mod(v[i], mod), _matrix_mod(v[i + 1], mod)\n\
    \        c, d = _matrix_mod(v[i + 2], mod), _matrix_mod(v[i + 3], mod)\n     \
    \   if a or b or c or d:\n            A, B = M[i].arr.ptr, M[i + 1].arr.ptr\n\
    \            C, D = M[i + 2].arr.ptr, M[i + 3].arr.ptr\n            for j in range(n):\n\
    \                t = out[j] + a*A[j] + b*B[j] + c*C[j] + d*D[j]\n            \
    \    out[j] = t - bound if t >= bound else t\n    for j in range(n):\n       \
    \ out[j] %= mod\n    return res\n\n\n# \u884C\u30D9\u30AF\u30C8\u30EB v \u3068\
    \u884C\u5217 M \u306E\u7A4D\u3002M \u306F\u9577\u65B9\u5F62\u3067\u3082\u3088\u3044\
    \u3002\ndef vec_mul(v: list[int], M: list[list[int]], mod: int):\n    assert mod\
    \ > 0\n    return _vec_mul(v, _matrix_rhs(M, mod), mod)\n\n\n# \u884C\u5217 A\
    \ \u3068\u884C\u5217 B \u306E\u7A4D\u3092\u8FD4\u3059\ndef mat_mul(A: list[list[int]],\
    \ B: list[list[int]], mod: int):\n    assert mod > 0\n    rhs = _matrix_rhs(B,\
    \ mod)\n    return [_vec_mul(row, rhs, mod) for row in A]\n\n\n# \u884C\u5217\u7D2F\
    \u4E57 M^K\ndef mat_pow(M: list[list[int]], K: int, mod: int):\n    assert mod\
    \ > 0\n    res = []\n    while K > 0:\n        if K & 1:\n            if not res:\n\
    \                # \u6700\u521D\u306E\u5358\u4F4D\u884C\u5217\u3068\u306E\u7A4D\
    \u306F\u3001\u5270\u4F59\u3092\u53D6\u3063\u305F\u30B3\u30D4\u30FC\u3067\u7F6E\
    \u304D\u63DB\u3048\u308B\n                res = [[_matrix_mod(x, mod) for x in\
    \ row] for row in M]\n            else:\n                res = mat_mul(M, res,\
    \ mod)\n        K >>= 1\n        if K:\n            M = mat_mul(M, M, mod)\n\n\
    \    if not res:\n        res = [[0] * len(M) for _ in range(len(M))]\n      \
    \  for i in range(len(M)):\n            res[i][i] = 1 % mod\n    return res\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/math/MatrixPower.py
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/math/MatrixPower.py
layout: document
redirect_from:
- /library/algorithm_library/codon/math/MatrixPower.py
- /library/algorithm_library/codon/math/MatrixPower.py.html
title: algorithm_library/codon/math/MatrixPower.py
---
