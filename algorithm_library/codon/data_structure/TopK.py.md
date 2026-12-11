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
  code: "# SortedMultiset.py \u3068\u4F75\u7528\u3059\u308B\u3002\nclass SumTopK:\n\
    \    # \u9577\u3055 N \u306E\u914D\u5217 A \u306E\u5927\u304D\u3044\u65B9\u304B\
    \u3089K\u500B\u306E\u548C\u3092\u9AD8\u901F\u306B\u7BA1\u7406\u3059\u308B\n  \
    \  def __init__(self, N, A, K):\n        self.A = A\n        self.K = K\n    \
    \    values = sorted(A)\n        self.ok = SortedMultiset(values[N - K:])  # \u4F7F\
    \u3046\u3084\u3064\n        self.ng = SortedMultiset(values[:N - K])  # \u4F7F\
    \u308F\u306A\u3044\u3084\u3064\n        self.ans = sum(values[N - K:])  # \u5927\
    \u304D\u3044\u65B9\u304B\u3089K\u500B\u306E\u548C\n\n    def add(self, y):  #\
    \ \u3069\u3053\u304B\u306E\u5024\u304Cy\u306B\u5909\u308F\u308B\n        self.ok.add(y)\n\
    \        self.ans += y\n        if len(self.ok) > self.K:\n            yy = self.ok.pop(0)\n\
    \            self.ans -= yy\n            self.ng.add(yy)\n\n    def DEL(self,\
    \ y):  # y\u3092\u524A\u9664\u3059\u308B\n        if len(self.ok) and y >= self.ok[0]:\n\
    \            self.ok.discard(y)\n            self.ans -= y\n            if len(self.ng):\n\
    \                yy = self.ng.pop()\n                self.ok.add(yy)\n       \
    \         self.ans += yy\n        else:\n            self.ng.discard(y)\n\n  \
    \  def update(self, x, y):  # A[x]\u3092y\u306B\u66F4\u65B0\u3057\u3001K\u500B\
    \u306E\u548C\u3092\u8FD4\u3059\n        self.add(y)\n        self.DEL(self.A[x])\n\
    \        self.A[x] = y\n        return self.ans\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/data_structure/TopK.py
  requiredBy: []
  timestamp: '2026-12-11 19:58:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/data_structure/TopK.py
layout: document
redirect_from:
- /library/algorithm_library/codon/data_structure/TopK.py
- /library/algorithm_library/codon/data_structure/TopK.py.html
title: algorithm_library/codon/data_structure/TopK.py
---
