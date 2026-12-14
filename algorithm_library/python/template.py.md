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
    - https://amethyst-offer-c50.notion.site/58310f389ad34156bdfe2a3530056035?source=copy_link
    - https://github.com/yu-0811/competitive-programming-library
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: '# library: https://github.com/yu-0811/competitive-programming-library

    # memo: https://amethyst-offer-c50.notion.site/58310f389ad34156bdfe2a3530056035?source=copy_link

    import sys,math;sys.setrecursionlimit(10**8)

    # import pypyjit

    # pypyjit.set_param(''max_unroll_recursion=-1'')

    from collections import defaultdict,deque

    from itertools import combinations,permutations,accumulate,product

    from bisect import bisect_left,bisect_right

    from heapq import heappop,heappush,heapify

    #from more_itertools import distinct_permutations,distinct_combinations

    def input():return sys.stdin.readline().rstrip()

    def ii(): return int(input())

    def ms(): return map(int, input().split())

    def li(): return list(map(int,input().split()))

    inf = pow(10,18)

    mod = 998244353

    #//////////////////////////


    '
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/python/template.py
  requiredBy: []
  timestamp: '2026-12-14 16:42:25+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/python/template.py
layout: document
redirect_from:
- /library/algorithm_library/python/template.py
- /library/algorithm_library/python/template.py.html
title: algorithm_library/python/template.py
---
