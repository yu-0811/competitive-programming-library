---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp
    title: library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/string/RollingHash.cpp\"\n\
    #include <bits/stdc++.h>\nusing namespace std;\n\nstruct RollingHash {\n    using\
    \ T = long long;\n    T base, mod;\n    vector<T> hash, base_pow{1};\n    explicit\
    \ RollingHash(const string& s, T base = 1237, T mod = (1LL << 61) - 1)\n     \
    \   : base(base), mod(mod) {\n        init(s);\n    }\n    T reduce(__int128_t\
    \ x) const {\n        x %= mod;\n        return x < 0 ? x + mod : x;\n    }\n\
    \    void init(const string& s) {\n        while (base_pow.size() <= s.size())\n\
    \            base_pow.push_back(reduce(__int128_t(base_pow.back()) * base));\n\
    \        hash.assign(s.size() + 1, 0);\n        for (size_t i = 0; i < s.size();\
    \ i++)\n            hash[i + 1] = reduce(__int128_t(hash[i]) * base + (unsigned\
    \ char)s[i] - 'a' + 1);\n    }\n    T get_hash(int l, int r) const {\n       \
    \ return reduce(hash[r] - __int128_t(hash[l]) * base_pow[r - l]);\n    }\n};\n\
    // \u8907\u6570\u30B1\u30FC\u30B9\u3067\u51AA\u8868\u3092\u518D\u5229\u7528\u3059\
    \u308B\u3002\ninline RollingHash rolling_hash_cache(\"\");\nvoid init(const string&\
    \ s) {\n    rolling_hash_cache.init(s);\n}\nlong long get_hash(int l, int r) {\n\
    \    return rolling_hash_cache.get_hash(l, r);\n}\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nstruct RollingHash {\n\
    \    using T = long long;\n    T base, mod;\n    vector<T> hash, base_pow{1};\n\
    \    explicit RollingHash(const string& s, T base = 1237, T mod = (1LL << 61)\
    \ - 1)\n        : base(base), mod(mod) {\n        init(s);\n    }\n    T reduce(__int128_t\
    \ x) const {\n        x %= mod;\n        return x < 0 ? x + mod : x;\n    }\n\
    \    void init(const string& s) {\n        while (base_pow.size() <= s.size())\n\
    \            base_pow.push_back(reduce(__int128_t(base_pow.back()) * base));\n\
    \        hash.assign(s.size() + 1, 0);\n        for (size_t i = 0; i < s.size();\
    \ i++)\n            hash[i + 1] = reduce(__int128_t(hash[i]) * base + (unsigned\
    \ char)s[i] - 'a' + 1);\n    }\n    T get_hash(int l, int r) const {\n       \
    \ return reduce(hash[r] - __int128_t(hash[l]) * base_pow[r - l]);\n    }\n};\n\
    // \u8907\u6570\u30B1\u30FC\u30B9\u3067\u51AA\u8868\u3092\u518D\u5229\u7528\u3059\
    \u308B\u3002\ninline RollingHash rolling_hash_cache(\"\");\nvoid init(const string&\
    \ s) {\n    rolling_hash_cache.init(s);\n}\nlong long get_hash(int l, int r) {\n\
    \    return rolling_hash_cache.get_hash(l, r);\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/string/RollingHash.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/string/longest_common_substring_rollinghash.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/string/RollingHash.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/string/RollingHash.cpp
- /library/algorithm_library/cpp-from-py/string/RollingHash.cpp.html
title: algorithm_library/cpp-from-py/string/RollingHash.cpp
---
