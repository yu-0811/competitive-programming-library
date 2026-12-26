---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/graph/UnionFind.cpp
    title: algorithm_library/cpp-from-py/graph/UnionFind.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
    title: algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/minimum_spanning_tree
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/minimum_spanning_tree\n#line 1 \"\
    algorithm_library/cpp-from-py/graph/UnionFind.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\nstruct UnionFind {\n    int n;\n    int component_count;\n\
    \    vector<int> p;\n\n    UnionFind(int n_) : n(n_), component_count(n), p(n,\
    \ -1) {}\n\n    int root(int x) {\n        int r = x;\n        while (p[r] >=\
    \ 0)\n            r = p[r];\n        while (x != r) {\n            int next =\
    \ p[x];\n            p[x] = r;\n            x = next;\n        }\n        return\
    \ r;\n    }\n\n    int union_(int x, int y) {\n        x = root(x);\n        y\
    \ = root(y);\n        if (x == y) return x;\n        if (p[x] > p[y]) swap(x,\
    \ y);\n        p[x] += p[y];\n        p[y] = x;\n        --component_count;\n\
    \        return x;\n    }\n\n    int size(int x) { return -p[root(x)]; }\n   \
    \ bool isSame(int x, int y) { return root(x) == root(y); }\n    vector<int> members(int\
    \ x) {\n        int r = root(x);\n        vector<int> res;\n        for (int i\
    \ = 0; i < n; i++)\n            if (root(i) == r) res.push_back(i);\n        return\
    \ res;\n    }\n    vector<int> roots() const {\n        vector<int> res;\n   \
    \     for (int i = 0; i < n; i++)\n            if (p[i] < 0) res.push_back(i);\n\
    \        return res;\n    }\n    int group_count() const { return component_count;\
    \ }\n    vector<vector<int>> all_group_members() {\n        vector<int> index(n,\
    \ -1);\n        vector<vector<int>> res;\n        for (int i = 0; i < n; i++)\
    \ {\n            int r = root(i);\n            if (index[r] < 0) {\n         \
    \       index[r] = res.size();\n                res.emplace_back();\n        \
    \    }\n            res[index[r]].push_back(i);\n        }\n        return res;\n\
    \    }\n};\n#line 1 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
    \n\n\n#line 4 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\nusing\
    \ namespace std;\n\nnamespace tuple_sort_detail {\n// \u5404\u6841\u306E\u5EA6\
    \u6570\u306F\u4E26\u3079\u66FF\u3048\u3066\u3082\u5909\u308F\u3089\u306A\u3044\
    \u30021 \u56DE\u306E\u8D70\u67FB\u3067\u307E\u3068\u3081\u3066\u6570\u3048\u308B\
    \u3002\ntemplate <size_t I, class T> void radix_sort(vector<T>& a, vector<T>&\
    \ tmp) {\n    using K = tuple_element_t<I, T>;\n    using U = make_unsigned_t<K>;\n\
    \    auto key = [](const T& x) -> U {\n        U u = get<I>(x);\n        if constexpr\
    \ (is_signed_v<K>) u ^= U(1) << (sizeof(K) * 8 - 1);\n        return u;\n    };\n\
    \    array<array<size_t, 256>, sizeof(K)> hist{};\n    for (const auto& x : a)\
    \ {\n        U u = key(x);\n        for (size_t j = 0; j < sizeof(K); ++j)\n \
    \           ++hist[j][(u >> (j * 8)) & 255];\n    }\n    for (size_t j = 0; j\
    \ < sizeof(K); ++j) {\n        auto& pos = hist[j];\n        auto digit = [&](const\
    \ T& x) { return (key(x) >> (j * 8)) & 255; };\n        if (pos[digit(a.front())]\
    \ == a.size()) continue;\n        size_t s = 0;\n        for (auto& count : pos)\
    \ {\n            size_t c = count;\n            count = s;\n            s += c;\n\
    \        }\n        if (tmp.empty()) tmp = a;\n        for (auto& x : a) tmp[pos[digit(x)]++]\
    \ = move(x);\n        a.swap(tmp);\n    }\n}\n\n// \u5F8C\u308D\u306E\u6210\u5206\
    \u304B\u3089\u5B89\u5B9A\u30BD\u30FC\u30C8\u3002\u5168\u6210\u5206\u3067\u540C\
    \u3058\u4F5C\u696D\u9818\u57DF\u3092\u4F7F\u3046\u3002\ntemplate <size_t I, class\
    \ T> void sort_keys(vector<T>& a, int k, vector<T>& tmp) {\n    if (I < size_t(k))\
    \ {\n        using K = tuple_element_t<I, T>;\n        auto less = [](const T&\
    \ x, const T& y) { return get<I>(x) < get<I>(y); };\n        if constexpr (is_integral_v<K>\
    \ && !is_same_v<K, bool>) {\n            if (a.size() >= 1024)\n             \
    \   radix_sort<I>(a, tmp);\n            else\n                stable_sort(a.begin(),\
    \ a.end(), less);\n        } else {\n            stable_sort(a.begin(), a.end(),\
    \ less);\n        }\n    }\n    if constexpr (I > 0) sort_keys<I - 1>(a, k, tmp);\n\
    }\n}  // namespace tuple_sort_detail\n\ntemplate <size_t I, class T> void tuple_sort_key(vector<T>&\
    \ a, int k) {\n    vector<T> tmp;\n    tuple_sort_detail::sort_keys<I>(a, k, tmp);\n\
    }\ntemplate <class T> vector<T>& tuple_sort(vector<T>& a, int k = tuple_size_v<T>)\
    \ {\n    assert(1 <= k && k <= int(tuple_size_v<T>));\n    tuple_sort_key<tuple_size_v<T>\
    \ - 1>(a, k);\n    return a;\n}\n\n#line 4 \"library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, m;\n    cin >> n >> m;\n    vector<tuple<int, int, int, int>> edges;\n\
    \    edges.reserve(m);\n    for (int i = 0; i < m; i++) {\n        int u, v, c;\n\
    \        cin >> u >> v >> c;\n        edges.emplace_back(c, u, v, i);\n    }\n\
    \n    UnionFind uf(n);\n    long long total = 0;\n    vector<int> chosen;\n  \
    \  chosen.reserve(n - 1);\n    for (const auto& [c, u, v, idx] : tuple_sort(edges,\
    \ 1)) {\n        if (!uf.isSame(u, v)) {\n            uf.union_(u, v);\n     \
    \       total += c;\n            chosen.push_back(idx);\n            if (uf.group_count()\
    \ == 1) break;\n        }\n    }\n\n    cout << total << '\\n';\n    for (int\
    \ i = 0; i < (int)chosen.size(); i++) {\n        if (i) cout << ' ';\n       \
    \ cout << chosen[i];\n    }\n    cout << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/minimum_spanning_tree\n#include\
    \ \"algorithm_library/cpp-from-py/graph/UnionFind.cpp\"\n#include \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int n, m;\n    cin >> n >> m;\n    vector<tuple<int, int, int, int>> edges;\n\
    \    edges.reserve(m);\n    for (int i = 0; i < m; i++) {\n        int u, v, c;\n\
    \        cin >> u >> v >> c;\n        edges.emplace_back(c, u, v, i);\n    }\n\
    \n    UnionFind uf(n);\n    long long total = 0;\n    vector<int> chosen;\n  \
    \  chosen.reserve(n - 1);\n    for (const auto& [c, u, v, idx] : tuple_sort(edges,\
    \ 1)) {\n        if (!uf.isSame(u, v)) {\n            uf.union_(u, v);\n     \
    \       total += c;\n            chosen.push_back(idx);\n            if (uf.group_count()\
    \ == 1) break;\n        }\n    }\n\n    cout << total << '\\n';\n    for (int\
    \ i = 0; i < (int)chosen.size(); i++) {\n        if (i) cout << ' ';\n       \
    \ cout << chosen[i];\n    }\n    cout << '\\n';\n    return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/graph/UnionFind.cpp
  - algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp
  requiredBy: []
  timestamp: '2026-12-26 10:29:02+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp
- /library/library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp.html
title: library-checker-submitcode/cpp-from-py/graph/minimum_spanning_tree.cpp
---
