---
data:
  _extendedDependsOn:
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/data_structure/BIT.cpp
    title: algorithm_library/cpp-from-py/data_structure/BIT.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/Compression.cpp
    title: algorithm_library/cpp-from-py/techniques/Compression.cpp
  - icon: ':warning:'
    path: algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp
    title: algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp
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
    - https://judge.yosupo.jp/problem/static_range_inversions_query
  bundledCode: "#line 1 \"library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp\"\
    \n// problem: https://judge.yosupo.jp/problem/static_range_inversions_query\n\
    #line 1 \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\n\n\n#include\
    \ <bits/stdc++.h>\nusing namespace std;\n\n// \u3059\u3079\u3066 0-index\u3001\
    \u534A\u958B\u533A\u9593 [l, r)\u3002\nstruct RangeAddBIT {\n    int n;\n    //\
    \ b0, b1 \u3092\u96A3\u63A5\u914D\u7F6E\u3057\u3066\u540C\u3058\u6DFB\u5B57\u306E\
    \u53C2\u7167\u3092 1 \u30AD\u30E3\u30C3\u30B7\u30E5\u30E9\u30A4\u30F3\u306B\u307E\
    \u3068\u3081\u308B\u3002\n    vector<pair<long long, long long>> b;\n    explicit\
    \ RangeAddBIT(int n) : n(n), b(n) {}\n    explicit RangeAddBIT(const vector<long\
    \ long>& a) : RangeAddBIT(a.size()) {\n        for (int i = 0; i < n; i++) {\n\
    \            long long d = a[i] - (i ? a[i - 1] : 0);\n            b[i].first\
    \ -= i * d;\n            b[i].second += d;\n            int j = i | (i + 1);\n\
    \            if (j < n) {\n                b[j].first += b[i].first;\n       \
    \         b[j].second += b[i].second;\n            }\n        }\n    }\n    void\
    \ rangeadd(int l, int r, long long x) {\n        assert(0 <= l && l <= r && r\
    \ <= n);\n        long long lx = l * x, rx = r * x;\n        for (int i = l; i\
    \ < n; i |= i + 1) {\n            b[i].first -= lx;\n            b[i].second +=\
    \ x;\n        }\n        for (int i = r; i < n; i |= i + 1) {\n            b[i].first\
    \ += rx;\n            b[i].second -= x;\n        }\n    }\n    long long prefix(int\
    \ r) const {\n        long long s0 = 0, s1 = 0;\n        for (int i = r; i; i\
    \ &= i - 1) {\n            s0 += b[i - 1].first;\n            s1 += b[i - 1].second;\n\
    \        }\n        return s0 + s1 * r;\n    }\n    long long sum(int l, int r)\
    \ const { return prefix(r) - prefix(l); }\n    // \u975E\u8CA0\u5217\u3067\u7D2F\
    \u7A4D\u548C\u304C w \u4EE5\u4E0A\u306B\u306A\u308B\u6700\u521D\u306E\u6DFB\u5B57\
    \u3002\u898B\u3064\u304B\u3089\u306A\u3051\u308C\u3070 n\u3002\n    int lower_bound(long\
    \ long w) const {\n        if (w <= 0) return 0;\n        int p = 0;\n       \
    \ long long s0 = 0, s1 = 0;\n        for (int step = n ? 1 << (31 - __builtin_clz(n))\
    \ : 0; step; step >>= 1) {\n            int i = p + step;\n            if (i <=\
    \ n) {\n                long long t0 = s0 + b[i - 1].first, t1 = s1 + b[i - 1].second;\n\
    \                if (t0 + t1 * i < w) {\n                    p = i;\n        \
    \            s0 = t0;\n                    s1 = t1;\n                }\n     \
    \       }\n        }\n        return p;\n    }\n};\n\ntemplate <bool Xor> struct\
    \ Fenwick {\n    int n;\n    vector<long long> d;\n    static long long combine(long\
    \ long a, long long b) { return Xor ? a ^ b : a + b; }\n    static long long diff(long\
    \ long a, long long b) { return Xor ? a ^ b : a - b; }\n    explicit Fenwick(int\
    \ n) : n(n), d(n) {}\n    explicit Fenwick(vector<long long> a) : n(a.size()),\
    \ d(move(a)) {\n        for (int i = 0; i < n; i++) {\n            int j = i |\
    \ (i + 1);\n            if (j < n) d[j] = combine(d[j], d[i]);\n        }\n  \
    \  }\n    void add(int p, long long x) {\n        assert(0 <= p && p < n);\n \
    \       for (; p < n; p |= p + 1)\n            d[p] = combine(d[p], x);\n    }\n\
    \    long long prod0(int r) const {\n        long long x = 0;\n        for (;\
    \ r; r &= r - 1)\n            x = combine(x, d[r - 1]);\n        return x;\n \
    \   }\n    long long prod(int l, int r) const {\n        assert(0 <= l && l <=\
    \ r && r <= n);\n        return diff(prod0(r), prod0(l));\n    }\n    long long\
    \ get(int p) const { return prod(p, p + 1); }\n    void set(int p, long long x)\
    \ { add(p, diff(x, get(p))); }\n};\nusing BIT = Fenwick<false>;\nusing XorBIT\
    \ = Fenwick<true>;\n\n// MinBIT \u306F\u6E1B\u5C11\u3001MaxBIT \u306F\u5897\u52A0\
    \u306E\u307F\u3002\u4E21\u5411\u304D\u306E\u6728\u3067\u4EFB\u610F\u533A\u9593\
    \u306E\u6975\u5024\u3092\u6C42\u3081\u308B\u3002\ntemplate <bool Max> struct ExtremeBIT\
    \ {\n    static constexpr long long e = Max ? -1000000000000000000LL : 1000000000000000000LL;\n\
    \    static long long op(long long a, long long b) { return Max ? max(a, b) :\
    \ min(a, b); }\n    int n;\n    vector<long long> a, b0, b1;\n    explicit ExtremeBIT(vector<long\
    \ long> v) : n(v.size()), a(move(v)), b0(n + 1, e), b1(n + 1, e) {\n        for\
    \ (int i = 1; i <= n; i++) {\n            b0[i] = op(b0[i], a[i - 1]);\n     \
    \       int j = i + (i & -i);\n            if (j <= n) b0[j] = op(b0[j], b0[i]);\n\
    \        }\n        for (int i = n; i; i--) {\n            b1[i] = op(b1[i], a[i\
    \ - 1]);\n            int j = i & (i - 1);\n            b1[j] = op(b1[j], b1[i]);\n\
    \        }\n    }\n    void set(int p, long long x) {\n        assert(0 <= p &&\
    \ p < n && op(a[p], x) == x);\n        a[p] = x;\n        for (int i = p + 1;\
    \ i <= n && op(b0[i], x) != b0[i]; i += i & -i)\n            b0[i] = x;\n    \
    \    for (int i = p + 1; i && op(b1[i], x) != b1[i]; i &= i - 1)\n           \
    \ b1[i] = x;\n    }\n    long long get(int p) const { return a[p]; }\n    long\
    \ long prod(int l, int r) const {\n        assert(0 <= l && l <= r && r <= n);\n\
    \        if (l == r) return e;\n        long long res = e;\n        ++l;\n   \
    \     while (l + (l & -l) <= r) {\n            res = op(res, b1[l]);\n       \
    \     l += l & -l;\n        }\n        while (l < r) {\n            res = op(res,\
    \ b0[r]);\n            r &= r - 1;\n        }\n        return op(res, a[l - 1]);\n\
    \    }\n    long long prod0(int r) const { return prod(0, r); }\n};\nusing MinBIT\
    \ = ExtremeBIT<false>;\nusing MaxBIT = ExtremeBIT<true>;\n\n#line 1 \"algorithm_library/cpp-from-py/techniques/TupleSort.cpp\"\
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
    \ - 1>(a, k);\n    return a;\n}\n\n#line 2 \"algorithm_library/cpp-from-py/techniques/Compression.cpp\"\
    \n\n// \u5143\u306E\u6DFB\u5B57\u3092\u4E00\u7DD2\u306B\u4E26\u3079\u3001\u540C\
    \u3058\u5024\u306B\u306F\u540C\u3058\u9806\u4F4D\u3092\u76F4\u63A5\u66F8\u304D\
    \u623B\u3059\u3002\ntemplate <class T>\nvector<int> compression(const vector<T>&\
    \ A) {\n    vector<pair<T, int>> items;\n    items.reserve(A.size());\n    for\
    \ (int i = 0; i < (int)A.size(); ++i) items.emplace_back(A[i], i);\n    tuple_sort(items,\
    \ 1);\n    vector<int> ranks(A.size());\n    int rank = 0;\n    for (size_t i\
    \ = 0; i < items.size(); ++i) {\n        if (i && items[i - 1].first < items[i].first)\
    \ ++rank;\n        ranks[items[i].second] = rank;\n    }\n    return ranks;\n\
    }\n#line 2 \"algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp\"\nusing\
    \ namespace std;\n\n// \u5404\u30B3\u30FC\u30EB\u30D0\u30C3\u30AF\u306B\u5909\u66F4\
    \u3059\u308B\u534A\u958B\u533A\u9593\u3092\u6E21\u3059\u3002\u5DE6\u3078\u306E\
    \u8FFD\u52A0\u3068\u53F3\u304B\u3089\u306E\u524A\u9664\u306F\u9006\u9806\u306B\
    \u51E6\u7406\u3059\u308B\u3002\ntemplate <class T, class AL, class AR, class DL,\
    \ class DR, class Answer>\nauto mos_algorithm(const vector<T>& data, const vector<pair<int,\
    \ int>>& que, AL add_left,\n                   AR add_right, DL del_left, DR del_right,\
    \ Answer answer) {\n    int n = data.size(), q = que.size();\n    vector<decay_t<invoke_result_t<Answer>>>\
    \ res(q);\n    if (!q) return res;\n    int width = max(1, int(ceil(n * sqrt(1.5\
    \ / q))));\n    vector<vector<int>> buckets(n / width + 1);\n    for (int i =\
    \ 0; i < q; i++)\n        buckets[que[i].first / width].push_back(i);\n    int\
    \ L = 0, R = 0;\n    for (int b = 0; b < (int)buckets.size(); b++) {\n       \
    \ auto& ids = buckets[b];\n        sort(ids.begin(), ids.end(), [&](int i, int\
    \ j) {\n            return b % 2 ? que[i].second > que[j].second : que[i].second\
    \ < que[j].second;\n        });\n        for (int i : ids) {\n            auto\
    \ [l, r] = que[i];\n            if (L > l) add_left(l, L);\n            if (R\
    \ < r) add_right(R, r);\n            if (L < l) del_left(L, l);\n            if\
    \ (R > r) del_right(r, R);\n            L = l;\n            R = r;\n         \
    \   res[i] = answer();\n        }\n    }\n    return res;\n}\n#line 5 \"library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    vector<int> raw(N);\n    for (int i =\
    \ 0; i < N; i++) cin >> raw[i];\n    vector<pair<int, int>> que(Q);\n    for (int\
    \ i = 0; i < Q; i++) cin >> que[i].first >> que[i].second;\n\n    vector<int>\
    \ data = compression(raw);\n    int max_val = data.empty() ? -1 : *max_element(data.begin(),\
    \ data.end());\n    BIT bit(max_val + 1);\n    long long inversions = 0, size\
    \ = 0;\n\n    auto add_left = [&](int left, int right) {\n        for (int i =\
    \ right - 1; i >= left; i--) {\n            int x = data[i];\n            inversions\
    \ += bit.prod0(x);\n            bit.add(x, 1);\n            size++;\n        }\n\
    \    };\n    auto add_right = [&](int left, int right) {\n        for (int i =\
    \ left; i < right; i++) {\n            int x = data[i];\n            inversions\
    \ += size - bit.prod0(x + 1);\n            bit.add(x, 1);\n            size++;\n\
    \        }\n    };\n    auto del_left = [&](int left, int right) {\n        for\
    \ (int i = left; i < right; i++) {\n            int x = data[i];\n           \
    \ inversions -= bit.prod0(x);\n            bit.add(x, -1);\n            size--;\n\
    \        }\n    };\n    auto del_right = [&](int left, int right) {\n        for\
    \ (int i = right - 1; i >= left; i--) {\n            int x = data[i];\n      \
    \      inversions -= size - bit.prod0(x + 1);\n            bit.add(x, -1);\n \
    \           size--;\n        }\n    };\n    auto answer = [&]() { return inversions;\
    \ };\n\n    auto ans = mos_algorithm(data, que, add_left, add_right, del_left,\
    \ del_right, answer);\n    for (long long x : ans) cout << x << '\\n';\n    return\
    \ 0;\n}\n"
  code: "// problem: https://judge.yosupo.jp/problem/static_range_inversions_query\n\
    #include \"algorithm_library/cpp-from-py/data_structure/BIT.cpp\"\n#include \"\
    algorithm_library/cpp-from-py/techniques/Compression.cpp\"\n#include \"algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp\"\
    \n\nint main() {\n    ios::sync_with_stdio(false);\n    cin.tie(nullptr);\n\n\
    \    int N, Q;\n    cin >> N >> Q;\n    vector<int> raw(N);\n    for (int i =\
    \ 0; i < N; i++) cin >> raw[i];\n    vector<pair<int, int>> que(Q);\n    for (int\
    \ i = 0; i < Q; i++) cin >> que[i].first >> que[i].second;\n\n    vector<int>\
    \ data = compression(raw);\n    int max_val = data.empty() ? -1 : *max_element(data.begin(),\
    \ data.end());\n    BIT bit(max_val + 1);\n    long long inversions = 0, size\
    \ = 0;\n\n    auto add_left = [&](int left, int right) {\n        for (int i =\
    \ right - 1; i >= left; i--) {\n            int x = data[i];\n            inversions\
    \ += bit.prod0(x);\n            bit.add(x, 1);\n            size++;\n        }\n\
    \    };\n    auto add_right = [&](int left, int right) {\n        for (int i =\
    \ left; i < right; i++) {\n            int x = data[i];\n            inversions\
    \ += size - bit.prod0(x + 1);\n            bit.add(x, 1);\n            size++;\n\
    \        }\n    };\n    auto del_left = [&](int left, int right) {\n        for\
    \ (int i = left; i < right; i++) {\n            int x = data[i];\n           \
    \ inversions -= bit.prod0(x);\n            bit.add(x, -1);\n            size--;\n\
    \        }\n    };\n    auto del_right = [&](int left, int right) {\n        for\
    \ (int i = right - 1; i >= left; i--) {\n            int x = data[i];\n      \
    \      inversions -= size - bit.prod0(x + 1);\n            bit.add(x, -1);\n \
    \           size--;\n        }\n    };\n    auto answer = [&]() { return inversions;\
    \ };\n\n    auto ans = mos_algorithm(data, que, add_left, add_right, del_left,\
    \ del_right, answer);\n    for (long long x : ans) cout << x << '\\n';\n    return\
    \ 0;\n}\n"
  dependsOn:
  - algorithm_library/cpp-from-py/data_structure/BIT.cpp
  - algorithm_library/cpp-from-py/techniques/Compression.cpp
  - algorithm_library/cpp-from-py/techniques/TupleSort.cpp
  - algorithm_library/cpp-from-py/techniques/Mos_algorithm.cpp
  isVerificationFile: false
  path: library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp
  requiredBy: []
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp
layout: document
redirect_from:
- /library/library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp
- /library/library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp.html
title: library-checker-submitcode/cpp-from-py/techniques/static_range_inversions_query.cpp
---
