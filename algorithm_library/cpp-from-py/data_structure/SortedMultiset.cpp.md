---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
    title: algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/double_ended_priority_queue_multiset.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/double_ended_priority_queue_multiset.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/ordered_set_multiset.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/ordered_set_multiset.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp\"\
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
    \ { return kth(index(x)); }\n};\n#endif\n"
  code: "#include <bits/stdc++.h>\n#include <ext/pb_ds/assoc_container.hpp>\n#include\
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
    \ { return kth(index(x)); }\n};\n#endif\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
  requiredBy:
  - algorithm_library/cpp-from-py/data_structure/SortedSet.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/ordered_set.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/ordered_set_multiset.cpp
  - library-checker-submitcode/cpp-from-py/data_structure/double_ended_priority_queue_multiset.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
- /library/algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp.html
title: algorithm_library/cpp-from-py/data_structure/SortedMultiset.cpp
---
