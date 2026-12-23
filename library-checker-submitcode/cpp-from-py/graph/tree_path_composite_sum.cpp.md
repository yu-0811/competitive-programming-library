---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/Rerooting.cpp
    title: algorithm_library/cpp-from-py/graph/Rerooting.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/tree_path_composite_sum
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/tree_path_composite_sum.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/tree_path_composite_sum\n#line 1\
    \ \"algorithm_library/cpp-from-py/graph/Rerooting.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\n// \u9802\u70B9\u3054\u3068\u306B\u96A3\u63A5\u30EA\u30B9\
    \u30C8\u306E\u9806\u3067\u4F75\u5408\u3002rerooting<false> \u306F\u6839\u3054\u3068\
    \u306E\u7B54\u3048\u3060\u3051\u3092\u8FD4\u3059\u3002\n// \u901A\u5E38\u306F\
    \ (\u7B54\u3048, \u5B50\u5074\u306E\u90E8\u5206\u6728, \u89AA\u5074\u306E\u90E8\
    \u5206\u6728)\u3002\u90E8\u5206\u6728\u306E\u72B6\u614B\u306F\u8FBA\u3092\u6E21\
    \u308B\u76F4\u524D\u306E\u5024\u3002\ntemplate <bool ReturnSubtrees = true, class\
    \ W, class T, class Merge, class Vertex, class Edge>\nauto rerooting(const vector<vector<pair<int,\
    \ W>>>& g, T e, Merge merge, Vertex add_vertex,\n               Edge add_edge)\
    \ {\n    int n = g.size();\n    vector<int> parent(n, -1), order;\n    vector<T>\
    \ ans(n, e), down(ReturnSubtrees ? n : 0, e), up(ReturnSubtrees ? n : 0, e);\n\
    \    if (n) order.push_back(0);\n    for (int i = 0; i < n; i++) {\n        int\
    \ v = order[i];\n        for (auto& [u, w] : g[v])\n            if (u != parent[v])\
    \ {\n                parent[u] = v;\n                order.push_back(u);\n   \
    \         }\n    }\n    for (int i = n - 1; i > 0; --i) {\n        int v = order[i];\n\
    \        T x = e;\n        const W* weight = nullptr;\n        for (auto& [u,\
    \ w] : g[v]) {\n            if (u == parent[v])\n                weight = &w;\n\
    \            else\n                x = merge(x, ans[u]);\n        }\n        x\
    \ = add_vertex(x, v);\n        if constexpr (ReturnSubtrees) down[v] = x;\n  \
    \      ans[v] = add_edge(x, *weight);\n    }\n    vector<T> right;\n    for (int\
    \ v : order) {\n        int m = g[v].size();\n        right.assign(m + 1, e);\n\
    \        for (int i = m - 1; i >= 0; --i) {\n            int u = g[v][i].first;\n\
    \            right[i] = merge(u == parent[v] ? ans[v] : ans[u], right[i + 1]);\n\
    \        }\n        T left = e;\n        for (int i = 0; i < m; ++i) {\n     \
    \       auto& [u, w] = g[v][i];\n            T incoming = u == parent[v] ? ans[v]\
    \ : ans[u];\n            if (u != parent[v]) {\n                T x = add_vertex(merge(left,\
    \ right[i + 1]), v);\n                if constexpr (ReturnSubtrees) up[u] = x;\n\
    \                ans[u] = add_edge(x, w);\n            }\n            left = merge(left,\
    \ incoming);\n        }\n        ans[v] = add_vertex(left, v);\n    }\n    if\
    \ constexpr (ReturnSubtrees)\n        return make_tuple(move(ans), move(down),\
    \ move(up));\n    else\n        return ans;\n}\n#line 3 \"library-checker-submitcode/cpp-from-py/graph/tree_path_composite_sum.cpp\"\
    \n\nconstexpr long long MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n\
    \    cin.tie(nullptr);\n\n    int N;\n    cin >> N;\n    vector<long long> values(N);\n\
    \    for (int i = 0; i < N; i++) {\n        cin >> values[i];\n    }\n    using\
    \ State = pair<long long, int>;\n    using Edge = pair<long long, long long>;\n\
    \    vector<vector<pair<int, Edge>>> g(N);\n    for (int i = 0; i < N - 1; i++)\
    \ {\n        int u, v;\n        long long b, c;\n        cin >> u >> v >> b >>\
    \ c;\n        g[u].push_back({v, {b, c}});\n        g[v].push_back({u, {b, c}});\n\
    \    }\n\n    auto merge = [](State a, State b) -> State {\n        long long\
    \ s = a.first + b.first;\n        if (s >= MOD) s -= MOD;\n        return {s,\
    \ a.second + b.second};\n    };\n    auto add_vertex = [&](State x, int v) ->\
    \ State {\n        long long s = x.first + values[v];\n        if (s >= MOD) s\
    \ -= MOD;\n        return {s, x.second + 1};\n    };\n    auto add_edge = [](State\
    \ x, Edge weight) -> State {\n        return {(weight.first * x.first + weight.second\
    \ * x.second) % MOD, x.second};\n    };\n\n    auto ans = rerooting<false>(g,\
    \ State{0, 0}, merge, add_vertex, add_edge);\n    for (int i = 0; i < N; i++)\
    \ {\n        if (i) cout << ' ';\n        cout << ans[i].first;\n    }\n    cout\
    \ << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/tree_path_composite_sum\n#include\
    \ \"algorithm_library/cpp-from-py/graph/Rerooting.cpp\"\n\nconstexpr long long\
    \ MOD = 998244353;\n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\
    \n    int N;\n    cin >> N;\n    vector<long long> values(N);\n    for (int i\
    \ = 0; i < N; i++) {\n        cin >> values[i];\n    }\n    using State = pair<long\
    \ long, int>;\n    using Edge = pair<long long, long long>;\n    vector<vector<pair<int,\
    \ Edge>>> g(N);\n    for (int i = 0; i < N - 1; i++) {\n        int u, v;\n  \
    \      long long b, c;\n        cin >> u >> v >> b >> c;\n        g[u].push_back({v,\
    \ {b, c}});\n        g[v].push_back({u, {b, c}});\n    }\n\n    auto merge = [](State\
    \ a, State b) -> State {\n        long long s = a.first + b.first;\n        if\
    \ (s >= MOD) s -= MOD;\n        return {s, a.second + b.second};\n    };\n   \
    \ auto add_vertex = [&](State x, int v) -> State {\n        long long s = x.first\
    \ + values[v];\n        if (s >= MOD) s -= MOD;\n        return {s, x.second +\
    \ 1};\n    };\n    auto add_edge = [](State x, Edge weight) -> State {\n     \
    \   return {(weight.first * x.first + weight.second * x.second) % MOD, x.second};\n\
    \    };\n\n    auto ans = rerooting<false>(g, State{0, 0}, merge, add_vertex,\
    \ add_edge);\n    for (int i = 0; i < N; i++) {\n        if (i) cout << ' ';\n\
    \        cout << ans[i].first;\n    }\n    cout << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/Rerooting.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/tree_path_composite_sum.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/tree_path_composite_sum.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/tree_path_composite_sum.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/tree_path_composite_sum.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/tree_path_composite_sum.cpp
---
