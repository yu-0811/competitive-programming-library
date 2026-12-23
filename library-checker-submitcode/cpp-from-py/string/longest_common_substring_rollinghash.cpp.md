---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/string/RollingHash.cpp
    title: algorithm_library/cpp-from-py/string/RollingHash.cpp
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/problem/longest_common_substring
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/longest_common_substring\n#line\
    \ 1 \"algorithm_library/cpp-from-py/string/RollingHash.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\nstruct RollingHash {\n    using T = long long;\n    T\
    \ base, mod;\n    vector<T> hash, base_pow{1};\n    explicit RollingHash(const\
    \ string& s, T base = 1237, T mod = (1LL << 61) - 1)\n        : base(base), mod(mod)\
    \ {\n        init(s);\n    }\n    T reduce(__int128_t x) const {\n        x %=\
    \ mod;\n        return x < 0 ? x + mod : x;\n    }\n    void init(const string&\
    \ s) {\n        while (base_pow.size() <= s.size())\n            base_pow.push_back(reduce(__int128_t(base_pow.back())\
    \ * base));\n        hash.assign(s.size() + 1, 0);\n        for (size_t i = 0;\
    \ i < s.size(); i++)\n            hash[i + 1] = reduce(__int128_t(hash[i]) * base\
    \ + (unsigned char)s[i] - 'a' + 1);\n    }\n    T get_hash(int l, int r) const\
    \ {\n        return reduce(hash[r] - __int128_t(hash[l]) * base_pow[r - l]);\n\
    \    }\n};\n// \u8907\u6570\u30B1\u30FC\u30B9\u3067\u51AA\u8868\u3092\u518D\u5229\
    \u7528\u3059\u308B\u3002\ninline RollingHash rolling_hash_cache(\"\");\nvoid init(const\
    \ string& s) {\n    rolling_hash_cache.init(s);\n}\nlong long get_hash(int l,\
    \ int r) {\n    return rolling_hash_cache.get_hash(l, r);\n}\n#line 3 \"library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    string S, T;\n    cin >> S >> T;\n    RollingHash left(S), right(T);\n  \
    \  int n = (int)S.size(), m = (int)T.size();\n\n    struct SplitMix64 {\n    \
    \    size_t operator()(uint64_t x) const {\n            x += 0x9e3779b97f4a7c15ULL;\n\
    \            x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;\n            x = (x\
    \ ^ (x >> 27)) * 0x94d049bb133111ebULL;\n            return x ^ (x >> 31);\n \
    \       }\n    };\n\n    auto find_match = [&](int length) -> pair<int, int> {\n\
    \        unordered_map<long long, int, SplitMix64> positions;\n        positions.max_load_factor(0.7f);\n\
    \        positions.reserve(n - length + 1);\n        for (int i = 0; i <= n -\
    \ length; i++) {\n            positions[left.get_hash(i, i + length)] = i;\n \
    \       }\n        for (int j = 0; j <= m - length; j++) {\n            auto it\
    \ = positions.find(right.get_hash(j, j + length));\n            if (it != positions.end())\
    \ {\n                return {it->second, j};\n            }\n        }\n     \
    \   return {-1, -1};\n    };\n\n    int lo = 0, hi = min(n, m) + 1;\n    int a\
    \ = 0, b = 0;\n    while (hi - lo > 1) {\n        int length = (lo + hi) / 2;\n\
    \        auto [pa, pb] = find_match(length);\n        if (pa == -1) {\n      \
    \      hi = length;\n        } else {\n            lo = length;\n            a\
    \ = pa;\n            b = pb;\n        }\n    }\n    cout << a << ' ' << a + lo\
    \ << ' ' << b << ' ' << b + lo << '\\n';\n    return 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/longest_common_substring\n#include\
    \ \"algorithm_library/cpp-from-py/string/RollingHash.cpp\"\n\nint main() {\n \
    \   ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n    string S, T;\n\
    \    cin >> S >> T;\n    RollingHash left(S), right(T);\n    int n = (int)S.size(),\
    \ m = (int)T.size();\n\n    struct SplitMix64 {\n        size_t operator()(uint64_t\
    \ x) const {\n            x += 0x9e3779b97f4a7c15ULL;\n            x = (x ^ (x\
    \ >> 30)) * 0xbf58476d1ce4e5b9ULL;\n            x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;\n\
    \            return x ^ (x >> 31);\n        }\n    };\n\n    auto find_match =\
    \ [&](int length) -> pair<int, int> {\n        unordered_map<long long, int, SplitMix64>\
    \ positions;\n        positions.max_load_factor(0.7f);\n        positions.reserve(n\
    \ - length + 1);\n        for (int i = 0; i <= n - length; i++) {\n          \
    \  positions[left.get_hash(i, i + length)] = i;\n        }\n        for (int j\
    \ = 0; j <= m - length; j++) {\n            auto it = positions.find(right.get_hash(j,\
    \ j + length));\n            if (it != positions.end()) {\n                return\
    \ {it->second, j};\n            }\n        }\n        return {-1, -1};\n    };\n\
    \n    int lo = 0, hi = min(n, m) + 1;\n    int a = 0, b = 0;\n    while (hi -\
    \ lo > 1) {\n        int length = (lo + hi) / 2;\n        auto [pa, pb] = find_match(length);\n\
    \        if (pa == -1) {\n            hi = length;\n        } else {\n       \
    \     lo = length;\n            a = pa;\n            b = pb;\n        }\n    }\n\
    \    cout << a << ' ' << a + lo << ' ' << b << ' ' << b + lo << '\\n';\n    return\
    \ 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/string/RollingHash.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp
- /library/library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp.html
title: library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp
---
