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
  code: "import internal.static as _mda_static\n\n\ndef _mda_infer_shape(grid, shape:\
    \ list[int]):\n    if isinstance(grid, list) or isinstance(grid, tuple):\n   \
    \     shape.append(len(grid))\n        if len(grid) > 0:\n            _mda_infer_shape(grid[0],\
    \ shape)\n\n\ndef _mda_check_shape(node, shape: list[int], depth: int):\n    if\
    \ isinstance(node, list[int]):\n        assert len(node) == shape[depth]\n   \
    \ elif isinstance(node, list):\n        assert len(node) == shape[depth]\n   \
    \     for sub in node:\n            _mda_check_shape(sub, shape, depth + 1)\n\
    \    elif isinstance(node, tuple):\n        assert len(node) == shape[depth]\n\
    \        if depth + 1 < len(shape):\n            for sub in node:\n          \
    \      _mda_check_shape(sub, shape, depth + 1)\n\n\ndef _mda_fill_nomod(node,\
    \ shape: list[int], depth: int, p: Ptr[int], pos: int) -> int:\n    if isinstance(node,\
    \ list[int]):\n        n = len(node)\n        assert n == shape[depth]\n     \
    \   row_p = node.arr.ptr\n        acc = 0\n        i = 0\n        while i < n:\n\
    \            acc += row_p[i]\n            p[pos] = acc\n            pos += 1\n\
    \            i += 1\n        return pos\n    elif isinstance(node, list):\n  \
    \      assert len(node) == shape[depth]\n        for sub in node:\n          \
    \  pos = _mda_fill_nomod(sub, shape, depth + 1, p, pos)\n        return pos\n\
    \    elif isinstance(node, tuple):\n        assert len(node) == shape[depth]\n\
    \        if depth + 1 == len(shape):\n            acc = 0\n            for x in\
    \ node:\n                acc += int(x)\n                p[pos] = acc\n       \
    \         pos += 1\n            return pos\n        for sub in node:\n       \
    \     pos = _mda_fill_nomod(sub, shape, depth + 1, p, pos)\n        return pos\n\
    \    else:\n        assert False\n        return pos\n\n\ndef _mda_fill_mod(\n\
    \    node, shape: list[int], depth: int, p: Ptr[int], pos: int, mod: int\n) ->\
    \ int:\n    if isinstance(node, list[int]):\n        n = len(node)\n        assert\
    \ n == shape[depth]\n        row_p = node.arr.ptr\n        acc = 0\n        i\
    \ = 0\n        while i < n:\n            acc = (acc + row_p[i]) % mod\n      \
    \      p[pos] = acc\n            pos += 1\n            i += 1\n        return\
    \ pos\n    elif isinstance(node, list):\n        assert len(node) == shape[depth]\n\
    \        for sub in node:\n            pos = _mda_fill_mod(sub, shape, depth +\
    \ 1, p, pos, mod)\n        return pos\n    elif isinstance(node, tuple):\n   \
    \     assert len(node) == shape[depth]\n        if depth + 1 == len(shape):\n\
    \            acc = 0\n            for x in node:\n                acc = (acc +\
    \ int(x)) % mod\n                p[pos] = acc\n                pos += 1\n    \
    \        return pos\n        for sub in node:\n            pos = _mda_fill_mod(sub,\
    \ shape, depth + 1, p, pos, mod)\n        return pos\n    else:\n        assert\
    \ False\n        return pos\n\n\nclass MultiDimAccumulate:\n    \"\"\"\u591A\u6B21\
    \u5143\u7D2F\u7A4D\u548C\u30022 \u6B21\u5143\u4EE5\u4E0A\u306E\u914D\u5217\u306B\
    \u5BFE\u3057\u3066\u77E9\u5F62\u9818\u57DF\u306E\u7DCF\u548C\u3092\u6C42\u3081\
    \u308B\u3002\n\n    \u5EA7\u6A19 (coord, l, r) \u306F\u5404\u8EF8\u306E 0-index\
    \ \u3092\u4E26\u3079\u305F\u9577\u3055 D \u306E tuple / list (\u4F8B: (i, j),\
    \ (x, y, z))\u3002\n    query / prefix \u306E\u533A\u9593\u306F\u534A\u958B\u533A\
    \u9593 [l[k], r[k])\u3002\n    \u7DCF\u8981\u7D20\u6570\u3092 N = prod(shape)\
    \ \u3068\u3059\u308B\u3068\u3001\n    - \u69CB\u7BC9: O(D * N)\n    - \u30D7\u30EC\
    \u30D5\u30A3\u30C3\u30AF\u30B9\u548C (prefix): O(D)\n    - \u77E9\u5F62\u9818\u57DF\
    \u548C (query): O(D + 2^m) (m \u306F l[k] > 0 \u3068\u306A\u308B\u8EF8\u306E\u672C\
    \u6570, m <= D)\n    - \u7A7A\u9593: O(N) (\u30D1\u30C7\u30A3\u30F3\u30B0\u306A\
    \u3057)\n    \"\"\"\n\n    d: int\n    total: int\n    mod: int\n    shape: list[int]\n\
    \    strides: list[int]\n    s: list[int]\n    _steps: list[int]\n\n    def __init__(self,\
    \ grid, mod: Optional[int] = None):\n        \"\"\"2 \u6B21\u5143\u4EE5\u4E0A\u306E\
    \u591A\u6B21\u5143\u30EA\u30B9\u30C8 / \u30BF\u30D7\u30EB\u304B\u3089\u7D2F\u7A4D\
    \u548C\u3092\u69CB\u7BC9\u3059\u308B\u3002\"\"\"\n        shape: list[int] = []\n\
    \        _mda_infer_shape(grid, shape)\n        d = len(shape)\n        assert\
    \ d >= 2, \"grid must be at least 2-dimensional\"\n        m = 0\n        if mod\
    \ is not None:\n            assert mod > 0\n            m = mod\n        self.d\
    \ = d\n        self.mod = m\n        self.shape = shape\n\n        strides = [0]\
    \ * d\n        stride = 1\n        for k in range(d - 1, -1, -1):\n          \
    \  strides[k] = stride\n            stride *= shape[k]\n        self.strides =\
    \ strides\n        self.total = stride\n        self._steps = [0] * d\n\n    \
    \    s = List[int](stride)\n        s.len = stride\n        self.s = s\n     \
    \   if stride == 0:\n            _mda_check_shape(grid, shape, 0)\n          \
    \  return\n\n        p = s.arr.ptr\n        if m == 0:\n            _mda_fill_nomod(grid,\
    \ shape, 0, p, 0)\n            for k in range(d - 2, -1, -1):\n              \
    \  nk = shape[k]\n                if nk <= 1:\n                    continue\n\
    \                step = strides[k]\n                block = step * nk\n      \
    \          if block == stride:\n                    i = step\n               \
    \     while i < stride:\n                        p[i] += p[i - step]\n       \
    \                 i += 1\n                else:\n                    base = 0\n\
    \                    while base < stride:\n                        end = base\
    \ + block\n                        i = base + step\n                        while\
    \ i < end:\n                            p[i] += p[i - step]\n                \
    \            i += 1\n                        base = end\n        else:\n     \
    \       _mda_fill_mod(grid, shape, 0, p, 0, m)\n            for k in range(d -\
    \ 2, -1, -1):\n                nk = shape[k]\n                if nk <= 1:\n  \
    \                  continue\n                step = strides[k]\n             \
    \   block = step * nk\n                if block == stride:\n                 \
    \   i = step\n                    while i < stride:\n                        v\
    \ = p[i] + p[i - step]\n                        if v >= m:\n                 \
    \           v -= m\n                        p[i] = v\n                       \
    \ i += 1\n                else:\n                    base = 0\n              \
    \      while base < stride:\n                        end = base + block\n    \
    \                    i = base + step\n                        while i < end:\n\
    \                            v = p[i] + p[i - step]\n                        \
    \    if v >= m:\n                                v -= m\n                    \
    \        p[i] = v\n                            i += 1\n                      \
    \  base = end\n\n    def index(self, coord) -> int:\n        \"\"\"0-index \u306E\
    \u5EA7\u6A19 coord \u3092\u5185\u90E8\u306E 1 \u6B21\u5143\u30A4\u30F3\u30C7\u30C3\
    \u30AF\u30B9\u306B\u5909\u63DB\u3059\u308B\u3002\"\"\"\n        d = self.d\n \
    \       assert len(coord) == d\n        sh = self.shape.arr.ptr\n        st =\
    \ self.strides.arr.ptr\n        idx = 0\n        for k in range(d):\n        \
    \    c = coord[k]\n            assert 0 <= c < sh[k]\n            idx += c * st[k]\n\
    \        return idx\n\n    def prefix(self, r) -> int:\n        \"\"\"\u534A\u958B\
    \u9818\u57DF [0, r[0]) x ... x [0, r[D-1]) \u306E\u7DCF\u548C\u3092 O(D) \u3067\
    \u8FD4\u3059\u3002\"\"\"\n        d = self.d\n        assert len(r) == d\n   \
    \     sh = self.shape.arr.ptr\n        st = self.strides.arr.ptr\n        idx\
    \ = 0\n        for k in range(d):\n            rk = r[k]\n            assert 0\
    \ <= rk <= sh[k]\n            if rk == 0:\n                return 0\n        \
    \    idx += (rk - 1) * st[k]\n        return self.s.arr.ptr[idx]\n\n    def _eval(self,\
    \ idx: int, m: int) -> int:\n        p = self.s.arr.ptr\n        steps = self._steps.arr.ptr\n\
    \        ans = 0\n        if m == 0:\n            ans = p[idx]\n        elif m\
    \ == 1:\n            ans = p[idx] - p[idx + steps[0]]\n        elif m == 2:\n\
    \            s0 = steps[0]\n            s1 = steps[1]\n            ans = p[idx]\
    \ - p[idx + s0] - p[idx + s1] + p[idx + s0 + s1]\n        elif m == 3:\n     \
    \       s0 = steps[0]\n            s1 = steps[1]\n            s2 = steps[2]\n\
    \            i0 = idx + s0\n            i1 = idx + s1\n            ans = (\n \
    \               p[idx]\n                - p[i0]\n                - p[i1]\n   \
    \             - p[idx + s2]\n                + p[i0 + s1]\n                + p[i0\
    \ + s2]\n                + p[i1 + s2]\n                - p[i0 + s1 + s2]\n   \
    \         )\n        else:\n            # Gray code \u9806\u306B 2^m \u500B\u306E\
    \u9802\u70B9\u3092 4 \u624B\u305A\u3064\u5C55\u958B\u3057\u3066\u5DE1\u56DE\u3059\
    \u308B\u3002\n            ans = p[idx]\n            s0 = steps[0]\n          \
    \  s1 = steps[1]\n            limit = 1 << m\n            t = 4\n            while\
    \ t < limit:\n                idx += s0\n                s0 = -s0\n          \
    \      ans -= p[idx]\n                idx += s1\n                s1 = -s1\n  \
    \              ans += p[idx]\n                idx += s0\n                s0 =\
    \ -s0\n                ans -= p[idx]\n                b = t.__cttz__()\n     \
    \           step = steps[b]\n                idx += step\n                steps[b]\
    \ = -step\n                ans += p[idx]\n                t += 4\n           \
    \ idx += s0\n            ans -= p[idx]\n            idx += s1\n            ans\
    \ += p[idx]\n            ans -= p[idx - s0]\n\n        mod = self.mod\n      \
    \  if mod != 0:\n            ans %= mod\n        return ans\n\n    def query(self,\
    \ l, r) -> int:\n        \"\"\"\u534A\u958B\u9818\u57DF [l[0], r[0]) x ... x [l[D-1],\
    \ r[D-1]) \u306E\u7DCF\u548C\u3092\u8FD4\u3059\u3002\"\"\"\n        if isinstance(l,\
    \ tuple) and isinstance(r, tuple):\n            if _mda_static.len(l) == 2 and\
    \ _mda_static.len(r) == 2:\n                assert self.d == 2\n             \
    \   r1, c1 = l[0], l[1]\n                r2, c2 = r[0], r[1]\n               \
    \ sh = self.shape.arr.ptr\n                assert 0 <= r1 <= r2 <= sh[0] and 0\
    \ <= c1 <= c2 <= sh[1]\n                if r1 == r2 or c1 == c2:\n           \
    \         return 0\n                st0 = self.strides.arr.ptr[0]\n          \
    \      idx = (r2 - 1) * st0 + (c2 - 1)\n                p = self.s.arr.ptr\n \
    \               ans = p[idx]\n                if r1 != 0:\n                  \
    \  dr = (r2 - r1) * st0\n                    ans -= p[idx - dr]\n            \
    \        if c1 != 0:\n                        dc = c2 - c1\n                 \
    \       ans += p[idx - dr - dc] - p[idx - dc]\n                elif c1 != 0:\n\
    \                    ans -= p[idx - (c2 - c1)]\n                mod = self.mod\n\
    \                if mod != 0:\n                    ans %= mod\n              \
    \  return ans\n            elif _mda_static.len(l) == 3 and _mda_static.len(r)\
    \ == 3:\n                assert self.d == 3\n                x1, y1, z1 = l[0],\
    \ l[1], l[2]\n                x2, y2, z2 = r[0], r[1], r[2]\n                sh\
    \ = self.shape.arr.ptr\n                assert (\n                    0 <= x1\
    \ <= x2 <= sh[0]\n                    and 0 <= y1 <= y2 <= sh[1]\n           \
    \         and 0 <= z1 <= z2 <= sh[2]\n                )\n                if x1\
    \ == x2 or y1 == y2 or z1 == z2:\n                    return 0\n             \
    \   st = self.strides.arr.ptr\n                st0, st1 = st[0], st[1]\n     \
    \           idx = (x2 - 1) * st0 + (y2 - 1) * st1 + (z2 - 1)\n               \
    \ steps = self._steps.arr.ptr\n                m = 0\n                if x1 !=\
    \ 0:\n                    steps[m] = (x1 - x2) * st0\n                    m +=\
    \ 1\n                if y1 != 0:\n                    steps[m] = (y1 - y2) * st1\n\
    \                    m += 1\n                if z1 != 0:\n                   \
    \ steps[m] = z1 - z2\n                    m += 1\n                return self._eval(idx,\
    \ m)\n\n        d = self.d\n        assert len(l) == d and len(r) == d\n     \
    \   sh = self.shape.arr.ptr\n        st_p = self.strides.arr.ptr\n        steps\
    \ = self._steps.arr.ptr\n\n        idx = 0\n        m = 0\n        for k in range(d):\n\
    \            lk = l[k]\n            rk = r[k]\n            assert 0 <= lk <= rk\
    \ <= sh[k]\n            if lk == rk:\n                return 0\n            st\
    \ = st_p[k]\n            idx += (rk - 1) * st\n            if lk != 0:\n     \
    \           steps[m] = (lk - rk) * st\n                m += 1\n        return\
    \ self._eval(idx, m)\n\n    def query_closed(self, l, r) -> int:\n        \"\"\
    \"\u9589\u9818\u57DF [l[0], r[0]] x ... x [l[D-1], r[D-1]] \u306E\u7DCF\u548C\u3092\
    \u8FD4\u3059\u3002\"\"\"\n        if isinstance(l, tuple) and isinstance(r, tuple):\n\
    \            if _mda_static.len(l) == 2 and _mda_static.len(r) == 2:\n       \
    \         assert self.d == 2\n                r1, c1 = l[0], l[1]\n          \
    \      r2, c2 = r[0], r[1]\n                sh = self.shape.arr.ptr\n        \
    \        assert 0 <= r1 <= r2 < sh[0] and 0 <= c1 <= c2 < sh[1]\n            \
    \    st0 = self.strides.arr.ptr[0]\n                idx = r2 * st0 + c2\n    \
    \            p = self.s.arr.ptr\n                ans = p[idx]\n              \
    \  if r1 != 0:\n                    dr = (r2 - r1 + 1) * st0\n               \
    \     ans -= p[idx - dr]\n                    if c1 != 0:\n                  \
    \      dc = c2 - c1 + 1\n                        ans += p[idx - dr - dc] - p[idx\
    \ - dc]\n                elif c1 != 0:\n                    ans -= p[idx - (c2\
    \ - c1 + 1)]\n                mod = self.mod\n                if mod != 0:\n \
    \                   ans %= mod\n                return ans\n            elif _mda_static.len(l)\
    \ == 3 and _mda_static.len(r) == 3:\n                assert self.d == 3\n    \
    \            x1, y1, z1 = l[0], l[1], l[2]\n                x2, y2, z2 = r[0],\
    \ r[1], r[2]\n                sh = self.shape.arr.ptr\n                assert\
    \ (\n                    0 <= x1 <= x2 < sh[0]\n                    and 0 <= y1\
    \ <= y2 < sh[1]\n                    and 0 <= z1 <= z2 < sh[2]\n             \
    \   )\n                st = self.strides.arr.ptr\n                st0, st1 = st[0],\
    \ st[1]\n                idx = x2 * st0 + y2 * st1 + z2\n                steps\
    \ = self._steps.arr.ptr\n                m = 0\n                if x1 != 0:\n\
    \                    steps[m] = (x1 - x2 - 1) * st0\n                    m +=\
    \ 1\n                if y1 != 0:\n                    steps[m] = (y1 - y2 - 1)\
    \ * st1\n                    m += 1\n                if z1 != 0:\n           \
    \         steps[m] = z1 - z2 - 1\n                    m += 1\n               \
    \ return self._eval(idx, m)\n\n        d = self.d\n        assert len(l) == d\
    \ and len(r) == d\n        sh = self.shape.arr.ptr\n        st_p = self.strides.arr.ptr\n\
    \        steps = self._steps.arr.ptr\n\n        idx = 0\n        m = 0\n     \
    \   for k in range(d):\n            lk = l[k]\n            rk = r[k]\n       \
    \     assert 0 <= lk <= rk < sh[k]\n            st = st_p[k]\n            idx\
    \ += rk * st\n            if lk != 0:\n                steps[m] = (lk - rk - 1)\
    \ * st\n                m += 1\n        return self._eval(idx, m)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/techniques/MultiDimAccumulate.py
  requiredBy: []
  timestamp: '2026-12-31 12:37:52+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/techniques/MultiDimAccumulate.py
layout: document
redirect_from:
- /library/algorithm_library/codon/techniques/MultiDimAccumulate.py
- /library/algorithm_library/codon/techniques/MultiDimAccumulate.py.html
title: algorithm_library/codon/techniques/MultiDimAccumulate.py
---
