---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/2-SAT.cpp
    title: algorithm_library/cpp-from-py/techniques/2-SAT.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/two_sat
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/two_sat\n#line 1 \"algorithm_library/cpp-from-py/techniques/2-SAT.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// (x[i] == f) \u307E\u305F\
    \u306F (x[j] == g)\u3002\u89E3\u304C\u306A\u3051\u308C\u3070 nullopt\u3002\noptional<vector<bool>>\
    \ two_sat(int n, const vector<tuple<int, bool, int, bool>>& clause) {\n    int\
    \ N = 2 * n;\n    vector<int> start(N + 1, 0);\n    for (auto [i, f, j, g] : clause)\
    \ {\n        ++start[(2 * i + f) ^ 1];\n        ++start[(2 * j + g) ^ 1];\n  \
    \  }\n    for (int i = 0; i < N; ++i) start[i + 1] += start[i];\n    vector<int>\
    \ to(start[N]);\n    for (auto [i, f, j, g] : clause) {\n        int a = 2 * i\
    \ + f, b = 2 * j + g;\n        to[--start[a ^ 1]] = b;\n        to[--start[b ^\
    \ 1]] = a;\n    }\n    // \u53CD\u5FA9 DFS \u3067\u5F37\u9023\u7D50\u6210\u5206\
    \u3092\u76F4\u63A5\u6C42\u3081\u3001\u77DB\u76FE\u3092\u898B\u3064\u3051\u6B21\
    \u7B2C\u6253\u3061\u5207\u308B\u3002\n    vector<int> pos(N, -1), active, roots,\
    \ st;\n    active.reserve(N);\n    roots.reserve(N);\n    st.reserve(N);\n   \
    \ int comp = N;\n    for (int r = 0; r < N; ++r) {\n        if (pos[r] != -1)\
    \ continue;\n        if (start[r] == start[r + 1]) {\n            pos[r] = comp++;\n\
    \            continue;\n        }\n        st.push_back(r);\n        while (!st.empty())\
    \ {\n            int v = st.back();\n            st.pop_back();\n            if\
    \ (v < 0) {\n                v = ~v;\n                if (roots.back() != pos[v])\
    \ continue;\n                int i = roots.back();\n                roots.pop_back();\n\
    \                while ((int)active.size() > i) {\n                    int u =\
    \ active.back();\n                    active.pop_back();\n                   \
    \ pos[u] = comp;\n                    if (pos[u ^ 1] == comp) return nullopt;\n\
    \                }\n                ++comp;\n            } else if (pos[v] < 0)\
    \ {\n                pos[v] = (int)active.size();\n                active.push_back(v);\n\
    \                roots.push_back(pos[v]);\n                st.push_back(~v);\n\
    \                for (int e = start[v]; e < start[v + 1]; ++e) {\n           \
    \         int u = to[e];\n                    if (pos[u] < N) st.push_back(u);\n\
    \                }\n            } else if (pos[v] < N) {\n                while\
    \ (roots.back() > pos[v]) roots.pop_back();\n            }\n        }\n    }\n\
    \    vector<bool> ans(n);\n    for (int i = 0; i < n; ++i) ans[i] = pos[2 * i]\
    \ > pos[2 * i + 1];\n    return ans;\n}\n#line 3 \"library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    string p, cnf;\n    int n, m;\n    cin >> p >> cnf >> n >> m;\n    vector<tuple<int,\
    \ bool, int, bool>> clauses;\n    clauses.reserve(m);\n    for (int i = 0; i <\
    \ m; i++) {\n        int a, b, zero;\n        cin >> a >> b >> zero;\n       \
    \ clauses.emplace_back(abs(a) - 1, a > 0, abs(b) - 1, b > 0);\n    }\n    auto\
    \ answer = two_sat(n, clauses);\n    if (!answer) {\n        cout << \"s UNSATISFIABLE\\\
    n\";\n    } else {\n        cout << \"s SATISFIABLE\\nv\";\n        for (int i\
    \ = 0; i < n; i++) {\n            cout << ' ' << ((*answer)[i] ? (i + 1) : -(i\
    \ + 1));\n        }\n        cout << \" 0\\n\";\n    }\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/two_sat\n#include \"algorithm_library/cpp-from-py/techniques/2-SAT.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    string p, cnf;\n    int n, m;\n    cin >> p >> cnf >> n >> m;\n    vector<tuple<int,\
    \ bool, int, bool>> clauses;\n    clauses.reserve(m);\n    for (int i = 0; i <\
    \ m; i++) {\n        int a, b, zero;\n        cin >> a >> b >> zero;\n       \
    \ clauses.emplace_back(abs(a) - 1, a > 0, abs(b) - 1, b > 0);\n    }\n    auto\
    \ answer = two_sat(n, clauses);\n    if (!answer) {\n        cout << \"s UNSATISFIABLE\\\
    n\";\n    } else {\n        cout << \"s SATISFIABLE\\nv\";\n        for (int i\
    \ = 0; i < n; i++) {\n            cout << ' ' << ((*answer)[i] ? (i + 1) : -(i\
    \ + 1));\n        }\n        cout << \" 0\\n\";\n    }\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/techniques/2-SAT.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
- /library/library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp.html
title: library-checker-submitcode/cpp-from-py/techniques/two_sat.cpp
---
