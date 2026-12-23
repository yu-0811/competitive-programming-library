---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
    title: algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
    title: algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/ordered_set
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/ordered_set\n#line 1 \"algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp\"\
    \n#include <bits/stdc++.h>\n#include <ext/pb_ds/assoc_container.hpp>\n#include\
    \ <ext/pb_ds/tree_policy.hpp>\n#ifndef CPP_FROM_PY_SORTED_MULTISET\n#define CPP_FROM_PY_SORTED_MULTISET\n\
    using namespace std;\n\n// GNU PBDS \u306E\u9806\u5E8F\u7D71\u8A08\u6728\u3002\
    \u633F\u5165\u9806\u306E\u756A\u53F7\u3067\u91CD\u8907\u3092\u533A\u5225\u3059\
    \u308B\u3002\ntemplate <class T = long long> struct SortedMultiset {\n    using\
    \ Key = pair<T, size_t>;\n    __gnu_pbds::tree<Key, __gnu_pbds::null_type, less<Key>,\
    \ __gnu_pbds::rb_tree_tag,\n                     __gnu_pbds::tree_order_statistics_node_update>\n\
    \        tree;\n    size_t serial = 0;\n    explicit SortedMultiset(const vector<T>&\
    \ a = {}) {\n        for (auto& x : a)\n            add(x);\n    }\n    struct\
    \ const_iterator {\n        typename decltype(tree)::const_iterator it;\n    \
    \    const T& operator*() const { return it->first; }\n        const_iterator&\
    \ operator++() {\n            ++it;\n            return *this;\n        }\n  \
    \      bool operator!=(const const_iterator& other) const { return it != other.it;\
    \ }\n    };\n    const_iterator begin() const { return {tree.begin()}; }\n   \
    \ const_iterator end() const { return {tree.end()}; }\n    int size() const {\
    \ return tree.size(); }\n    bool empty() const { return tree.empty(); }\n   \
    \ int index(const T& x) const { return tree.order_of_key({x, 0}); }\n    int index_right(const\
    \ T& x) const { return tree.order_of_key({x, serial}); }\n    int count(const\
    \ T& x) const { return index_right(x) - index(x); }\n    bool contains(const T&\
    \ x) const { return count(x) != 0; }\n    bool add(const T& x) {\n        tree.insert({x,\
    \ serial++});\n        return true;\n    }\n    bool discard(const T& x) {\n \
    \       auto it = tree.lower_bound({x, 0});\n        if (it == tree.end() || it->first\
    \ != x) return false;\n        tree.erase(it);\n        return true;\n    }\n\
    \    auto at(int i) const {\n        if (i < 0) i += size();\n        if (i <\
    \ 0 || i >= size()) throw out_of_range(\"SortedMultiset\");\n        return tree.find_by_order(i);\n\
    \    }\n    T operator[](int i) const { return at(i)->first; }\n    T pop(int\
    \ i = -1) {\n        auto key = *at(i);\n        tree.erase(key);\n        return\
    \ key.first;\n    }\n    optional<T> kth(int i) const {\n        if (i < 0 ||\
    \ i >= size()) return nullopt;\n        return (*this)[i];\n    }\n    optional<T>\
    \ lt(const T& x) const { return kth(index(x) - 1); }\n    optional<T> le(const\
    \ T& x) const { return kth(index_right(x) - 1); }\n    optional<T> gt(const T&\
    \ x) const { return kth(index_right(x)); }\n    optional<T> ge(const T& x) const\
    \ { return kth(index(x)); }\n};\n#endif\n#line 2 \"algorithm_library/cpp-from-py/data_structure/SortedSet.cpp\"\
    \ntemplate <class T = long long> struct SortedSet : SortedMultiset<T> {\n    explicit\
    \ SortedSet(const vector<T>& a = {}) {\n        for (auto& x : a)\n          \
    \  add(x);\n    }\n    bool add(const T& x) {\n        if (this->contains(x))\
    \ return false;\n        return SortedMultiset<T>::add(x);\n    }\n};\n#line 3\
    \ \"library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp\"\n\n\
    int main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    int\
    \ N, Q;\n    cin >> N >> Q;\n    vector<long long> init(N);\n    for (int i =\
    \ 0; i < N; i++) cin >> init[i];\n    SortedSet<long long> s(init);\n    for (int\
    \ i = 0; i < Q; i++) {\n        int t;\n        long long x;\n        cin >> t\
    \ >> x;\n        if (t == 0) {\n            s.add(x);\n        } else if (t ==\
    \ 1) {\n            s.discard(x);\n        } else if (t == 2) {\n            cout\
    \ << (x <= s.size() ? s[static_cast<int>(x) - 1] : -1LL) << '\\n';\n        }\
    \ else if (t == 3) {\n            cout << s.index_right(x) << '\\n';\n       \
    \ } else if (t == 4) {\n            auto y = s.lt(x + 1);\n            cout <<\
    \ (y ? *y : -1LL) << '\\n';\n        } else {\n            auto y = s.gt(x - 1);\n\
    \            cout << (y ? *y : -1LL) << '\\n';\n        }\n    }\n    return 0;\n\
    }\n"
  code: "// problem: https://judge.yosupo.jp/problem/ordered_set\n#include \"algorithm_library/cpp-from-py/data_structure/SortedSet.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    vector<long long> init(N);\n    for (int\
    \ i = 0; i < N; i++) cin >> init[i];\n    SortedSet<long long> s(init);\n    for\
    \ (int i = 0; i < Q; i++) {\n        int t;\n        long long x;\n        cin\
    \ >> t >> x;\n        if (t == 0) {\n            s.add(x);\n        } else if\
    \ (t == 1) {\n            s.discard(x);\n        } else if (t == 2) {\n      \
    \      cout << (x <= s.size() ? s[static_cast<int>(x) - 1] : -1LL) << '\\n';\n\
    \        } else if (t == 3) {\n            cout << s.index_right(x) << '\\n';\n\
    \        } else if (t == 4) {\n            auto y = s.lt(x + 1);\n           \
    \ cout << (y ? *y : -1LL) << '\\n';\n        } else {\n            auto y = s.gt(x\
    \ - 1);\n            cout << (y ? *y : -1LL) << '\\n';\n        }\n    }\n   \
    \ return 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
  - algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp
- /library/library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp.html
title: library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp
---
