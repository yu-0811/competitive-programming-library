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
    - https://judge.yosupo.jp/problem/sort_points_by_argument
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/sort_points_by_argument\n# include:\
    \ algorithm_library/codon/math/AngularSort.py\n# include: algorithm_library/codon/techniques/CmpSort.py\n\
    \n\ndef main():\n    N = ii()\n    lower: list[tuple[int, int]] = []\n    zeros:\
    \ list[tuple[int, int]] = []\n    upper: list[tuple[int, int]] = []\n    for _\
    \ in range(N):\n        xy = ms()\n        x, y = xy[0], xy[1]\n        if x ==\
    \ 0 and y == 0:\n            zeros.append((x, y))\n        elif y < 0:\n     \
    \       lower.append((x, y))\n        else:\n            upper.append((x, y))\n\
    \    # The library starts at angle 0; the problem uses (-pi, pi], with arg(0)=0.\n\
    \    cmp_sort(lower, compare)\n    cmp_sort(upper, compare)\n    points = lower\
    \ + zeros + upper\n    if points:\n        sys.stdout.write(\"\\n\".join(f\"{x}\
    \ {y}\" for x, y in points) + \"\\n\")\n\n\nif __name__ == \"__main__\":\n   \
    \ main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/math/sort_points_by_argument.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/math/sort_points_by_argument.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/math/sort_points_by_argument.py
- /library/library-checker-submitcode/codon/math/sort_points_by_argument.py.html
title: library-checker-submitcode/codon/math/sort_points_by_argument.py
---
