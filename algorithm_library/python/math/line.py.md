---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: algorithm_library/python/math/Polygon.py
    title: algorithm_library/python/math/Polygon.py
  - icon: ':warning:'
    path: algorithm_library/python/math/circle.py
    title: algorithm_library/python/math/circle.py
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
  code: "import math\n\neps = 1e-10\nINF = 10**18\n\nPoint = tuple[float, float]\n\
    Line = tuple[Point, Point]\nLineABC = tuple[float, float, float]  # ax + by +\
    \ c = 0\n\n\n# \u88DC\u52A9\u95A2\u6570\n# \u8AA4\u5DEE\u4ED8\u304D\u3067\u7B26\
    \u53F7\u3092\u8FD4\u3059\u3002\u6B63: 1, \u8CA0: -1, \u307B\u307C 0: 0\ndef sgn(x:\
    \ float) -> int:\n    if x > eps:\n        return 1\n    if x < -eps:\n      \
    \  return -1\n    return 0\n\n\n# 2\u70B9\u30FB2\u30D9\u30AF\u30C8\u30EB\u304C\
    \u8AA4\u5DEE\u4ED8\u304D\u3067\u7B49\u3057\u3044\u304B\ndef point_eq(p: Point,\
    \ q: Point) -> bool:\n    return abs(p[0] - q[0]) < eps and abs(p[1] - q[1]) <\
    \ eps\n\n\n# set/sort \u7528\u306E\u8F9E\u66F8\u9806\u6BD4\u8F03\u3002\u8AA4\u5DEE\
    \u4ED8\u304D\u306A\u306E\u3067\u53B3\u5BC6\u306A\u5168\u9806\u5E8F\u304C\u5FC5\
    \u8981\u306A\u7528\u9014\u306B\u306F\u6CE8\u610F\ndef point_lt(p: Point, q: Point)\
    \ -> bool:\n    if abs(p[0] - q[0]) >= eps:\n        return p[0] < q[0]\n    return\
    \ p[1] < q[1] - eps\n\n\n# \u30D9\u30AF\u30C8\u30EB p + q\ndef add(p: Point, q:\
    \ Point) -> Point:\n    return p[0] + q[0], p[1] + q[1]\n\n\n# \u30D9\u30AF\u30C8\
    \u30EB p - q\ndef sub(p: Point, q: Point) -> Point:\n    return p[0] - q[0], p[1]\
    \ - q[1]\n\n\n# \u30D9\u30AF\u30C8\u30EB p \u306E k \u500D\ndef mul(p: Point,\
    \ k: float) -> Point:\n    return p[0] * k, p[1] * k\n\n\n# \u30D9\u30AF\u30C8\
    \u30EB p \u3092 k \u3067\u5272\u308B\ndef div(p: Point, k: float) -> Point:\n\
    \    return p[0] / k, p[1] / k\n\n\n# \u76F4\u7DDA\u30FB\u7DDA\u5206 l \u306E\u65B9\
    \u5411\u30D9\u30AF\u30C8\u30EB B - A\ndef vec(l: Line) -> Point:\n    return sub(l[1],\
    \ l[0])\n\n\n# \u5185\u7A4D\ndef dot(p: Point, q: Point) -> float:\n    return\
    \ p[0] * q[0] + p[1] * q[1]\n\n\n# \u5916\u7A4D\ndef cross(p: Point, q: Point)\
    \ -> float:\n    return p[0] * q[1] - p[1] * q[0]\n\n\n# \u30D9\u30AF\u30C8\u30EB\
    \u306E\u9577\u3055\u306E 2 \u4E57\ndef norm(p: Point) -> float:\n    return dot(p,\
    \ p)\n\n\n# \u30D9\u30AF\u30C8\u30EB\u306E\u9577\u3055\ndef length(p: Point) ->\
    \ float:\n    return math.hypot(p[0], p[1])\n\n\n# 2\u70B9\u9593\u8DDD\u96E2\n\
    def dist(p: Point, q: Point) -> float:\n    return length(sub(p, q))\n\n\n# \u53CD\
    \u6642\u8A08\u56DE\u308A\u306B 90 \u5EA6\u56DE\u8EE2\ndef rotate90(p: Point) ->\
    \ Point:\n    return -p[1], p[0]\n\n\n# \u53CD\u6642\u8A08\u56DE\u308A\u306B theta\
    \ \u30E9\u30B8\u30A2\u30F3\u56DE\u8EE2\ndef rotate(p: Point, theta: float) ->\
    \ Point:\n    c = math.cos(theta)\n    s = math.sin(theta)\n    return c * p[0]\
    \ - s * p[1], s * p[0] + c * p[1]\n\n\n# \u70B9 c \u304C\u6709\u5411\u7DDA\u5206\
    \ ab \u306B\u5BFE\u3057\u3066\u3069\u306E\u4F4D\u7F6E\u306B\u3042\u308B\u304B\n\
    # 1: \u53CD\u6642\u8A08\u56DE\u308A, -1: \u6642\u8A08\u56DE\u308A, 2: a-b-c, -2:\
    \ c-a-b, 0: a-c-b\ndef ccw(a: Point, b: Point, c: Point) -> int:\n    ab = sub(b,\
    \ a)\n    ac = sub(c, a)\n    cr = cross(ab, ac)\n    if cr > eps:\n        return\
    \ 1\n    if cr < -eps:\n        return -1\n    if dot(ab, ac) < -eps:\n      \
    \  return 2\n    if norm(ab) < norm(ac) - eps:\n        return -2\n    return\
    \ 0\n\n\n# /////////////////////////////////////////////\n\n\n# \u7570\u306A\u308B\
    \ 2 \u70B9\u3092\u901A\u308B\u76F4\u7DDA\u3092\u4FC2\u6570\u5F62\u5F0F\u306B\u5909\
    \u63DB\u3059\u308B\ndef line_to_abc(l: Line) -> LineABC:\n    assert not point_eq(*l)\n\
    \    dx, dy = vec(l)\n    return dy, -dx, -cross(l[0], l[1])\n\n\n# ax + by +\
    \ c = 0 \u3092\u76F4\u7DDA\u4E0A\u306E 2 \u70B9\u306B\u5909\u63DB\u3059\u308B\n\
    def line_from_abc(a: float, b: float, c: float) -> Line:\n    assert a != 0 or\
    \ b != 0\n    # \u7D76\u5BFE\u5024\u306E\u5927\u304D\u3044\u4FC2\u6570\u3067\u5272\
    \u308A\u3001\u5207\u7247\u306E\u5927\u304D\u3055\u306B\u5408\u308F\u305B\u3066\
    \ 2 \u70B9\u3092\u96E2\u3059\n    if abs(a) > abs(b):\n        x = -c / a\n  \
    \      t = max(1.0, abs(x))\n        return (x, 0.0), (x - (b / a) * t, t)\n \
    \   y = -c / b\n    t = max(1.0, abs(y))\n    return (0.0, y), (t, y - (a / b)\
    \ * t)\n\n\n# \u70B9 p \u304C\u76F4\u7DDA l \u4E0A\u306B\u3042\u308B\u304B\ndef\
    \ point_on_line(p: Point, l: Line) -> bool:\n    return abs(cross(sub(p, l[0]),\
    \ vec(l))) < eps\n\n\n# \u70B9 p \u304C\u7DDA\u5206 l \u4E0A\u306B\u3042\u308B\
    \u304B\ndef point_on_segment(p: Point, l: Line) -> bool:\n    return point_on_line(p,\
    \ l) and dot(sub(p, l[0]), sub(p, l[1])) < eps\n\n\n# \u7570\u306A\u308B 2 \u70B9\
    \ p, q \u3092\u7D50\u3076\u7DDA\u5206\u306E\u5782\u76F4\u4E8C\u7B49\u5206\u7DDA\
    \u3092\u3001\u4E2D\u70B9\u3068\u76F4\u7DDA\u4E0A\u306E\u3082\u3046 1 \u70B9\u3067\
    \u8FD4\u3059\ndef perpendicular_bisector(p: Point, q: Point) -> Line:\n    assert\
    \ not point_eq(p, q)\n    m = mul(add(p, q), 0.5)\n    return m, add(m, rotate90(sub(q,\
    \ p)))\n\n\n# \u7570\u306A\u308B 2 \u70B9 p, q \u3092\u7D50\u3076\u7DDA\u5206\u306E\
    \u5782\u76F4\u4E8C\u7B49\u5206\u7DDA\u3092\u4FC2\u6570\u5F62\u5F0F\u3067\u8FD4\
    \u3059\ndef perpendicular_bisector_abc(p: Point, q: Point) -> LineABC:\n    assert\
    \ not point_eq(p, q)\n    d = sub(q, p)\n    return d[0], d[1], -dot(d, mul(add(p,\
    \ q), 0.5))\n\n\n# \u70B9 p \u304B\u3089\u76F4\u7DDA l \u3078\u4E0B\u308D\u3057\
    \u305F\u5782\u7DDA\u306E\u8DB3\ndef projection(p: Point, l: Line) -> Point:\n\
    \    v = vec(l)\n    return add(l[0], mul(v, dot(sub(p, l[0]), v) / norm(v)))\n\
    \n\n# \u70B9 p \u3092\u76F4\u7DDA l \u306B\u95A2\u3057\u3066\u5BFE\u79F0\u79FB\
    \u52D5\u3057\u305F\u70B9\ndef reflection(p: Point, l: Line) -> Point:\n    return\
    \ sub(mul(projection(p, l), 2), p)\n\n\n# \u70B9 p \u3068\u76F4\u7DDA l \u306E\
    \u8DDD\u96E2\ndef point_line_distance(p: Point, l: Line) -> float:\n    return\
    \ abs(cross(sub(p, l[0]), vec(l))) / length(vec(l))\n\n\n# \u70B9 p \u3068\u7DDA\
    \u5206 l \u306E\u8DDD\u96E2\ndef point_segment_distance(p: Point, l: Line) ->\
    \ float:\n    v = vec(l)\n    if dot(sub(p, l[0]), v) < 0:\n        return dist(p,\
    \ l[0])\n    if dot(sub(p, l[1]), v) > 0:\n        return dist(p, l[1])\n    return\
    \ point_line_distance(p, l)\n\n\n# 2\u76F4\u7DDA\u304C\u5E73\u884C\u304B\ndef\
    \ is_parallel(l1: Line, l2: Line) -> bool:\n    return abs(cross(vec(l1), vec(l2)))\
    \ < eps\n\n\n# 2\u76F4\u7DDA\u304C\u76F4\u4EA4\u3059\u308B\u304B\ndef is_orthogonal(l1:\
    \ Line, l2: Line) -> bool:\n    return abs(dot(vec(l1), vec(l2))) < eps\n\n\n\
    # 2\u76F4\u7DDA\u304C\u5171\u901A\u70B9\u3092\u6301\u3064\u304B\u3002\u4E00\u81F4\
    \u3059\u308B\u5834\u5408\u3082 True\ndef line_intersect(l1: Line, l2: Line) ->\
    \ bool:\n    return not is_parallel(l1, l2) or point_on_line(l1[0], l2)\n\n\n\
    # \u4FC2\u6570\u5F62\u5F0F\u306E 2 \u76F4\u7DDA\u304C\u5171\u901A\u70B9\u3092\u6301\
    \u3064\u304B\u3002\u4E00\u81F4\u3059\u308B\u5834\u5408\u3082 True\ndef line_intersect_abc(l1:\
    \ LineABC, l2: LineABC) -> bool:\n    a, b, c = l1\n    d, e, f = l2\n    # \u4FC2\
    \u6570\u306E\u500D\u7387\u306B\u4F9D\u5B58\u3057\u306A\u3044\u3088\u3046\u3001\
    \u6CD5\u7DDA\u306E\u9577\u3055\u3092 1 \u306B\u63C3\u3048\u308B\n    u, v = math.hypot(a,\
    \ b), math.hypot(d, e)\n    assert u > 0 and v > 0\n    a, b, c = a / u, b / u,\
    \ c / u\n    d, e, f = d / v, e / v, f / v\n    if abs(a * e - b * d) >= eps:\n\
    \        return True\n    offset = c - f if a * d + b * e > 0 else c + f\n   \
    \ return abs(offset) < eps\n\n\n# 2\u76F4\u7DDA\u306E\u4EA4\u70B9\u3002\u5E73\u884C\
    \u306A\u5834\u5408\u306F assert \u3067\u843D\u3068\u3059\ndef line_intersection(l1:\
    \ Line, l2: Line) -> Point:\n    assert not is_parallel(l1, l2)\n    v1 = vec(l1)\n\
    \    v2 = vec(l2)\n    return add(l1[0], mul(v1, cross(sub(l2[0], l1[0]), v2)\
    \ / cross(v1, v2)))\n\n\n# 2\u7DDA\u5206\u304C\u4EA4\u5DEE\u3059\u308B\u304B\u3002\
    \u7AEF\u70B9\u3067\u63A5\u3059\u308B\u5834\u5408\u3082 True\ndef segment_intersect(l1:\
    \ Line, l2: Line) -> bool:\n    return (\n        ccw(l1[0], l1[1], l2[0]) * ccw(l1[0],\
    \ l1[1], l2[1]) <= 0\n        and ccw(l2[0], l2[1], l1[0]) * ccw(l2[0], l2[1],\
    \ l1[1]) <= 0\n    )\n\n\n# 2\u7DDA\u5206\u9593\u306E\u8DDD\u96E2\u3002\u4EA4\u5DEE\
    \u3059\u308B\u5834\u5408\u306F 0\ndef segment_distance(l1: Line, l2: Line) ->\
    \ float:\n    if segment_intersect(l1, l2):\n        return 0\n    return min(\n\
    \        point_segment_distance(l1[0], l2),\n        point_segment_distance(l1[1],\
    \ l2),\n        point_segment_distance(l2[0], l1),\n        point_segment_distance(l2[1],\
    \ l1),\n    )\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/math/line.py
  requiredBy:
  - algorithm_library/python/math/Polygon.py
  - algorithm_library/python/math/circle.py
  timestamp: '2026-12-19 00:30:08+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/math/line.py
layout: document
redirect_from:
- /library/algorithm_library/python/math/line.py
- /library/algorithm_library/python/math/line.py.html
title: algorithm_library/python/math/line.py
---
