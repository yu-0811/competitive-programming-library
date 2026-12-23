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
    - https://judge.yosupo.jp/problem/two_sat
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# problem: https://judge.yosupo.jp/problem/two_sat\n# include: algorithm_library/codon/techniques/2-SAT.py\n\
    \n\ndef main():\n    header = readline().split()\n    n, m = int(header[2]), int(header[3])\n\
    \    clauses: list[tuple[int, bool, int, bool]] = []\n    for _ in range(m):\n\
    \        row = ms()\n        a, b = row[0], row[1]\n        clauses.append((abs(a)\
    \ - 1, a > 0, abs(b) - 1, b > 0))\n    answer = two_sat(n, clauses)\n    if answer\
    \ is None:\n        sys.stdout.write(\"s UNSATISFIABLE\\n\")\n    else:\n    \
    \    vals = [str(i + 1 if x else -(i + 1)) for i, x in enumerate(answer)]\n  \
    \      if vals:\n            sys.stdout.write(\"s SATISFIABLE\\nv \" + \" \".join(vals)\
    \ + \" 0\\n\")\n        else:\n            sys.stdout.write(\"s SATISFIABLE\\\
    nv 0\\n\")\n\n\nif __name__ == \"__main__\":\n    main()\n"
  dependsOn: []
  isVerificationFile: false
  path: library-checker-submitcode/codon/techniques/two_sat.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/codon/techniques/two_sat.py
layout: document
redirect_from:
- /library/library-checker-submitcode/codon/techniques/two_sat.py
- /library/library-checker-submitcode/codon/techniques/two_sat.py.html
title: library-checker-submitcode/codon/techniques/two_sat.py
---
