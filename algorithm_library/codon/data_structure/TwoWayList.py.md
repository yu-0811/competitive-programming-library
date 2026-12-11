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
  code: "class TwoWayList:\n    # \u5024\u306F\u30CF\u30C3\u30B7\u30E5\u53EF\u80FD\
    \u3067\u91CD\u8907\u3057\u306A\u3044\u3002\u7A7A\u306E\u521D\u671F\u5217\u306B\
    \u306F\u8981\u7D20\u578B\u3092\u6307\u5B9A\u3059\u308B\u3002\n    def __init__(self,\
    \ values: list[T], T: type):\n        self.head: Optional[T] = None\n        self.tail:\
    \ Optional[T] = None\n        self.prev: dict[T, Optional[T]] = {}\n        self.next:\
    \ dict[T, Optional[T]] = {}\n        last: Optional[T] = None\n        for x in\
    \ values:\n            self.prev[x] = last\n            self.next[x] = None\n\
    \            if last is not None:\n                self.next[unwrap(last)] = x\n\
    \            else:\n                self.head = x\n            last = x\n    \
    \    self.tail = last\n\n    def append(s, x):\n        last = s.tail\n      \
    \  if last is None:\n            s.head = x\n            s.tail = x\n        \
    \    s.prev[x] = None\n            s.next[x] = None\n        else:\n         \
    \   s.insert_back(unwrap(last), x)\n\n    def appendleft(s, x):\n        first\
    \ = s.head\n        if first is None:\n            s.append(x)\n        else:\n\
    \            s.insert_front(unwrap(first), x)\n\n    def insert_front(s, x, y):\n\
    \        previous = s.prev[x]\n        s.prev[x] = y\n        s.prev[y], s.next[y]\
    \ = previous, x\n        if previous is None:\n            s.head = y\n      \
    \  else:\n            s.next[unwrap(previous)] = y\n\n    def insert_back(s, x,\
    \ y):\n        following = s.next[x]\n        s.next[x] = y\n        s.prev[y],\
    \ s.next[y] = x, following\n        if following is None:\n            s.tail\
    \ = y\n        else:\n            s.prev[unwrap(following)] = y\n\n    def del_x(s,\
    \ x):\n        a, b = s.prev.pop(x), s.next.pop(x)\n        if a is None:\n  \
    \          s.head = b\n        else:\n            s.next[unwrap(a)] = b\n    \
    \    if b is None:\n            s.tail = a\n        else:\n            s.prev[unwrap(b)]\
    \ = a\n\n    def res_LIST(s):\n        ans = []\n        x = s.head\n        while\
    \ x is not None:\n            value = unwrap(x)\n            ans.append(value)\n\
    \            x = s.next[value]\n        return ans\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/TwoWayList.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/TwoWayList.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/TwoWayList.py
- /library/algorithm_library/codon/data_structure/TwoWayList.py.html
title: algorithm_library/codon/data_structure/TwoWayList.py
---
