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
  code: "class MultiDimAccumulate:\n    \"\"\"\u591A\u6B21\u5143\u7D2F\u7A4D\u548C\
    \u30022 \u6B21\u5143\u4EE5\u4E0A\u306E\u914D\u5217\u306B\u5BFE\u3057\u3066\u77E9\
    \u5F62\u9818\u57DF\u306E\u7DCF\u548C\u3092\u6C42\u3081\u308B\u3002\n\n    \u5EA7\
    \u6A19 (coord, l, r) \u306F\u5404\u8EF8\u306E 0-index \u3092\u4E26\u3079\u305F\
    \u9577\u3055 D \u306E tuple / list (\u4F8B: (i, j), (x, y, z))\u3002\n    query\
    \ / prefix \u306E\u533A\u9593\u306F\u534A\u958B\u533A\u9593 [l[k], r[k])\u3002\
    \n    \u7DCF\u8981\u7D20\u6570\u3092 N = prod(shape) \u3068\u3059\u308B\u3068\u3001\
    \n    - \u69CB\u7BC9: O(D * N)\n    - \u30D7\u30EC\u30D5\u30A3\u30C3\u30AF\u30B9\
    \u548C (prefix): O(D)\n    - \u77E9\u5F62\u9818\u57DF\u548C (query): O(D + 2^m)\
    \ (m \u306F l[k] > 0 \u3068\u306A\u308B\u8EF8\u306E\u672C\u6570, m <= D)\n   \
    \ - \u7A7A\u9593: O(N) (\u30D1\u30C7\u30A3\u30F3\u30B0\u306A\u3057)\n    \"\"\"\
    \n\n    def __init__(self, grid, mod=None):\n        \"\"\"2 \u6B21\u5143\u4EE5\
    \u4E0A\u306E\u591A\u6B21\u5143\u30EA\u30B9\u30C8 / \u30BF\u30D7\u30EB\u304B\u3089\
    \u7D2F\u7A4D\u548C\u3092\u69CB\u7BC9\u3059\u308B\u3002\"\"\"\n        shape =\
    \ []\n        cur = grid\n        while isinstance(cur, (list, tuple)):\n    \
    \        shape.append(len(cur))\n            if not cur:\n                break\n\
    \            cur = cur[0]\n        d = self.d = len(shape)\n        assert d >=\
    \ 2, \"grid must be at least 2-dimensional\"\n        if mod is not None:\n  \
    \          assert mod > 0\n        self.mod = mod\n        self.shape = shape\n\
    \n        strides = [0] * d\n        stride = 1\n        for k in range(d - 1,\
    \ -1, -1):\n            strides[k] = stride\n            stride *= shape[k]\n\
    \        self.strides = strides\n        self.total = stride\n        self._steps\
    \ = [0] * d\n\n        level = grid\n        for k in range(d - 2):\n        \
    \    nk1 = shape[k + 1]\n            nxt = []\n            extend = nxt.extend\n\
    \            for row in level:\n                assert isinstance(row, (list,\
    \ tuple)) and len(row) == nk1\n                extend(row)\n            level\
    \ = nxt\n\n        s = self.s = [0] * stride\n        nk_last = shape[-1]\n  \
    \      if stride == 0:\n            for row in level:\n                assert\
    \ isinstance(row, (list, tuple)) and len(row) == nk_last\n            return\n\
    \n        # \u6700\u7D42\u8EF8\u306E\u7D2F\u7A4D\u548C\u3092\u5E73\u5766\u5316\
    \u3068\u540C\u6642\u306B\u8A08\u7B97\u3059\u308B\u3002\n        pos = 0\n    \
    \    if mod is None:\n            for row in level:\n                assert isinstance(row,\
    \ (list, tuple)) and len(row) == nk_last\n                acc = 0\n          \
    \      for x in row:\n                    acc += x\n                    s[pos]\
    \ = acc\n                    pos += 1\n            for k in range(d - 2, -1, -1):\n\
    \                nk = shape[k]\n                if nk <= 1:\n                \
    \    continue\n                step = strides[k]\n                block = step\
    \ * nk\n                if block == stride:\n                    for i in range(step,\
    \ stride):\n                        s[i] += s[i - step]\n                else:\n\
    \                    for base in range(0, stride, block):\n                  \
    \      end = base + block\n                        for i in range(base + step,\
    \ end):\n                            s[i] += s[i - step]\n        else:\n    \
    \        for row in level:\n                assert isinstance(row, (list, tuple))\
    \ and len(row) == nk_last\n                acc = 0\n                for x in row:\n\
    \                    acc = (acc + x) % mod\n                    s[pos] = acc\n\
    \                    pos += 1\n            for k in range(d - 2, -1, -1):\n  \
    \              nk = shape[k]\n                if nk <= 1:\n                  \
    \  continue\n                step = strides[k]\n                block = step *\
    \ nk\n                if block == stride:\n                    for i in range(step,\
    \ stride):\n                        v = s[i] + s[i - step]\n                 \
    \       if v >= mod:\n                            v -= mod\n                 \
    \       s[i] = v\n                else:\n                    for base in range(0,\
    \ stride, block):\n                        end = base + block\n              \
    \          for i in range(base + step, end):\n                            v =\
    \ s[i] + s[i - step]\n                            if v >= mod:\n             \
    \                   v -= mod\n                            s[i] = v\n\n    def\
    \ index(self, coord) -> int:\n        \"\"\"0-index \u306E\u5EA7\u6A19 coord \u3092\
    \u5185\u90E8\u306E 1 \u6B21\u5143\u30A4\u30F3\u30C7\u30C3\u30AF\u30B9\u306B\u5909\
    \u63DB\u3059\u308B\u3002\"\"\"\n        d = self.d\n        assert len(coord)\
    \ == d\n        shape = self.shape\n        strides = self.strides\n        idx\
    \ = 0\n        for k in range(d):\n            c = coord[k]\n            assert\
    \ 0 <= c < shape[k]\n            idx += c * strides[k]\n        return idx\n\n\
    \    def prefix(self, r):\n        \"\"\"\u534A\u958B\u9818\u57DF [0, r[0]) x\
    \ ... x [0, r[D-1]) \u306E\u7DCF\u548C\u3092 O(D) \u3067\u8FD4\u3059\u3002\"\"\
    \"\n        d = self.d\n        assert len(r) == d\n        shape = self.shape\n\
    \        strides = self.strides\n        idx = 0\n        for k in range(d):\n\
    \            rk = r[k]\n            assert 0 <= rk <= shape[k]\n            if\
    \ rk == 0:\n                return 0\n            idx += (rk - 1) * strides[k]\n\
    \        return self.s[idx]\n\n    def _eval(self, idx, m):\n        s = self.s\n\
    \        steps = self._steps\n        if m == 0:\n            ans = s[idx]\n \
    \       elif m == 1:\n            ans = s[idx] - s[idx + steps[0]]\n        elif\
    \ m == 2:\n            s0 = steps[0]\n            s1 = steps[1]\n            ans\
    \ = s[idx] - s[idx + s0] - s[idx + s1] + s[idx + s0 + s1]\n        elif m == 3:\n\
    \            s0 = steps[0]\n            s1 = steps[1]\n            s2 = steps[2]\n\
    \            i0 = idx + s0\n            i1 = idx + s1\n            ans = (\n \
    \               s[idx]\n                - s[i0]\n                - s[i1]\n   \
    \             - s[idx + s2]\n                + s[i0 + s1]\n                + s[i0\
    \ + s2]\n                + s[i1 + s2]\n                - s[i0 + s1 + s2]\n   \
    \         )\n        else:\n            # Gray code \u9806\u306B 2^m \u500B\u306E\
    \u9802\u70B9\u3092 4 \u624B\u305A\u3064\u5C55\u958B\u3057\u3066\u5DE1\u56DE\u3059\
    \u308B\u3002\n            ans = s[idx]\n            s0 = steps[0]\n          \
    \  s1 = steps[1]\n            for t in range(4, 1 << m, 4):\n                idx\
    \ += s0\n                s0 = -s0\n                ans -= s[idx]\n           \
    \     idx += s1\n                s1 = -s1\n                ans += s[idx]\n   \
    \             idx += s0\n                s0 = -s0\n                ans -= s[idx]\n\
    \                b = (t & -t).bit_length() - 1\n                step = steps[b]\n\
    \                idx += step\n                steps[b] = -step\n             \
    \   ans += s[idx]\n            idx += s0\n            ans -= s[idx]\n        \
    \    idx += s1\n            ans += s[idx]\n            ans -= s[idx - s0]\n\n\
    \        mod = self.mod\n        return ans % mod if mod is not None else ans\n\
    \n    def query(self, l, r):\n        \"\"\"\u534A\u958B\u9818\u57DF [l[0], r[0])\
    \ x ... x [l[D-1], r[D-1]) \u306E\u7DCF\u548C\u3092\u8FD4\u3059\u3002\"\"\"\n\
    \        d = self.d\n        assert len(l) == d and len(r) == d\n        shape\
    \ = self.shape\n        strides = self.strides\n        steps = self._steps\n\n\
    \        idx = 0\n        m = 0\n        for k in range(d):\n            lk =\
    \ l[k]\n            rk = r[k]\n            assert 0 <= lk <= rk <= shape[k]\n\
    \            if lk == rk:\n                return 0\n            st = strides[k]\n\
    \            idx += (rk - 1) * st\n            if lk:\n                steps[m]\
    \ = (lk - rk) * st\n                m += 1\n        return self._eval(idx, m)\n\
    \n    def query_closed(self, l, r):\n        \"\"\"\u9589\u9818\u57DF [l[0], r[0]]\
    \ x ... x [l[D-1], r[D-1]] \u306E\u7DCF\u548C\u3092\u8FD4\u3059\u3002\"\"\"\n\
    \        d = self.d\n        assert len(l) == d and len(r) == d\n        shape\
    \ = self.shape\n        strides = self.strides\n        steps = self._steps\n\n\
    \        idx = 0\n        m = 0\n        for k in range(d):\n            lk =\
    \ l[k]\n            rk = r[k]\n            assert 0 <= lk <= rk < shape[k]\n \
    \           st = strides[k]\n            idx += rk * st\n            if lk:\n\
    \                steps[m] = (lk - rk - 1) * st\n                m += 1\n     \
    \   return self._eval(idx, m)\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/techniques/MultiDimAccumulate.py
  requiredBy: []
  timestamp: '2026-12-31 12:37:52+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/techniques/MultiDimAccumulate.py
layout: document
redirect_from:
- /library/algorithm_library/python/techniques/MultiDimAccumulate.py
- /library/algorithm_library/python/techniques/MultiDimAccumulate.py.html
title: algorithm_library/python/techniques/MultiDimAccumulate.py
---
