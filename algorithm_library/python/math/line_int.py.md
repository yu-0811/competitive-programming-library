---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: algorithm_library/python/math/circle_int.py
    title: algorithm_library/python/math/circle_int.py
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
  code: "from math import gcd\nfrom typing import Optional\n\nPoint = tuple[int, int]\n\
    Line = tuple[Point, Point]\nLineABC = tuple[int, int, int]  # ax + by + c = 0\n\
    \n\n# \u7B26\u53F7\u3092\u8FD4\u3059\u3002\u6B63: 1, \u8CA0: -1, 0: 0\ndef sgn(x:\
    \ int) -> int:\n    return (x > 0) - (x < 0)\n\n\n# 2\u70B9\u30FB2\u30D9\u30AF\
    \u30C8\u30EB\u304C\u7B49\u3057\u3044\u304B\ndef point_eq(p: Point, q: Point) ->\
    \ bool:\n    return p[0] == q[0] and p[1] == q[1]\n\n\n# set/sort \u7528\u306E\
    \u8F9E\u66F8\u9806\u6BD4\u8F03\ndef point_lt(p: Point, q: Point) -> bool:\n  \
    \  if p[0] != q[0]:\n        return p[0] < q[0]\n    return p[1] < q[1]\n\n\n\
    # \u30D9\u30AF\u30C8\u30EB p + q\ndef add(p: Point, q: Point) -> Point:\n    return\
    \ p[0] + q[0], p[1] + q[1]\n\n\n# \u30D9\u30AF\u30C8\u30EB p - q\ndef sub(p: Point,\
    \ q: Point) -> Point:\n    return p[0] - q[0], p[1] - q[1]\n\n\n# \u30D9\u30AF\
    \u30C8\u30EB p \u306E\u6574\u6570 k \u500D\ndef mul(p: Point, k: int) -> Point:\n\
    \    return p[0] * k, p[1] * k\n\n\n# \u76F4\u7DDA\u30FB\u7DDA\u5206 l \u306E\u65B9\
    \u5411\u30D9\u30AF\u30C8\u30EB B - A\ndef vec(l: Line) -> Point:\n    return sub(l[1],\
    \ l[0])\n\n\n# \u5185\u7A4D\ndef dot(p: Point, q: Point) -> int:\n    return p[0]\
    \ * q[0] + p[1] * q[1]\n\n\n# \u5916\u7A4D\ndef cross(p: Point, q: Point) -> int:\n\
    \    return p[0] * q[1] - p[1] * q[0]\n\n\n# \u30D9\u30AF\u30C8\u30EB\u306E\u9577\
    \u3055\u306E 2 \u4E57\ndef norm(p: Point) -> int:\n    return dot(p, p)\n\n\n\
    # 2\u70B9\u9593\u8DDD\u96E2\u306E 2 \u4E57\ndef dist2(p: Point, q: Point) -> int:\n\
    \    return norm(sub(p, q))\n\n\n# \u53CD\u6642\u8A08\u56DE\u308A\u306B 90 \u5EA6\
    \u56DE\u8EE2\ndef rotate90(p: Point) -> Point:\n    return -p[1], p[0]\n\n\n#\
    \ \u70B9 c \u304C\u6709\u5411\u7DDA\u5206 ab \u306B\u5BFE\u3057\u3066\u3069\u306E\
    \u4F4D\u7F6E\u306B\u3042\u308B\u304B\n# 1: \u53CD\u6642\u8A08\u56DE\u308A, -1:\
    \ \u6642\u8A08\u56DE\u308A, 2: a-b-c, -2: c-a-b, 0: a-c-b\ndef ccw(a: Point, b:\
    \ Point, c: Point) -> int:\n    ab = sub(b, a)\n    ac = sub(c, a)\n    cr = cross(ab,\
    \ ac)\n    if cr > 0:\n        return 1\n    if cr < 0:\n        return -1\n \
    \   if dot(ab, ac) < 0:\n        return 2\n    if norm(ab) < norm(ac):\n     \
    \   return -2\n    return 0\n\n\n# \u7570\u306A\u308B 2 \u70B9\u3092\u901A\u308B\
    \u76F4\u7DDA\u3092\u4FC2\u6570\u5F62\u5F0F\u306B\u5909\u63DB\u3059\u308B\ndef\
    \ line_to_abc(l: Line) -> LineABC:\n    assert not point_eq(*l)\n    dx, dy =\
    \ vec(l)\n    return dy, -dx, -cross(l[0], l[1])\n\n\n# \u540C\u4E00\u76F4\u7DDA\
    \u304C\u540C\u3058\u30BF\u30D7\u30EB\u306B\u306A\u308B\u3088\u3046\u3001\u4FC2\
    \u6570\u3092\u4E92\u3044\u306B\u7D20\u306B\u3057\u3066\u6700\u521D\u306E\u975E\
    \u96F6\u4FC2\u6570\u3092\u6B63\u306B\u3059\u308B\ndef normalize_line_abc(l: LineABC)\
    \ -> LineABC:\n    a, b, c = l\n    assert a != 0 or b != 0\n    g = gcd(a, b,\
    \ c)\n    if a < 0 or (a == 0 and b < 0):\n        g = -g\n    return a // g,\
    \ b // g, c // g\n\n\n# ax + by + c = 0 \u3092\u76F4\u7DDA\u4E0A\u306E 2 \u683C\
    \u5B50\u70B9\u306B\u5909\u63DB\u3059\u308B\u3002\u683C\u5B50\u70B9\u304C\u306A\
    \u3051\u308C\u3070 None\ndef line_from_abc(a: int, b: int, c: int) -> Optional[Line]:\n\
    \    g = gcd(a, b)\n    assert g != 0\n    if c % g != 0:\n        return None\n\
    \    a, b, c = a // g, b // g, c // g\n    if b == 0:\n        x = -c // a\n \
    \       return (x, 0), (x, 1)\n    # ax \u2261 -c (mod |b|) \u3092\u89E3\u304D\
    \u3001\u65B9\u5411\u30D9\u30AF\u30C8\u30EB (b, -a) \u3060\u3051\u79FB\u52D5\u3059\
    \u308B\n    x = -c * pow(a, -1, abs(b)) % abs(b)\n    y = (-c - a * x) // b\n\
    \    return (x, y), (x + b, y - a)\n\n\n# \u70B9 p \u304C\u76F4\u7DDA l \u4E0A\
    \u306B\u3042\u308B\u304B\ndef point_on_line(p: Point, l: Line) -> bool:\n    return\
    \ cross(sub(p, l[0]), vec(l)) == 0\n\n\n# \u70B9 p \u304C\u4FC2\u6570\u5F62\u5F0F\
    \u306E\u76F4\u7DDA l \u4E0A\u306B\u3042\u308B\u304B\ndef point_on_line_abc(p:\
    \ Point, l: LineABC) -> bool:\n    a, b, c = l\n    return a * p[0] + b * p[1]\
    \ + c == 0\n\n\n# \u70B9 p \u304C\u7DDA\u5206 l \u4E0A\u306B\u3042\u308B\u304B\
    \ndef point_on_segment(p: Point, l: Line) -> bool:\n    return point_on_line(p,\
    \ l) and dot(sub(p, l[0]), sub(p, l[1])) <= 0\n\n\n# \u7570\u306A\u308B 2 \u70B9\
    \ p, q \u3092\u7D50\u3076\u7DDA\u5206\u306E\u5782\u76F4\u4E8C\u7B49\u5206\u7DDA\
    \ ax + by + c = 0 \u306E (a, b, c) \u3092\u8FD4\u3059\n# \u76F4\u7DDA\u4E0A\u306B\
    \u683C\u5B50\u70B9\u304C\u306A\u3044\u5834\u5408\u3082\u3042\u308B\u305F\u3081\
    \u3001\u6574\u6570\u4FC2\u6570\u3067\u8868\u3059\ndef perpendicular_bisector_abc(p:\
    \ Point, q: Point) -> LineABC:\n    assert not point_eq(p, q)\n    dx, dy = sub(q,\
    \ p)\n    return 2 * dx, 2 * dy, norm(p) - norm(q)\n\n\n# 2\u76F4\u7DDA\u304C\u5E73\
    \u884C\u304B\ndef is_parallel(l1: Line, l2: Line) -> bool:\n    return cross(vec(l1),\
    \ vec(l2)) == 0\n\n\n# \u4FC2\u6570\u5F62\u5F0F\u306E 2 \u76F4\u7DDA\u304C\u5E73\
    \u884C\u304B\ndef is_parallel_abc(l1: LineABC, l2: LineABC) -> bool:\n    return\
    \ l1[0] * l2[1] == l1[1] * l2[0]\n\n\n# 2\u76F4\u7DDA\u304C\u76F4\u4EA4\u3059\u308B\
    \u304B\ndef is_orthogonal(l1: Line, l2: Line) -> bool:\n    return dot(vec(l1),\
    \ vec(l2)) == 0\n\n\n# \u4FC2\u6570\u5F62\u5F0F\u306E 2 \u76F4\u7DDA\u304C\u76F4\
    \u4EA4\u3059\u308B\u304B\ndef is_orthogonal_abc(l1: LineABC, l2: LineABC) -> bool:\n\
    \    return l1[0] * l2[0] + l1[1] * l2[1] == 0\n\n\n# 2\u76F4\u7DDA\u304C\u5171\
    \u901A\u70B9\u3092\u6301\u3064\u304B\u3002\u4E00\u81F4\u3059\u308B\u5834\u5408\
    \u3082 True\ndef line_intersect(l1: Line, l2: Line) -> bool:\n    return not is_parallel(l1,\
    \ l2) or point_on_line(l1[0], l2)\n\n\n# \u4FC2\u6570\u5F62\u5F0F\u306E 2 \u76F4\
    \u7DDA\u304C\u5171\u901A\u70B9\u3092\u6301\u3064\u304B\u3002\u4E00\u81F4\u3059\
    \u308B\u5834\u5408\u3082 True\ndef line_intersect_abc(l1: LineABC, l2: LineABC)\
    \ -> bool:\n    if not is_parallel_abc(l1, l2): # \u540C\u4E00\u76F4\u7DDA\u306A\
    \u3089\n        return True\n    a, b, c = l1\n    d, e, f = l2\n    return a\
    \ * f == c * d and b * f == c * e\n\n\n# 2\u7DDA\u5206\u304C\u4EA4\u5DEE\u3059\
    \u308B\u304B\u3002\u7AEF\u70B9\u3067\u63A5\u3059\u308B\u5834\u5408\u3082 True\n\
    def segment_intersect(l1: Line, l2: Line) -> bool:\n    return (\n        ccw(l1[0],\
    \ l1[1], l2[0]) * ccw(l1[0], l1[1], l2[1]) <= 0\n        and ccw(l2[0], l2[1],\
    \ l1[0]) * ccw(l2[0], l2[1], l1[1]) <= 0\n    )\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/math/line_int.py
  requiredBy:
  - algorithm_library/python/math/circle_int.py
  timestamp: '2026-12-19 00:30:08+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/math/line_int.py
layout: document
redirect_from:
- /library/algorithm_library/python/math/line_int.py
- /library/algorithm_library/python/math/line_int.py.html
title: algorithm_library/python/math/line_int.py
---
