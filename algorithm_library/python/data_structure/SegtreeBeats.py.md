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
  code: "# \u533A\u9593 chmin / chmax / \u52A0\u7B97 / \u66F4\u65B0\u3068\u533A\u9593\
    \ sum / min / max\uFF08\u3059\u3079\u3066 0-index\u3001\u534A\u958B\u533A\u9593\
    \ [l, r)\uFF09\u3002\n# \u8A08\u7B97\u91CF: \u69CB\u7BC9 O(N)\u3001\u7A7A\u9593\
    \ O(N)\u3002\n#   chmin / chmax: \u511F\u5374 O(log N)\uFF08\u52A0\u7B97\u4F75\
    \u7528\u6642\u306F\u511F\u5374 O(log^2 N)\uFF09\u3002\n#   \u52A0\u7B97 / \u66F4\
    \u65B0 / sum / min / max / set / get: O(log N)\u3001all_sum: O(1)\u3002\n# \u6271\
    \u3046\u8981\u7D20\u3068\u66F4\u65B0\u5024\u306F (-inf, inf) \u306E\u7BC4\u56F2\
    \u306B\u3042\u308B\u3053\u3068\uFF08\u65E2\u5B9A inf = 1 << 62\uFF09\u3002\n#\
    \ seg = SegtreeBeats(a)\n# seg.range_chmin(l, r, x); seg.range_chmax(l, r, x);\
    \ seg.range_add(l, r, x)\n# seg.range_update(l, r, x); seg.range_sum(l, r); seg.range_min(l,\
    \ r); seg.range_max(l, r)\n\n\nclass SegtreeBeats:  # \u3059\u3079\u3066 0-index\n\
    \    def __init__(s, v, inf=1 << 62):\n        n = s.n = len(v)\n        s.inf\
    \ = inf\n        s.log = (max(1, n) - 1).bit_length()\n        z = s.z = 1 <<\
    \ s.log\n        n2 = 2 * z\n        # \u5404\u30CE\u30FC\u30C9 8 \u8981\u7D20\
    \u3092 1 \u672C\u306E int \u914D\u5217\u306B\u8A70\u3081\u308B\uFF081 \u30AD\u30E3\
    \u30C3\u30B7\u30E5\u30E9\u30A4\u30F3 = 64B\uFF09:\n        # 0:max1, 1:max2, 2:maxc,\
    \ 3:min1, 4:min2, 5:minc, 6:(ln<<1)|pend, 7:add\n        # \u533A\u9593\u548C\
    \ sm \u306F 64-bit \u3092\u8D85\u3048\u3066\u3082 d \u304C int \u914D\u5217\u306E\
    \u307E\u307E\u4FDD\u305F\u308C\u308B\u3088\u3046\u5206\u96E2\u3059\u308B\u3002\
    \n        d = s.d = [0, -inf, 1, 0, inf, 1, 2, 0] * n2\n        sm = s.sm = [0]\
    \ * n2\n        s._st = []\n        s._up = []\n        for i, val in enumerate(v,\
    \ z):\n            j = i << 3\n            d[j] = d[j + 3] = sm[i] = val\n   \
    \     for i in range(z - 1, 0, -1):\n            d[(i << 3) + 6] = d[(i << 4)\
    \ + 6] << 1\n        s._update_nodes(list(range(1, z)))\n\n    def _update_nodes(s,\
    \ nodes):\n        d = s.d\n        sm = s.sm\n        while nodes:\n        \
    \    k = nodes.pop()\n            c0 = k << 1\n            p = k << 3\n      \
    \      l = p << 1\n            r = l + 8\n            sm[k] = sm[c0] + sm[c0 +\
    \ 1]\n            a1, b1 = d[l], d[r]\n            if a1 > b1:\n             \
    \   d[p] = a1\n                d[p + 2] = d[l + 2]\n                a2 = d[l +\
    \ 1]\n                d[p + 1] = a2 if a2 > b1 else b1\n            elif a1 <\
    \ b1:\n                d[p] = b1\n                d[p + 2] = d[r + 2]\n      \
    \          b2 = d[r + 1]\n                d[p + 1] = a1 if a1 > b2 else b2\n \
    \           else:\n                d[p] = a1\n                d[p + 2] = d[l +\
    \ 2] + d[r + 2]\n                a2, b2 = d[l + 1], d[r + 1]\n               \
    \ d[p + 1] = a2 if a2 > b2 else b2\n            a1, b1 = d[l + 3], d[r + 3]\n\
    \            if a1 < b1:\n                d[p + 3] = a1\n                d[p +\
    \ 5] = d[l + 5]\n                a2 = d[l + 4]\n                d[p + 4] = a2\
    \ if a2 < b1 else b1\n            elif a1 > b1:\n                d[p + 3] = b1\n\
    \                d[p + 5] = d[r + 5]\n                b2 = d[r + 4]\n        \
    \        d[p + 4] = a1 if a1 < b2 else b2\n            else:\n               \
    \ d[p + 3] = a1\n                d[p + 5] = d[l + 5] + d[r + 5]\n            \
    \    a2, b2 = d[l + 4], d[r + 4]\n                d[p + 4] = a2 if a2 < b2 else\
    \ b2\n\n    def _apply_add(s, k, x):\n        d = s.d\n        p = k << 3\n  \
    \      s.sm[k] += x * (d[p + 6] >> 1)\n        d[p] += x\n        if d[p + 1]\
    \ != -s.inf:\n            d[p + 1] += x\n        d[p + 3] += x\n        if d[p\
    \ + 4] != s.inf:\n            d[p + 4] += x\n        if k < s.z:\n           \
    \ d[p + 7] += x\n            d[p + 6] |= 1\n\n    def _apply_update(s, k, x):\n\
    \        d = s.d\n        p = k << 3\n        ln = d[p + 6] >> 1\n        s.sm[k]\
    \ = x * ln\n        d[p] = d[p + 3] = x\n        d[p + 1] = -s.inf\n        d[p\
    \ + 4] = s.inf\n        d[p + 2] = d[p + 5] = ln\n        if k < s.z:\n      \
    \      d[p + 7] = 0\n            d[p + 6] |= 1\n\n    def _push(s, k):\n     \
    \   d = s.d\n        p = k << 3\n        lp = d[p + 6]\n        if not (lp & 1):\n\
    \            return\n        d[p + 6] = lp ^ 1\n        mx = d[p]\n        mn\
    \ = d[p + 3]\n        c0 = k << 1\n        inner = c0 < s.z\n        sm = s.sm\n\
    \        inf = s.inf\n        ln = lp >> 2\n        # \u533A\u9593\u304C\u4E00\
    \u69D8\u306A\u3089\u5B50\u3082\u540C\u3058\u5024\u306B\u63C3\u3048\u308B\uFF08\
    range_update \u5F8C\u306E\u4F1D\u64AD\u3082\u517C\u306D\u308B\uFF09\n        if\
    \ mx == mn:\n            d[p + 7] = 0\n            sm_v = mx * ln\n          \
    \  c = c0\n            q = p << 1\n            while True:\n                if\
    \ d[q] != mx or d[q + 3] != mx:\n                    sm[c] = sm_v\n          \
    \          d[q] = d[q + 3] = mx\n                    d[q + 1] = -inf\n       \
    \             d[q + 4] = inf\n                    d[q + 2] = d[q + 5] = ln\n \
    \                   if inner:\n                        d[q + 7] = 0\n        \
    \                d[q + 6] |= 1\n                if c != c0:\n                \
    \    return\n                c += 1\n                q += 8\n        a = d[p +\
    \ 7]\n        if a:\n            d[p + 7] = 0\n        c = c0\n        q = p <<\
    \ 1\n        while True:\n            ch = False\n            if a:\n        \
    \        sm[c] += a * ln\n                d[q] += a\n                if d[q +\
    \ 1] != -inf:\n                    d[q + 1] += a\n                d[q + 3] +=\
    \ a\n                if d[q + 4] != inf:\n                    d[q + 4] += a\n\
    \                if inner:\n                    d[q + 7] += a\n              \
    \      ch = True\n            cmx = d[q]\n            if mx < cmx:\n         \
    \       sm[c] += (mx - cmx) * d[q + 2]\n                if d[q + 3] == cmx:\n\
    \                    d[q + 3] = mx\n                elif d[q + 4] == cmx:\n  \
    \                  d[q + 4] = mx\n                d[q] = mx\n                ch\
    \ = True\n            cmn = d[q + 3]\n            if mn > cmn:\n             \
    \   sm[c] += (mn - cmn) * d[q + 5]\n                if d[q] == cmn:\n        \
    \            d[q] = mn\n                elif d[q + 1] == cmn:\n              \
    \      d[q + 1] = mn\n                d[q + 3] = mn\n                ch = True\n\
    \            if ch and inner:\n                d[q + 6] |= 1\n            if c\
    \ != c0:\n                return\n            c += 1\n            q += 8\n\n \
    \   def _push_path(s, p, start, stop):\n        push = s._push\n        for i\
    \ in range(stop, start - 1, -1):\n            push(p >> i)\n\n    def _push_ancestors(s,\
    \ l, r):\n        left = (l & -l).bit_length()\n        h = (l ^ (r - 1)).bit_length()\n\
    \        s._push_path(l, left, s.log)\n        s._push_path(r, (r & -r).bit_length(),\
    \ min(s.log, max(left, h) - 1))\n\n    def _collect_ancestors(s, l, r, up):\n\
    \        left = (l & -l).bit_length()\n        right = (r & -r).bit_length()\n\
    \        top = s.log + 1\n        stop = max((l ^ r).bit_length(), right)\n  \
    \      if stop > top:\n            stop = top\n        for i in range(top - 1,\
    \ right - 1, -1):\n            up.append(r >> i)\n        for i in range(stop\
    \ - 1, left - 1, -1):\n            up.append(l >> i)\n\n    # \u533A\u9593 [l,\
    \ r) \u306E\u5404\u8981\u7D20\u3092 min(a[i], x) \u306B\u66F4\u65B0\uFF08\u511F\
    \u5374 O(log N)\u3001\u52A0\u7B97\u4F75\u7528\u6642\u306F O(log^2 N)\uFF09\n \
    \   def range_chmin(s, l, r, x):\n        assert 0 <= l <= r <= s.n\n        d\
    \ = s.d\n        if l == r or x >= d[8]:\n            return\n        z = s.z\n\
    \        sm = s.sm\n        inf = s.inf\n        push = s._push\n        l +=\
    \ z\n        r += z\n        s._push_ancestors(l, r)\n        l2, r2 = l, r\n\
    \        st = s._st\n        while l < r:\n            if l & 1:\n           \
    \     if x < d[l << 3]:\n                    st.append(l)\n                l +=\
    \ 1\n            if r & 1:\n                r -= 1\n                if x < d[r\
    \ << 3]:\n                    st.append(r)\n            l >>= 1\n            r\
    \ >>= 1\n        if not st:\n            return\n        up = s._up\n        s._collect_ancestors(l2,\
    \ r2, up)\n        while st:\n            k = st.pop()\n            p = k << 3\n\
    \            if x <= d[p + 3]:\n                ln = d[p + 6] >> 1\n         \
    \       sm[k] = x * ln\n                d[p] = d[p + 3] = x\n                d[p\
    \ + 1] = -inf\n                d[p + 4] = inf\n                d[p + 2] = d[p\
    \ + 5] = ln\n                if k < z:\n                    d[p + 7] = 0\n   \
    \                 d[p + 6] |= 1\n            elif x > d[p + 1]:\n            \
    \    mx = d[p]\n                sm[k] += (x - mx) * d[p + 2]\n               \
    \ if d[p + 3] == mx:\n                    d[p + 3] = x\n                elif d[p\
    \ + 4] == mx:\n                    d[p + 4] = x\n                d[p] = x\n  \
    \              if k < z:\n                    d[p + 6] |= 1\n            else:\n\
    \                push(k)\n                up.append(k)\n                c = k\
    \ << 1\n                if x < d[c << 3]:\n                    st.append(c)\n\
    \                c += 1\n                if x < d[c << 3]:\n                 \
    \   st.append(c)\n        s._update_nodes(up)\n\n    # \u533A\u9593 [l, r) \u306E\
    \u5404\u8981\u7D20\u3092 max(a[i], x) \u306B\u66F4\u65B0\uFF08\u511F\u5374 O(log\
    \ N)\u3001\u52A0\u7B97\u4F75\u7528\u6642\u306F O(log^2 N)\uFF09\n    def range_chmax(s,\
    \ l, r, x):\n        assert 0 <= l <= r <= s.n\n        d = s.d\n        if l\
    \ == r or x <= d[11]:\n            return\n        z = s.z\n        sm = s.sm\n\
    \        inf = s.inf\n        push = s._push\n        l += z\n        r += z\n\
    \        s._push_ancestors(l, r)\n        l2, r2 = l, r\n        st = s._st\n\
    \        while l < r:\n            if l & 1:\n                if x > d[(l << 3)\
    \ + 3]:\n                    st.append(l)\n                l += 1\n          \
    \  if r & 1:\n                r -= 1\n                if x > d[(r << 3) + 3]:\n\
    \                    st.append(r)\n            l >>= 1\n            r >>= 1\n\
    \        if not st:\n            return\n        up = s._up\n        s._collect_ancestors(l2,\
    \ r2, up)\n        while st:\n            k = st.pop()\n            p = k << 3\n\
    \            if x >= d[p]:\n                ln = d[p + 6] >> 1\n             \
    \   sm[k] = x * ln\n                d[p] = d[p + 3] = x\n                d[p +\
    \ 1] = -inf\n                d[p + 4] = inf\n                d[p + 2] = d[p +\
    \ 5] = ln\n                if k < z:\n                    d[p + 7] = 0\n     \
    \               d[p + 6] |= 1\n            elif x < d[p + 4]:\n              \
    \  mn = d[p + 3]\n                sm[k] += (x - mn) * d[p + 5]\n             \
    \   if d[p] == mn:\n                    d[p] = x\n                elif d[p + 1]\
    \ == mn:\n                    d[p + 1] = x\n                d[p + 3] = x\n   \
    \             if k < z:\n                    d[p + 6] |= 1\n            else:\n\
    \                push(k)\n                up.append(k)\n                c = k\
    \ << 1\n                if x > d[(c << 3) + 3]:\n                    st.append(c)\n\
    \                c += 1\n                if x > d[(c << 3) + 3]:\n           \
    \         st.append(c)\n        s._update_nodes(up)\n\n    # \u533A\u9593 [l,\
    \ r) \u306E\u5404\u8981\u7D20\u306B x \u3092\u52A0\u7B97\uFF08O(log N)\uFF09\n\
    \    def range_add(s, l, r, x):\n        assert 0 <= l <= r <= s.n\n        if\
    \ l == r or x == 0:\n            return\n        apply_add = s._apply_add\n  \
    \      l += s.z\n        r += s.z\n        s._push_ancestors(l, r)\n        l2,\
    \ r2 = l, r\n        while l < r:\n            if l & 1:\n                apply_add(l,\
    \ x)\n                l += 1\n            if r & 1:\n                r -= 1\n\
    \                apply_add(r, x)\n            l >>= 1\n            r >>= 1\n \
    \       up = s._up\n        s._collect_ancestors(l2, r2, up)\n        s._update_nodes(up)\n\
    \n    # option: \u533A\u9593 [l, r) \u306E\u5404\u8981\u7D20\u3092 x \u306B\u66F4\
    \u65B0\uFF08O(log N)\uFF09\n    def range_update(s, l, r, x):\n        assert\
    \ 0 <= l <= r <= s.n\n        if l == r:\n            return\n        apply_update\
    \ = s._apply_update\n        l += s.z\n        r += s.z\n        s._push_ancestors(l,\
    \ r)\n        l2, r2 = l, r\n        while l < r:\n            if l & 1:\n   \
    \             apply_update(l, x)\n                l += 1\n            if r & 1:\n\
    \                r -= 1\n                apply_update(r, x)\n            l >>=\
    \ 1\n            r >>= 1\n        up = s._up\n        s._collect_ancestors(l2,\
    \ r2, up)\n        s._update_nodes(up)\n\n    # \u533A\u9593 [l, r) \u306E\u7DCF\
    \u548C\u3092\u8FD4\u3059\uFF08O(log N)\uFF09\n    def range_sum(s, l, r):\n  \
    \      assert 0 <= l <= r <= s.n\n        if l == r:\n            return 0\n \
    \       sm = s.sm\n        l += s.z\n        r += s.z\n        s._push_ancestors(l,\
    \ r)\n        res = 0\n        while l < r:\n            if l & 1:\n         \
    \       res += sm[l]\n                l += 1\n            if r & 1:\n        \
    \        res += sm[r - 1]\n            l >>= 1\n            r >>= 1\n        return\
    \ res\n\n    # option: \u533A\u9593 [l, r) \u306E\u6700\u5C0F\u5024\u3092\u8FD4\
    \u3059\uFF08O(log N)\uFF09\n    def range_min(s, l, r):\n        assert 0 <= l\
    \ <= r <= s.n\n        if l == r:\n            return s.inf\n        d = s.d\n\
    \        l += s.z\n        r += s.z\n        s._push_ancestors(l, r)\n       \
    \ res = s.inf\n        while l < r:\n            if l & 1:\n                v\
    \ = d[(l << 3) + 3]\n                if v < res:\n                    res = v\n\
    \                l += 1\n            if r & 1:\n                v = d[((r - 1)\
    \ << 3) + 3]\n                if v < res:\n                    res = v\n     \
    \       l >>= 1\n            r >>= 1\n        return res\n\n    # option: \u533A\
    \u9593 [l, r) \u306E\u6700\u5927\u5024\u3092\u8FD4\u3059\uFF08O(log N)\uFF09\n\
    \    def range_max(s, l, r):\n        assert 0 <= l <= r <= s.n\n        if l\
    \ == r:\n            return -s.inf\n        d = s.d\n        l += s.z\n      \
    \  r += s.z\n        s._push_ancestors(l, r)\n        res = -s.inf\n        while\
    \ l < r:\n            if l & 1:\n                v = d[l << 3]\n             \
    \   if v > res:\n                    res = v\n                l += 1\n       \
    \     if r & 1:\n                v = d[(r - 1) << 3]\n                if v > res:\n\
    \                    res = v\n            l >>= 1\n            r >>= 1\n     \
    \   return res\n\n    # option: \u4E00\u70B9\u66F4\u65B0\uFF08O(log N)\uFF09\n\
    \    def set(s, p, x):\n        assert 0 <= p < s.n\n        push = s._push\n\
    \        p += s.z\n        for i in range(s.log, 0, -1):\n            push(p >>\
    \ i)\n        j = p << 3\n        s.d[j] = s.d[j + 3] = s.sm[p] = x\n        up\
    \ = s._up\n        for i in range(s.log, 0, -1):\n            up.append(p >> i)\n\
    \        s._update_nodes(up)\n\n    # option: a[p] \u3092\u53D6\u5F97\u3059\u308B\
    \uFF08O(log N)\uFF09\n    def get(s, p):\n        assert 0 <= p < s.n\n      \
    \  push = s._push\n        p += s.z\n        for i in range(s.log, 0, -1):\n \
    \           push(p >> i)\n        return s.d[p << 3]\n\n    # option: \u5168\u533A\
    \u9593\u306E\u7DCF\u548C\uFF08O(1)\uFF09\u30FB\u6700\u5C0F\u5024\u30FB\u6700\u5927\
    \u5024\uFF08O(log N)\uFF09\u3092\u8FD4\u3059\n    def all_sum(s):\n        return\
    \ s.sm[1]\n\n    def all_min(s):\n        return s.d[11] if s.n == s.z else s.range_min(0,\
    \ s.n)\n\n    def all_max(s):\n        return s.d[8] if s.n == s.z else s.range_max(0,\
    \ s.n)\n\n    # option: print(seg) \u3067\u9045\u5EF6\u3092\u53CD\u6620\u3057\u305F\
    \u8981\u7D20\u3092\u8868\u793A\uFF08O(N log N)\uFF09\n    def __str__(s):\n  \
    \      return str([s.get(i) for i in range(s.n)])\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/data_structure/SegtreeBeats.py
  requiredBy: []
  timestamp: '2026-12-22 21:25:17+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/data_structure/SegtreeBeats.py
layout: document
redirect_from:
- /library/algorithm_library/python/data_structure/SegtreeBeats.py
- /library/algorithm_library/python/data_structure/SegtreeBeats.py.html
title: algorithm_library/python/data_structure/SegtreeBeats.py
---
