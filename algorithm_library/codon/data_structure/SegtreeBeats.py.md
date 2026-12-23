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
  code: "# template.py \u306E bit_length \u3092\u4F7F\u3046\u3002\nfrom bisect import\
    \ bisect_left, bisect_right\n\n# \u533A\u9593 chmin / chmax / \u52A0\u7B97 / \u4EE3\
    \u5165\u3068\u533A\u9593 sum / min / max\u30020-index\u3001\u534A\u958B\u533A\u9593\
    \ [l, r)\u3002\n# seg = SegtreeBeats(a)\n# seg.range_chmin(l, r, x); seg.range_chmax(l,\
    \ r, x); seg.range_add(l, r, x)\n# seg.range_update(l, r, x); seg.range_sum(l,\
    \ r); seg.range_min(l, r); seg.range_max(l, r)\n# seg.set(i, x); seg.get(i); seg.all_sum();\
    \ seg.all_min(); seg.all_max()\n# \u8981\u7D20\u3068\u66F4\u65B0\u5024\u306F (-inf,\
    \ inf) \u306B\u53CE\u3081\u308B\u3002\u533A\u9593\u548C\u3068\u9045\u5EF6\u52A0\
    \u7B97\u306F\u7B26\u53F7\u4ED8\u304D 64 \u30D3\u30C3\u30C8\u306E\u7BC4\u56F2\u3067\
    \u6271\u3046\u3002\n\n\n# \u6728\u306E\u5404\u7BC0\u70B9\u306F [l, r) \u3092\u62C5\
    \u5F53\u3057\u3001\u8449\u3060\u3051\u304C raw \u306E\u5024\u3092\u76F4\u63A5\u53C2\
    \u7167\u3059\u308B\u3002\n# add \u304C\u672A\u4F1D\u64AD\u306A\u3089\u307E\u305A\
    \u8DB3\u3057\u3001clip \u304C\u7ACB\u3063\u3066\u3044\u308C\u3070\u6B21\u306B\
    \ [lo, hi] \u306B\u53CE\u3081\u308B\u3002\n# lo == hi \u306E\u3068\u304D\u306F\
    \u5B50\u3084 raw \u306E\u72B6\u614B\u3092\u7121\u8996\u3057\u3066\u533A\u9593\u5168\
    \u4F53\u304C\u305D\u306E\u5024\u306B\u306A\u308B\u3002\nclass _BeatsNode:\n  \
    \  l: int\n    r: int\n    left: Optional[_BeatsNode]\n    right: Optional[_BeatsNode]\n\
    \    inf: int\n    lo: int\n    hi: int\n    lo2: int\n    hi2: int\n    nlo:\
    \ int\n    nhi: int\n    total: int\n    add: int\n    clip: bool\n\n    def __init__(self,\
    \ l: int, r: int, inf: int,\n                 left: Optional[_BeatsNode] = None,\
    \ right: Optional[_BeatsNode] = None):\n        self.l, self.r, self.inf = l,\
    \ r, inf\n        self.left, self.right = left, right\n        self.add = 0\n\
    \        self.clip = False\n\n    # lo, hi \u306F\u5E38\u306B\u6B63\u78BA\u3002\
    nlo > 0 \u306F\u7B2C2\u6975\u5024\u307E\u3067\u78BA\u5B9A\u3001-1 \u306F\u548C\
    \u307E\u3067\u30010 \u306F\u548C\u3082\u672A\u78BA\u5B9A\u3002\n    def flat(s,\
    \ x):\n        n = s.r - s.l\n        s.lo = s.hi = x\n        s.lo2, s.hi2 =\
    \ s.inf, -s.inf\n        s.nlo = s.nhi = n\n        s.total = x * n\n        s.add\
    \ = 0\n        s.clip = False\n\n    def shift(s, x):\n        if s.lo == s.hi:\n\
    \            s.flat(s.lo + x)\n            return\n        s.lo += x\n       \
    \ s.hi += x\n        if s.nlo:\n            s.total += (s.r - s.l) * x\n     \
    \       if s.nlo > 0:\n                s.lo2 += x\n                s.hi2 += x\n\
    \        s.add += x\n\n    def cap(s, x):\n        if s.hi <= x:\n           \
    \ return\n        if x <= s.lo:\n            s.flat(x)\n            return\n \
    \       if s.nlo > 0 and x > s.hi2:\n            s.total += (x - s.hi) * s.nhi\n\
    \            if s.lo2 == s.hi:\n                s.lo2 = x\n        elif s.nlo\
    \ > 0 and x <= s.lo2:\n            s.nhi = s.r - s.l - s.nlo\n            s.total\
    \ = s.lo * s.nlo + x * s.nhi\n            s.lo2, s.hi2 = x, s.lo\n        else:\n\
    \            s.nlo = 0\n        s.hi = x\n        s.clip = True\n\n    def floor(s,\
    \ x):\n        if s.lo >= x:\n            return\n        if x >= s.hi:\n    \
    \        s.flat(x)\n            return\n        if s.nlo > 0 and x < s.lo2:\n\
    \            s.total += (x - s.lo) * s.nlo\n            if s.hi2 == s.lo:\n  \
    \              s.hi2 = x\n        elif s.nlo > 0 and x >= s.hi2:\n           \
    \ s.nlo = s.r - s.l - s.nhi\n            s.total = x * s.nlo + s.hi * s.nhi\n\
    \            s.lo2, s.hi2 = s.hi, x\n        else:\n            s.nlo = 0\n  \
    \      s.lo = x\n        s.clip = True\n\n    # \u90E8\u5206\u66F4\u65B0\u306E\
    \u5883\u754C\u3067\u306E\u307F\u4F7F\u3046\u3002\u52A0\u7B97\u3068\u4E0A\u4E0B\
    \u9650\u3092\u4E00\u5EA6\u306B\u5408\u6210\u3057\u3001\u96C6\u7D04\u306F\u5F8C\
    \u56DE\u3057\u306B\u3059\u308B\u3002\n    def fuse(s, d, lo, hi):\n        a,\
    \ b = s.lo + d, s.hi + d\n        if b <= lo:\n            s.flat(lo)\n      \
    \  elif a >= hi:\n            s.flat(hi)\n        elif a == b:\n            s.flat(a)\n\
    \        else:\n            if a < lo:\n                a = lo\n            if\
    \ b > hi:\n                b = hi\n            s.lo, s.hi = a, b\n           \
    \ s.add += d\n            s.clip = True\n            s.nlo = 0\n\n    def clamp(s,\
    \ lo, hi):\n        # \u4E0A\u4F4D1\u7A2E\u985E\u3060\u3051\u304C\u6B8B\u308B\u5834\
    \u5408\u306F\u4E0B\u9650\u304B\u3089\u51E6\u7406\u3057\u3001\u500B\u6570\u3092\
    \u5931\u308F\u306A\u3044\u3002\n        if s.nlo > 0 and s.hi2 <= lo:\n      \
    \      s.floor(lo)\n            s.cap(hi)\n        else:\n            s.cap(hi)\n\
    \            s.floor(lo)\n\n    def push(s, updating):\n        lo, hi, d, clip\
    \ = s.lo, s.hi, s.add, s.clip\n        for c in (unwrap(s.left), unwrap(s.right)):\n\
    \            if lo == hi:\n                c.flat(lo)\n            elif updating\
    \ and clip:\n                c.fuse(d, lo, hi)\n            else:\n          \
    \      if d:\n                    c.shift(d)\n                if clip:\n     \
    \               c.clamp(lo, hi)\n        s.add = 0\n        s.clip = False\n\n\
    \    def pull(s):\n        a, b = unwrap(s.left), unwrap(s.right)\n        s.total\
    \ = a.total + b.total\n        if a.lo < b.lo:\n            s.lo = a.lo\n    \
    \        s.nlo = a.nlo\n            s.lo2 = a.lo2 if a.lo2 < b.lo else b.lo\n\
    \        elif a.lo > b.lo:\n            s.lo = b.lo\n            s.nlo = b.nlo\n\
    \            s.lo2 = b.lo2 if b.lo2 < a.lo else a.lo\n        else:\n        \
    \    s.lo = a.lo\n            s.nlo = a.nlo + b.nlo\n            s.lo2 = a.lo2\
    \ if a.lo2 < b.lo2 else b.lo2\n        if a.hi > b.hi:\n            s.hi = a.hi\n\
    \            s.nhi = a.nhi\n            s.hi2 = a.hi2 if a.hi2 > b.hi else b.hi\n\
    \        elif a.hi < b.hi:\n            s.hi = b.hi\n            s.nhi = b.nhi\n\
    \            s.hi2 = b.hi2 if b.hi2 > a.hi else a.hi\n        else:\n        \
    \    s.hi = a.hi\n            s.nhi = a.nhi + b.nhi\n            s.hi2 = a.hi2\
    \ if a.hi2 > b.hi2 else b.hi2\n\n    # \u672B\u7AEF\u30D6\u30ED\u30C3\u30AF\u306E\
    \u5B8C\u5168\u306A\u8981\u7D04\u3092\u5FA9\u5143\u3059\u308B\u3002raw \u81EA\u4F53\
    \u306F\u66F8\u304D\u63DB\u3048\u306A\u3044\u3002\n    def finish(s, raw):\n  \
    \      lo, hi, d = s.lo, s.hi, s.add\n        lo2, hi2 = s.inf, -s.inf\n     \
    \   nlo = nhi = total = 0\n        for i in range(s.l, s.r):\n            v =\
    \ raw[i] + d\n            if v < lo:\n                v = lo\n            elif\
    \ v > hi:\n                v = hi\n            if v == lo:\n                nlo\
    \ += 1\n            elif v < lo2:\n                lo2 = v\n            if v ==\
    \ hi:\n                nhi += 1\n            elif v > hi2:\n                hi2\
    \ = v\n            total += v\n        s.lo2, s.hi2 = lo2, hi2\n        s.nlo,\
    \ s.nhi = nlo, nhi\n        s.total = total\n\n    # \u90E8\u5206\u66F4\u65B0\u3059\
    \u308B\u30D6\u30ED\u30C3\u30AF\u3060\u3051\u9045\u5EF6\u3092\u53CD\u6620\u3057\
    \u3001\u7B2C2\u6975\u5024\u306E\u8A08\u7B97\u3092\u7701\u304F\u3002\n    def edit(s,\
    \ raw, l, r, x, op):\n        lo, hi, d = s.lo, s.hi, s.add\n        mn, mx, total\
    \ = s.inf, -s.inf, 0\n        for i in range(s.l, s.r):\n            v = raw[i]\
    \ + d\n            if v < lo:\n                v = lo\n            elif v > hi:\n\
    \                v = hi\n            if l <= i < r:\n                if op ==\
    \ 2:\n                    v += x\n                elif op == 3 or (op == 0 and\
    \ v > x) or (op == 1 and v < x):\n                    v = x\n            if v\
    \ < mn:\n                mn = v\n            if v > mx:\n                mx =\
    \ v\n            raw[i] = v\n            total += v\n        if mn == mx:\n  \
    \          s.flat(mn)\n        else:\n            s.lo, s.hi, s.total = mn, mx,\
    \ total\n            s.add = 0\n            s.clip = False\n            s.nlo\
    \ = -1\n\n\nclass _BeatsTree:\n    _BLOCK: ClassVar[int] = 32\n    _RUN_LIMIT:\
    \ ClassVar[int] = 256\n    raw: list[int]\n    ends: list[int]\n    vals: list[int]\n\
    \    lower: int\n    upper: int\n    until: int\n    todo: list[_BeatsNode]\n\
    \    up: list[_BeatsNode]\n    fix: list[_BeatsNode]\n    root: _BeatsNode\n\n\
    \    def __init__(self, raw: list[int], inf: int):\n        self.raw = raw\n \
    \       self.ends = []\n        self.vals = []\n        self.lower = self.upper\
    \ = 0\n        self.until = 1\n        self.todo = []\n        self.up = []\n\
    \        self.fix = []\n        n = len(raw)\n        block = self._BLOCK\n  \
    \      level: list[_BeatsNode] = []\n        for l in range(0, n, block):\n  \
    \          r = min(n, l + block)\n            p = _BeatsNode(l, r, inf)\n    \
    \        a = raw[l:r]\n            p.lo, p.hi = min(a), max(a)\n            if\
    \ p.lo == p.hi:\n                p.flat(p.lo)\n            else:\n           \
    \     p.finish(raw)\n            level.append(p)\n        while len(level) > 1:\n\
    \            parents = []\n            for i in range(1, len(level), 2):\n   \
    \             a, b = level[i - 1], level[i]\n                p = _BeatsNode(a.l,\
    \ b.r, inf, a, b)\n                p.pull()\n                parents.append(p)\n\
    \            if len(level) & 1:\n                parents.append(level[-1])\n \
    \           level = parents\n        self.root = level[0] if n else _BeatsNode(0,\
    \ 0, inf)\n\n    def _segments(s):\n        # \u5DE6\u304B\u3089 (\u533A\u9593\
    \u306E\u53F3\u7AEF, \u5024) \u3092\u8FD4\u3059\u3002\u96A3\u308A\u5408\u3046\u533A\
    \u9593\u304C\u540C\u5024\u3067\u3082\u3088\u3044\u3002\n        if s.ends:\n \
    \           yield from zip(s.ends, s.vals)\n            return\n        if not\
    \ s.raw:\n            return\n        todo = [s.root]\n        while todo:\n \
    \           p = todo.pop()\n            if p.lo == p.hi:\n                yield\
    \ p.r, p.lo\n            elif p.left is None:\n                for i in range(p.l,\
    \ p.r):\n                    yield i + 1, min(p.hi, max(p.lo, s.raw[i] + p.add))\n\
    \            else:\n                if p.clip or p.add:\n                    p.push(False)\n\
    \                todo.append(unwrap(p.right))\n                todo.append(unwrap(p.left))\n\
    \n    def _compress(s):\n        # \u540C\u5024\u306E\u9023\u7D9A\u533A\u9593\u304C\
    \u5C11\u306A\u3044\u3068\u304D\u3060\u3051\u3001\u6728\u306E\u4EE3\u308F\u308A\
    \u306B\u77ED\u3044\u30EA\u30B9\u30C8\u3092\u4F7F\u3046\u3002\n        # \u6570\
    \u304C\u591A\u3044\u3068\u5206\u304B\u3063\u305F\u6642\u70B9\u3067\u8D70\u67FB\
    \u3092\u6253\u3061\u5207\u308B\u3002\n        ends, vals = [], []\n        for\
    \ r, v in s._segments():\n            if vals and vals[-1] == v:\n           \
    \     ends[-1] = r\n            else:\n                if len(ends) == s._RUN_LIMIT:\n\
    \                    return\n                ends.append(r)\n                vals.append(v)\n\
    \        s.ends, s.vals = ends, vals\n        s.lower, s.upper = s.root.lo, s.root.hi\n\
    \n    # \u66F4\u65B0\u306E op \u306F 0: chmin, 1: chmax, 2: add, 3: \u4EE3\u5165\
    \u3002\n    # \u5B89\u5B9A\u5206\u5272\u3092\u7D99\u7D9A\u3059\u308B\u304B\u5224\
    \u65AD\u3059\u308B\u305F\u3081\u3001\u90E8\u5206\u66F4\u65B0\u306E\u6709\u7121\
    \u3092\u8FD4\u3059\u3002\n    def change(s, l, r, x, op):\n        if l == r:\n\
    \            return False\n        if not s.ends:\n            s.until -= 1\n\
    \            if s.until == 0:\n                s._compress()\n               \
    \ s.until = 2 * s._RUN_LIMIT\n            if not s.ends:\n                return\
    \ s._change_tree(l, r, x, op)\n        # \u30EA\u30B9\u30C8\u4F7F\u7528\u4E2D\u306E\
    \ lower, upper \u306F\u5168\u8981\u7D20\u3092\u542B\u3080\u4FDD\u5B88\u7684\u306A\
    \u4E0A\u4E0B\u754C\u3002\n        # \u7247\u65B9\u306E\u90E8\u5206\u5217\u304C\
    \u5909\u5316\u3057\u306A\u3044\u5834\u5408\u306F\u4E8C\u5206\u63A2\u7D22\u3082\
    \u4E0D\u8981\u3002\n        if op == 0:\n            if x >= s.upper:\n      \
    \          return False\n            if x < s.lower:\n                s.lower\
    \ = x\n        elif op == 1:\n            if x <= s.lower:\n                return\
    \ False\n            if x > s.upper:\n                s.upper = x\n        elif\
    \ op == 2:\n            if x > 0:\n                s.upper = min(s.root.inf, s.upper\
    \ + x)\n            else:\n                s.lower = max(-s.root.inf, s.lower\
    \ + x)\n        else:\n            s.lower, s.upper = min(s.lower, x), max(s.upper,\
    \ x)\n        ends, vals = s.ends, s.vals\n        i = bisect_right(ends, l)\n\
    \        j = bisect_left(ends, r, i)\n        if i == j:\n            y = vals[i]\n\
    \            if (op == 0 and y <= x) or (op == 1 and y >= x) or (op == 3 and y\
    \ == x):\n                return False\n        # [l, r) \u306E\u4E21\u7AEF\u3067\
    \u5206\u5272\u3002\u53F3\u7AEF\u3092\u5148\u306B\u51E6\u7406\u3059\u308B\u3068\
    \ i \u306F\u5909\u308F\u3089\u306A\u3044\u3002\n        if ends[j] > r:\n    \
    \        ends.insert(j, r)\n            vals.insert(j, vals[j])\n        if l\
    \ and (i == 0 or ends[i - 1] < l):\n            ends.insert(i, l)\n          \
    \  vals.insert(i, vals[i])\n            i += 1\n            j += 1\n        #\
    \ \u5DE6\u306E\u96A3\u3082\u542B\u3081\u3066\u540C\u5024\u533A\u9593\u3092\u307E\
    \u3068\u3081\u3001\u6700\u5F8C\u306B\u53F3\u306E\u96A3\u3068\u306E\u5883\u754C\
    \u3092\u78BA\u8A8D\u3002\n        w = i\n        changed = False\n        for\
    \ k in range(i, j + 1):\n            v = vals[k]\n            if op == 2:\n  \
    \              v += x\n                changed = True\n            elif op ==\
    \ 3 or (op == 0 and v > x) or (op == 1 and v < x):\n                v = x\n  \
    \              changed = True\n            if w and v == vals[w - 1]:\n      \
    \          ends[w - 1] = ends[k]\n            else:\n                ends[w],\
    \ vals[w] = ends[k], v\n                w += 1\n        if j + 1 < len(ends) and\
    \ vals[w - 1] == vals[j + 1]:\n            w -= 1\n        if w <= j:\n      \
    \      del vals[w : j + 1]\n            del ends[w : j + 1]\n        if len(ends)\
    \ > 2 * s._RUN_LIMIT:\n            # \u66F4\u65B0\u3067\u5897\u3048\u305F\u5909\
    \u5316\u70B9\u3060\u3051\u6728\u306B\u5FA9\u5143\u3059\u308B\u3002\u9577\u3055\
    \ N \u306E\u518D\u69CB\u7BC9\u306F\u884C\u308F\u306A\u3044\u3002\n           \
    \ s.ends, s.vals = [], []\n            s.root.flat(vals[-1])\n            a =\
    \ 0\n            for k in range(len(ends) - 1):\n                s._change_tree(a,\
    \ ends[k], vals[k], 3)\n                a = ends[k]\n        return changed and\
    \ (l != 0 or r != s.root.r)\n\n    def _query_runs(s, l, r, op):\n        ends,\
    \ vals = s.ends, s.vals\n        i = bisect_right(ends, l)\n        if r <= ends[i]:\n\
    \            return (r - l) * vals[i] if op == 0 else vals[i]\n        j = bisect_left(ends,\
    \ r, i + 1)\n        if op:\n            return min(vals[i : j + 1]) if op ==\
    \ 1 else max(vals[i : j + 1])\n        res = (ends[i] - l) * vals[i]\n       \
    \ for k in range(i + 1, j):\n            res += (ends[k] - ends[k - 1]) * vals[k]\n\
    \        return res + (r - ends[j - 1]) * vals[j]\n\n    def _change_tree(s, l,\
    \ r, x, op):\n        root = s.root\n        if (op == 0 and root.hi <= x) or\
    \ (op == 1 and root.lo >= x):\n            return False\n        todo, up = s.todo,\
    \ s.up\n        todo.append(root)\n        while todo:\n            p = todo.pop()\n\
    \            if (op == 0 and p.hi <= x) or (op == 1 and p.lo >= x):\n        \
    \        continue\n            if l <= p.l and p.r <= r:\n                if op\
    \ == 0:\n                    p.cap(x)\n                elif op == 1:\n       \
    \             p.floor(x)\n                elif op == 2:\n                    p.shift(x)\n\
    \                else:\n                    p.flat(x)\n                continue\n\
    \            if p.left is None:\n                p.edit(s.raw, l, r, x, op)\n\
    \                continue\n            if p.clip or p.add or p.lo == p.hi:\n \
    \               p.push(True)\n            up.append(p)\n            a = unwrap(p.left)\n\
    \            if l < a.r:\n                todo.append(a)\n            if a.r <\
    \ r:\n                todo.append(unwrap(p.right))\n\n        # \u90E8\u5206\u66F4\
    \u65B0\u306E\u7956\u5148\u3067\u306F\u7B2C2\u6975\u5024\u3092\u4F5C\u308A\u76F4\
    \u3055\u306A\u3044\u3002\n        while up:\n            p = up.pop()\n      \
    \      a, b = unwrap(p.left), unwrap(p.right)\n            lo = a.lo if a.lo <\
    \ b.lo else b.lo\n            hi = a.hi if a.hi > b.hi else b.hi\n           \
    \ if lo == hi:\n                p.flat(lo)\n            else:\n              \
    \  p.lo, p.hi = lo, hi\n                if a.nlo and b.nlo:\n                \
    \    p.total = a.total + b.total\n                    p.nlo = -1\n           \
    \     else:\n                    p.nlo = 0\n        return l != 0 or r != root.r\n\
    \n    def repair(s, node):\n        # \u548C\u3092\u6C42\u3081\u308B\u533A\u9593\
    \u306B\u542B\u307E\u308C\u308B\u7BC0\u70B9\u3060\u3051\u3001\u5B50\u304B\u3089\
    \u9806\u306B\u5B8C\u5168\u306A\u8981\u7D04\u3078\u623B\u3059\u3002\n        fix\
    \ = s.fix\n        fix.append(node)\n        i = 0\n        while i < len(fix):\n\
    \            p = fix[i]\n            i += 1\n            if p.left is None:\n\
    \                p.finish(s.raw)\n                continue\n            if p.clip\
    \ or p.add:\n                p.push(False)\n            for child in (unwrap(p.left),\
    \ unwrap(p.right)):\n                if child.nlo <= 0:\n                    fix.append(child)\n\
    \        while fix:\n            p = fix.pop()\n            if p.left is not None:\n\
    \                p.pull()\n\n    def ensure_sum(s):\n        if not s.ends and\
    \ not s.root.nlo:\n            s.repair(s.root)\n\n    # op = 0: sum, 1: min,\
    \ 2: max\n    def query(s, l, r, op):\n        if s.ends:\n            return\
    \ s._query_runs(l, r, op)\n        todo = s.todo\n        todo.append(s.root)\n\
    \        ans = 0 if op == 0 else s.root.inf if op == 1 else -s.root.inf\n    \
    \    while todo:\n            p = todo.pop()\n            lo, hi = p.lo, p.hi\n\
    \            if l <= p.l and p.r <= r:\n                if op == 0:\n        \
    \            if not p.nlo:\n                        s.repair(p)\n            \
    \        ans += p.total\n                elif op == 1:\n                    if\
    \ lo < ans:\n                        ans = lo\n                elif hi > ans:\n\
    \                    ans = hi\n                continue\n            if lo ==\
    \ hi:\n                if op == 0:\n                    ans += (min(r, p.r) -\
    \ max(l, p.l)) * lo\n                elif op == 1:\n                    if lo\
    \ < ans:\n                        ans = lo\n                elif hi > ans:\n \
    \                   ans = hi\n                continue\n            if p.left\
    \ is None:\n                for i in range(max(l, p.l), min(r, p.r)):\n      \
    \              v = s.raw[i] + p.add\n                    if v < lo:\n        \
    \                v = lo\n                    elif v > hi:\n                  \
    \      v = hi\n                    if op == 0:\n                        ans +=\
    \ v\n                    elif op == 1:\n                        if v < ans:\n\
    \                            ans = v\n                    elif v > ans:\n    \
    \                    ans = v\n                continue\n            if p.clip\
    \ or p.add:\n                p.push(False)\n            a = unwrap(p.left)\n \
    \           if l < a.r:\n                todo.append(a)\n            if a.r <\
    \ r:\n                todo.append(unwrap(p.right))\n        return ans\n\n   \
    \ def values(s):\n        res = []\n        for r, v in s._segments():\n     \
    \       res.extend([v] * (r - len(res)))\n        return res\n\n\nclass SegtreeBeats:\n\
    \    \"\"\"\u534A\u958B\u533A\u9593\u306E chmin / chmax / \u52A0\u7B97 / \u4EE3\
    \u5165\u3001\u7DCF\u548C / \u6700\u5C0F\u5024 / \u6700\u5927\u5024\u3002\n\n \
    \   \u69CB\u7BC9\u30FB\u7A7A\u9593 O(N)\u3002\u65E2\u5B9A\u3067\u306F\u66F4\u65B0\
    \ O(log N)\u3001sum \u306F\u5FC5\u8981\u306A\u533A\u9593\u3092\u5FA9\u5143\u3059\
    \u308B\u305F\u3081\n    \u5358\u767A\u6700\u60AA O(N)\u3002Q \u64CD\u4F5C\u306E\
    \u5408\u8A08 O(N log N + Q log^2 N)\u3002\n    min / max / get \u306F O(log N)\u3001\
    all_min / all_max \u306F O(1)\u3001\u6587\u5B57\u5217\u5316\u306F O(N)\u3002\n\
    \    eager=True \u306F\u66F4\u65B0\u6642\u306B\u548C\u307E\u3067\u78BA\u5B9A\u3055\
    \u305B\u308B\u3002\u66F4\u65B0\u306F\u5358\u767A\u6700\u60AA O(N) \u306B\u306A\
    \u308B\u304C\u3001\n    range_sum \u306F O(log N)\u3001all_sum \u306F O(1)\u3002\
    \u5408\u8A08\u6642\u9593\u306E\u4E0A\u754C\u306F\u540C\u3058\u3002\n    \"\"\"\
    \n\n    def __init__(self, v: list[int], inf: int = 1 << 62, eager: bool = False):\n\
    \        a = v.copy()\n        self.n = n = len(a)\n        self.inf = inf\n \
    \       self._eager = eager\n        self._rank: list[int] = []\n        self._high:\
    \ Optional[_BeatsTree] = None\n        self._debt = 0\n        self._limit = n\
    \ // max(1, bit_length(n)) + 1\n\n        # \u521D\u671F\u5024\u3067\u5B89\u5B9A\
    \u5206\u5272\u3057\u3001\u7D2F\u7A4D\u500B\u6570\u3067\u5143\u306E\u533A\u9593\
    \u3092\u5404\u90E8\u5206\u5217\u306E\u533A\u9593\u306B\u5909\u63DB\u3059\u308B\
    \u3002\n        # \u540C\u3058\u5024\u306E\u9023\u7D9A\u533A\u9593\u304C\u534A\
    \u6E1B\u3059\u308B\u304B\u30012 \u7FA4\u306E\u9593\u9694\u304C\u4E21\u7FA4\u306E\
    \u5E45\u306E\u548C\u3088\u308A\u5927\u304D\u3044\u5834\u5408\u3060\u3051\u63A1\
    \u7528\u3002\n        if n >= 2:\n            lo, hi = min(a), max(a)\n      \
    \      pivot = (lo + hi) // 2\n            low_max, high_min = lo, hi\n      \
    \      prev = last_lo = last_hi = inf\n            runs = projected = 0\n    \
    \        for x in a:\n                if x != prev:\n                    runs\
    \ += 1\n                    prev = x\n                    if x <= pivot:\n   \
    \                     if x != last_lo:\n                            last_lo =\
    \ x\n                            projected += 1\n                        if x\
    \ > low_max:\n                            low_max = x\n                    else:\n\
    \                        if x != last_hi:\n                            last_hi\
    \ = x\n                            projected += 1\n                        if\
    \ x < high_min:\n                            high_min = x\n            gap = high_min\
    \ - low_max > (low_max - lo) + (hi - high_min)\n            if 2 * projected <=\
    \ runs or (gap and runs > 2):\n                low, high, rank = [], [], [0]\n\
    \                for x in a:\n                    if x <= pivot:\n           \
    \             low.append(x)\n                    else:\n                     \
    \   high.append(x)\n                    rank.append(len(low))\n              \
    \  self._rank = rank\n                self._low = _BeatsTree(low, inf)\n     \
    \           self._high = _BeatsTree(high, inf)\n                return\n     \
    \   self._low = _BeatsTree(a, inf)\n\n    def _values(s):\n        low = s._low.values()\n\
    \        rank = s._rank\n        if not rank:\n            return low\n      \
    \  high = unwrap(s._high).values()\n        values = []\n        for i in range(s.n):\n\
    \            k = rank[i]\n            values.append(low[k] if k != rank[i + 1]\
    \ else high[i - k])\n        return values\n\n    def _merge(s):\n        s._low\
    \ = _BeatsTree(s._values(), s.inf)\n        s._rank = []\n        s._high = None\n\
    \n    def _change(s, l, r, x, op):\n        assert 0 <= l <= r <= s.n\n      \
    \  if l == r or (op == 2 and not x):\n            return\n        rank = s._rank\n\
    \        if not rank:\n            s._low.change(l, r, x, op)\n        else:\n\
    \            a, b = rank[l], rank[r]\n            u = s._low.change(a, b, x, op)\n\
    \            v = unwrap(s._high).change(l - a, r - b, x, op)\n            # \u4E21\
    \u65B9\u3067\u90E8\u5206\u66F4\u65B0\u304C\u7D9A\u304F\u3068\u5206\u5272\u306E\
    \u5229\u70B9\u304C\u8584\u308C\u308B\u306E\u3067\u3001\u4E00\u5EA6\u3060\u3051\
    \u5143\u306B\u623B\u3059\u3002\n            if u and v:\n                s._debt\
    \ += 1\n            elif u != v and s._debt:\n                s._debt -= 1\n \
    \       if s._eager:\n            if rank and s._debt >= s._limit:\n         \
    \       s._merge()\n            s._low.ensure_sum()\n            if s._high is\
    \ not None:\n                unwrap(s._high).ensure_sum()\n\n    def range_chmin(s,\
    \ l, r, x):\n        s._change(l, r, x, 0)\n\n    def range_chmax(s, l, r, x):\n\
    \        s._change(l, r, x, 1)\n\n    def range_add(s, l, r, x):\n        s._change(l,\
    \ r, x, 2)\n\n    def range_update(s, l, r, x):\n        s._change(l, r, x, 3)\n\
    \n    def _query(s, l, r, op):\n        assert 0 <= l <= r <= s.n\n        if\
    \ l == r:\n            return 0 if op == 0 else s.inf if op == 1 else -s.inf\n\
    \        rank = s._rank\n        if not rank:\n            return s._low.query(l,\
    \ r, op)\n        if op == 0 and s._debt >= s._limit:\n            s._merge()\n\
    \            return s._low.query(l, r, op)\n        a, b = rank[l], rank[r]\n\
    \        if a == b:\n            return unwrap(s._high).query(l - a, r - b, op)\n\
    \        u = s._low.query(a, b, op)\n        if b - a == r - l:\n            return\
    \ u\n        v = unwrap(s._high).query(l - a, r - b, op)\n        if op == 0:\n\
    \            return u + v\n        return min(u, v) if op == 1 else max(u, v)\n\
    \n    def range_sum(s, l, r):\n        return s._query(l, r, 0)\n\n    def range_min(s,\
    \ l, r):\n        return s._query(l, r, 1)\n\n    def range_max(s, l, r):\n  \
    \      return s._query(l, r, 2)\n\n    def set(s, p, x):\n        assert 0 <=\
    \ p < s.n\n        s._change(p, p + 1, x, 3)\n\n    def get(s, p):\n        assert\
    \ 0 <= p < s.n\n        return s._query(p, p + 1, 1)\n\n    def all_sum(s):\n\
    \        return s._query(0, s.n, 0)\n\n    def all_min(s):\n        return s._query(0,\
    \ s.n, 1)\n\n    def all_max(s):\n        return s._query(0, s.n, 2)\n\n    def\
    \ __str__(s):\n        return str(s._values())\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/SegtreeBeats.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/SegtreeBeats.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/SegtreeBeats.py
- /library/algorithm_library/codon/data_structure/SegtreeBeats.py.html
title: algorithm_library/codon/data_structure/SegtreeBeats.py
---
