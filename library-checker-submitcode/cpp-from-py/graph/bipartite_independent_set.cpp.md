---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp
    title: algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/bipartite_independent_set
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/bipartite_independent_set.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/bipartite_independent_set\n#line\
    \ 1 \"algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\n// \u53F3\u9802\u70B9\u306E\u756A\u53F7\u306F [0,m)\u3002\
    \u5DE6\u9802\u70B9\u3054\u3068\u306E\u76F8\u624B\u3092\u8FD4\u3059\u3002\u672A\
    \u30DE\u30C3\u30C1\u306F -1\u3002\nvector<int> hopcroft_karp(const vector<vector<int>>&\
    \ g, int m) {\n    int n = (int)g.size();\n    vector<int> left(n, -1), right(m,\
    \ -1);\n    vector<int> fhead(n + 1, 0), rhead(m + 1, 0);\n    for (int u = 0;\
    \ u < n; ++u) {\n        fhead[u + 1] = fhead[u] + (int)g[u].size();\n       \
    \ for (int v : g[u]) {\n            ++rhead[v + 1];\n            if (left[u] <\
    \ 0 && right[v] < 0) {\n                left[u] = v;\n                right[v]\
    \ = u;\n            }\n        }\n    }\n    int E = fhead[n];\n    if (!E) return\
    \ left;\n    vector<int> fto(E);\n    for (int u = 0; u < n; ++u)\n        copy(g[u].begin(),\
    \ g[u].end(), fto.begin() + fhead[u]);\n    for (int v = 0; v < m; ++v) rhead[v\
    \ + 1] += rhead[v];\n    vector<int> rto(E), ptr(rhead.begin(), rhead.end() -\
    \ 1);\n    for (int u = 0; u < n; ++u)\n        for (int e = fhead[u]; e < fhead[u\
    \ + 1]; ++e)\n            rto[ptr[fto[e]]++] = u;\n\n    vector<int> free_l, src_r;\n\
    \    free_l.reserve(n);\n    src_r.reserve(m);\n    for (int u = 0; u < n; ++u)\n\
    \        if (left[u] < 0 && fhead[u] < fhead[u + 1]) free_l.push_back(u);\n  \
    \  for (int v = 0; v < m; ++v)\n        if (right[v] < 0 && rhead[v] < rhead[v\
    \ + 1]) src_r.push_back(v);\n\n    vector<int> dist(n), it(n), que(m), nxt_que(m),\
    \ path_u(n + 1);\n    while (!free_l.empty() && !src_r.empty()) {\n        fill(dist.begin(),\
    \ dist.end(), -1);\n        int qn = 0;\n        for (int v : src_r)\n       \
    \     if (right[v] < 0) que[qn++] = v;\n        src_r.assign(que.begin(), que.begin()\
    \ + qn);\n        if (!qn) break;\n\n        // \u672A\u30DE\u30C3\u30C1\u53F3\
    \u9802\u70B9\u304B\u3089\u9006\u5411\u304D BFS \u3067\u3001\u53F3\u5074\u306E\u7A7A\
    \u304D\u3078\u5C4A\u304F\u5DE6\u9802\u70B9\u306B\u3060\u3051\u8DDD\u96E2\u3092\
    \u632F\u308B\u3002\n        int d = 1;\n        bool reached = false;\n      \
    \  while (qn > 0) {\n            int nn = 0;\n            for (int qi = 0; qi\
    \ < qn; ++qi) {\n                int v = que[qi];\n                for (int e\
    \ = rhead[v]; e < rhead[v + 1]; ++e) {\n                    int u = rto[e];\n\
    \                    if (dist[u] < 0) {\n                        dist[u] = d;\n\
    \                        int w = left[u];\n                        if (w >= 0)\n\
    \                            nxt_que[nn++] = w;\n                        else\n\
    \                            reached = true;\n                    }\n        \
    \        }\n            }\n            que.swap(nxt_que);\n            qn = nn;\n\
    \            ++d;\n        }\n        if (!reached) break;\n\n        copy(fhead.begin(),\
    \ fhead.begin() + n, it.begin());\n        int next_free = 0;\n        for (int\
    \ s : free_l) {\n            if (dist[s] <= 0) continue;\n            int sp =\
    \ 0;\n            path_u[0] = s;\n            bool augmented = false;\n      \
    \      while (sp >= 0) {\n                int u = path_u[sp];\n              \
    \  int want = dist[u] - 1;\n                int e = it[u], end_e = fhead[u + 1];\n\
    \                bool pushed = false;\n                while (e < end_e) {\n \
    \                   int v = fto[e++];\n                    int w = right[v];\n\
    \                    if (w < 0) {\n                        if (want == 0) {\n\
    \                            it[u] = e;\n                            int cur_v\
    \ = v;\n                            for (int i = sp; i >= 0; --i) {\n        \
    \                        int x = path_u[i];\n                                right[cur_v]\
    \ = x;\n                                swap(cur_v, left[x]);\n              \
    \              }\n                            augmented = true;\n            \
    \                sp = -1;\n                            pushed = true;\n      \
    \                      break;\n                        }\n                   \
    \ } else if (dist[w] == want) {\n                        it[u] = e;\n        \
    \                path_u[++sp] = w;\n                        pushed = true;\n \
    \                       break;\n                    }\n                }\n   \
    \             if (!pushed) {\n                    it[u] = end_e;\n           \
    \         dist[u] = -1;\n                    --sp;\n                }\n      \
    \      }\n            if (!augmented) free_l[next_free++] = s;\n        }\n  \
    \      free_l.resize(next_free);\n    }\n    return left;\n}\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/bipartite_independent_set.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int l, r, m;\n    cin >> l >> r >> m;\n    vector<vector<int>> g(l);\n  \
    \  for (int i = 0; i < m; i++) {\n        int a, b;\n        cin >> a >> b;\n\
    \        g[a].push_back(b);\n    }\n\n    auto match_l = hopcroft_karp(g, r);\n\
    \    vector<int> match_r(r, -1);\n    for (int u = 0; u < l; u++) {\n        if\
    \ (match_l[u] >= 0) match_r[match_l[u]] = u;\n    }\n\n    vector<char> vis_l(l,\
    \ 0), vis_r(r, 0);\n    vector<int> st;\n    for (int u = 0; u < l; u++) {\n \
    \       if (match_l[u] == -1) {\n            vis_l[u] = 1;\n            st.push_back(u);\n\
    \        }\n    }\n\n    while (!st.empty()) {\n        int u = st.back();\n \
    \       st.pop_back();\n        for (int v : g[u]) {\n            if (!vis_r[v])\
    \ {\n                vis_r[v] = 1;\n                int nu = match_r[v];\n   \
    \             if (nu != -1 && !vis_l[nu]) {\n                    vis_l[nu] = 1;\n\
    \                    st.push_back(nu);\n                }\n            }\n   \
    \     }\n    }\n\n    vector<int> ans;\n    ans.reserve(l + r);\n    for (int\
    \ u = 0; u < l; u++) {\n        if (vis_l[u]) ans.push_back(u);\n    }\n    for\
    \ (int v = 0; v < r; v++) {\n        if (!vis_r[v]) ans.push_back(l + v);\n  \
    \  }\n    cout << ans.size() << '\\n';\n    for (int i = 0; i < (int)ans.size();\
    \ i++) {\n        if (i) cout << ' ';\n        cout << ans[i];\n    }\n    cout\
    \ << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/bipartite_independent_set\n#include\
    \ \"algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp\"\n\nint main() {\n\
    \    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int l, r, m;\n\
    \    cin >> l >> r >> m;\n    vector<vector<int>> g(l);\n    for (int i = 0; i\
    \ < m; i++) {\n        int a, b;\n        cin >> a >> b;\n        g[a].push_back(b);\n\
    \    }\n\n    auto match_l = hopcroft_karp(g, r);\n    vector<int> match_r(r,\
    \ -1);\n    for (int u = 0; u < l; u++) {\n        if (match_l[u] >= 0) match_r[match_l[u]]\
    \ = u;\n    }\n\n    vector<char> vis_l(l, 0), vis_r(r, 0);\n    vector<int> st;\n\
    \    for (int u = 0; u < l; u++) {\n        if (match_l[u] == -1) {\n        \
    \    vis_l[u] = 1;\n            st.push_back(u);\n        }\n    }\n\n    while\
    \ (!st.empty()) {\n        int u = st.back();\n        st.pop_back();\n      \
    \  for (int v : g[u]) {\n            if (!vis_r[v]) {\n                vis_r[v]\
    \ = 1;\n                int nu = match_r[v];\n                if (nu != -1 &&\
    \ !vis_l[nu]) {\n                    vis_l[nu] = 1;\n                    st.push_back(nu);\n\
    \                }\n            }\n        }\n    }\n\n    vector<int> ans;\n\
    \    ans.reserve(l + r);\n    for (int u = 0; u < l; u++) {\n        if (vis_l[u])\
    \ ans.push_back(u);\n    }\n    for (int v = 0; v < r; v++) {\n        if (!vis_r[v])\
    \ ans.push_back(l + v);\n    }\n    cout << ans.size() << '\\n';\n    for (int\
    \ i = 0; i < (int)ans.size(); i++) {\n        if (i) cout << ' ';\n        cout\
    \ << ans[i];\n    }\n    cout << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/hopcroft_karp.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/bipartite_independent_set.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/bipartite_independent_set.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/bipartite_independent_set.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/bipartite_independent_set.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/bipartite_independent_set.cpp
---
