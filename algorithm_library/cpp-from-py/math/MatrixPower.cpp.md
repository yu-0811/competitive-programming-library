---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/matrix_product.cpp
    title: library-checker-submitcode/cpp-from-py/math/matrix_product.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/pow_of_matrix.cpp
    title: library-checker-submitcode/cpp-from-py/math/pow_of_matrix.cpp
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
    title: library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/MatrixPower.cpp\"\n#include\
    \ <bits/stdc++.h>\n#if defined(__x86_64__) && defined(__GNUC__)\n#include <immintrin.h>\n\
    #endif\nusing namespace std;\n\nusing Matrix = vector<vector<long long>>;\n\n\
    inline uint64_t matrix_norm_mod(long long x, long long mod) {\n    if (static_cast<unsigned\
    \ long long>(x) < static_cast<unsigned long long>(mod))\n        return static_cast<uint64_t>(x);\n\
    \    x %= mod;\n    return static_cast<uint64_t>(x < 0 ? x + mod : x);\n}\n\n\
    namespace matrix_detail {\n#if defined(__x86_64__) && defined(__GNUC__)\n// \u53F3\
    \u884C\u5217\u306E\u5404\u884C\u3092\u4E00\u5EA6\u8AAD\u307F\u3001\u5DE6\u306E\
    \ R \u884C\u306B\u4F7F\u3044\u56DE\u3059\u30021 \u884C\u306A\u3089\u30D9\u30AF\
    \u30C8\u30EB\u7A4D\u3068\u5171\u901A\u3002\ntemplate <int R, class E>\n__attribute__((target(\"\
    avx2\")))\nbool multiply_avx2(const vector<long long>* a, const vector<vector<E>>&\
    \ b, vector<long long>* c,\n                   uint64_t mod, uint64_t* __restrict__\
    \ acc) {\n    static_assert(is_same_v<E, long long> || is_same_v<E, uint32_t>);\n\
    \    int cols = b.front().size(), k = b.size();\n    // a < mod, b < 2^bits \u306A\
    \u3089 limit \u500B\u306E\u7A4D\u306E\u548C\u306F threshold \u672A\u6E80\u3002\
    \n    // threshold \u306F mod \u306E\u500D\u6570\u3067 2^63 \u4EE5\u4E0B\u3002\
    \u5404\u30D0\u30C3\u30C1\u5F8C\u306B 1 \u56DE\u5F15\u3051\u3070\u3088\u3044\u3002\
    \n    int bits = mod <= (1ULL << 30) ? 30 : 31;\n    int limit = 1 << (63 - 2\
    \ * bits);\n    uint64_t threshold = mod << (63 - bits);\n    __m256i bound =\
    \ _mm256_set1_epi64x(threshold);\n    __m256i seen = _mm256_setzero_si256();\n\
    \    uint64_t tail = 0;\n    fill_n(acc, R * cols, 0);\n    int cnt = 0;\n   \
    \ for (int i = 0; i < k; ++i) {\n        uint64_t x[R], any = 0;\n        __m256i\
    \ vx[R];\n#pragma GCC unroll 4\n        for (int t = 0; t < R; ++t) {\n      \
    \      x[t] = matrix_norm_mod(a[t][i], mod);\n            any |= x[t];\n     \
    \       vx[t] = _mm256_set1_epi64x(x[t]);\n        }\n        if (!any) continue;\n\
    \        const E* row = b[i].data();\n        int j = 0;\n        for (; j + 4\
    \ <= cols; j += 4) {\n            __m256i y;\n            if constexpr (is_signed_v<E>)\
    \ {\n                y = _mm256_loadu_si256((const __m256i*)(row + j));\n    \
    \            seen = _mm256_or_si256(seen, y);\n            } else {\n        \
    \        y = _mm256_cvtepu32_epi64(_mm_loadu_si128((const __m128i*)(row + j)));\n\
    \            }\n#pragma GCC unroll 4\n            for (int t = 0; t < R; ++t)\
    \ {\n                auto p = (__m256i*)(acc + t * cols + j);\n              \
    \  __m256i sum = _mm256_loadu_si256(p);\n                _mm256_storeu_si256(p,\
    \ _mm256_add_epi64(sum, _mm256_mul_epu32(vx[t], y)));\n            }\n       \
    \ }\n        for (; j < cols; ++j) {\n            if constexpr (is_signed_v<E>)\
    \ tail |= row[j];\n#pragma GCC unroll 4\n            for (int t = 0; t < R; ++t)\
    \ acc[t * cols + j] += x[t] * row[j];\n        }\n        if (++cnt == limit)\
    \ {\n            j = 0;\n            for (; j + 4 <= R * cols; j += 4) {\n   \
    \             auto p = (__m256i*)(acc + j);\n                // \u5DEE\u306F [-2^63,\
    \ 2^63) \u306B\u53CE\u307E\u308B\u3002\u8CA0\u306E\u5834\u5408\u3060\u3051\u623B\
    \u3059\u3002\n                __m256i d = _mm256_sub_epi64(_mm256_loadu_si256(p),\
    \ bound);\n                __m256i neg = _mm256_cmpgt_epi64(_mm256_setzero_si256(),\
    \ d);\n                _mm256_storeu_si256(p, _mm256_add_epi64(d, _mm256_and_si256(neg,\
    \ bound)));\n            }\n            for (; j < R * cols; ++j)\n          \
    \      if (acc[j] >= threshold) acc[j] -= threshold;\n            cnt = 0;\n \
    \       }\n    }\n    // \u8CA0\u6570\u3084\u4E0A\u9650\u3092\u8D85\u3048\u308B\
    \u5024\u3092\u542B\u3080\u5834\u5408\u306F\u3001\u6B63\u898F\u5316\u3059\u308B\
    \u6C4E\u7528\u7248\u3067\u8A08\u7B97\u3057\u76F4\u3059\u3002\n    if constexpr\
    \ (is_signed_v<E>) {\n        __m256i high = _mm256_set1_epi64x(-(1LL << bits));\n\
    \        if ((tail >> bits) || !_mm256_testz_si256(seen, high)) return false;\n\
    \    }\n    for (int t = 0; t < R; ++t)\n        for (int j = 0; j < cols; ++j)\
    \ c[t][j] = acc[t * cols + j] % mod;\n    return true;\n}\n#endif\n\n// \u884C\
    \u5217\u7A4D\u3067\u306F\u6B63\u898F\u5316\u3057\u305F\u53F3\u884C\u5217\u3092\
    \u4F7F\u3044\u56DE\u3059\u3002\u30D9\u30AF\u30C8\u30EB\u7A4D\u3067\u306F\u5143\
    \u306E\u884C\u3092\u76F4\u63A5\u8AAD\u3080\u3002\ntemplate <int R, class E, class\
    \ Acc>\nvoid multiply_rows(const vector<long long>* a, const vector<vector<E>>&\
    \ b,\n                   vector<long long>* c, uint64_t mod, Acc* __restrict__\
    \ acc) {\n    int cols = b.front().size(), k = b.size();\n#if defined(__x86_64__)\
    \ && defined(__GNUC__)\n    if constexpr (is_same_v<Acc, uint64_t>) {\n      \
    \  if (cols >= 4 && __builtin_cpu_supports(\"avx2\") &&\n            multiply_avx2<R>(a,\
    \ b, c, mod, acc)) return;\n    }\n#endif\n    int limit = mod <= (1ULL << 30)\
    \ ? 8 : 2;\n    Acc threshold = Acc(limit) * mod * mod;\n    fill_n(acc, R * cols,\
    \ 0);\n    int cnt = 0;\n    for (int i = 0; i < k; ++i) {\n        uint64_t x[R],\
    \ any = 0;\n#pragma GCC unroll 4\n        for (int t = 0; t < R; ++t) {\n    \
    \        x[t] = matrix_norm_mod(a[t][i], mod);\n            any |= x[t];\n   \
    \     }\n        if (!any) continue;\n        const E* row = b[i].data();\n  \
    \      for (int j = 0; j < cols; ++j) {\n            uint64_t y = row[j];\n  \
    \          if constexpr (is_signed_v<E>) y = matrix_norm_mod(row[j], mod);\n#pragma\
    \ GCC unroll 4\n            for (int t = 0; t < R; ++t) acc[t * cols + j] += Acc(x[t])\
    \ * y;\n        }\n        if (++cnt == limit) {\n            for (int j = 0;\
    \ j < R * cols; ++j)\n                acc[j] -= threshold & -Acc(acc[j] >= threshold);\n\
    \            cnt = 0;\n        }\n    }\n    for (int t = 0; t < R; ++t)\n   \
    \     for (int j = 0; j < cols; ++j) c[t][j] = acc[t * cols + j] % mod;\n}\n\n\
    template <class E, class Acc>\nvoid multiply(const Matrix& a, const Matrix& b,\
    \ Matrix& c, uint64_t mod) {\n    int rows = a.size(), k = b.size(), cols = b.front().size();\n\
    \    vector<vector<E>> normalized(k);\n    for (int i = 0; i < k; ++i) {\n   \
    \     normalized[i].resize(cols);\n        for (int j = 0; j < cols; ++j) normalized[i][j]\
    \ = matrix_norm_mod(b[i][j], mod);\n    }\n    vector<Acc> acc(4 * cols);\n  \
    \  int i = 0;\n    for (; i + 4 <= rows; i += 4)\n        multiply_rows<4>(&a[i],\
    \ normalized, &c[i], mod, acc.data());\n    for (; i < rows; ++i)\n        multiply_rows<1>(&a[i],\
    \ normalized, &c[i], mod, acc.data());\n}\n}  // namespace matrix_detail\n\nvector<long\
    \ long> vec_mul(const vector<long long>& v, const Matrix& m, long long mod) {\n\
    \    assert(v.size() == m.size() && mod > 0);\n    int n = m.empty() ? 0 : (int)m[0].size();\n\
    \    vector<long long> ans(n);\n    if (!n || mod == 1) return ans;\n    if (mod\
    \ <= (1LL << 31)) {\n        vector<uint64_t> acc(n);\n        matrix_detail::multiply_rows<1>(&v,\
    \ m, &ans, mod, acc.data());\n    } else {\n        vector<__uint128_t> acc(n);\n\
    \        matrix_detail::multiply_rows<1>(&v, m, &ans, mod, acc.data());\n    }\n\
    \    return ans;\n}\n\nMatrix mat_mul(const Matrix& a, const Matrix& b, long long\
    \ mod) {\n    assert(mod > 0);\n    int cols = b.empty() ? 0 : (int)b.front().size();\n\
    \    Matrix c(a.size(), vector<long long>(cols));\n    if (a.empty() || !cols\
    \ || mod == 1) return c;\n    for (const auto& row : a) assert(row.size() == b.size());\n\
    \    if (mod <= (1LL << 31))\n        matrix_detail::multiply<uint32_t, uint64_t>(a,\
    \ b, c, mod);\n    else\n        matrix_detail::multiply<uint64_t, __uint128_t>(a,\
    \ b, c, mod);\n    return c;\n}\n\nMatrix mat_pow(Matrix m, unsigned long long\
    \ k, long long mod) {\n    assert(mod > 0);\n    Matrix res;\n    if (!k) {\n\
    \        res.assign(m.size(), vector<long long>(m.size(), 0));\n        for (size_t\
    \ i = 0; i < m.size(); i++)\n            res[i][i] = 1 % mod;\n        return\
    \ res;\n    }\n    for (auto& row : m)\n        for (auto& x : row)\n        \
    \    x = static_cast<long long>(matrix_norm_mod(x, mod));\n    while (k) {\n \
    \       if (k & 1) res = res.empty() ? m : mat_mul(m, res, mod);\n        k >>=\
    \ 1;\n        if (k) m = mat_mul(m, m, mod);\n    }\n    return res;\n}\n"
  code: "#include <bits/stdc++.h>\n#if defined(__x86_64__) && defined(__GNUC__)\n\
    #include <immintrin.h>\n#endif\nusing namespace std;\n\nusing Matrix = vector<vector<long\
    \ long>>;\n\ninline uint64_t matrix_norm_mod(long long x, long long mod) {\n \
    \   if (static_cast<unsigned long long>(x) < static_cast<unsigned long long>(mod))\n\
    \        return static_cast<uint64_t>(x);\n    x %= mod;\n    return static_cast<uint64_t>(x\
    \ < 0 ? x + mod : x);\n}\n\nnamespace matrix_detail {\n#if defined(__x86_64__)\
    \ && defined(__GNUC__)\n// \u53F3\u884C\u5217\u306E\u5404\u884C\u3092\u4E00\u5EA6\
    \u8AAD\u307F\u3001\u5DE6\u306E R \u884C\u306B\u4F7F\u3044\u56DE\u3059\u30021 \u884C\
    \u306A\u3089\u30D9\u30AF\u30C8\u30EB\u7A4D\u3068\u5171\u901A\u3002\ntemplate <int\
    \ R, class E>\n__attribute__((target(\"avx2\")))\nbool multiply_avx2(const vector<long\
    \ long>* a, const vector<vector<E>>& b, vector<long long>* c,\n              \
    \     uint64_t mod, uint64_t* __restrict__ acc) {\n    static_assert(is_same_v<E,\
    \ long long> || is_same_v<E, uint32_t>);\n    int cols = b.front().size(), k =\
    \ b.size();\n    // a < mod, b < 2^bits \u306A\u3089 limit \u500B\u306E\u7A4D\u306E\
    \u548C\u306F threshold \u672A\u6E80\u3002\n    // threshold \u306F mod \u306E\u500D\
    \u6570\u3067 2^63 \u4EE5\u4E0B\u3002\u5404\u30D0\u30C3\u30C1\u5F8C\u306B 1 \u56DE\
    \u5F15\u3051\u3070\u3088\u3044\u3002\n    int bits = mod <= (1ULL << 30) ? 30\
    \ : 31;\n    int limit = 1 << (63 - 2 * bits);\n    uint64_t threshold = mod <<\
    \ (63 - bits);\n    __m256i bound = _mm256_set1_epi64x(threshold);\n    __m256i\
    \ seen = _mm256_setzero_si256();\n    uint64_t tail = 0;\n    fill_n(acc, R *\
    \ cols, 0);\n    int cnt = 0;\n    for (int i = 0; i < k; ++i) {\n        uint64_t\
    \ x[R], any = 0;\n        __m256i vx[R];\n#pragma GCC unroll 4\n        for (int\
    \ t = 0; t < R; ++t) {\n            x[t] = matrix_norm_mod(a[t][i], mod);\n  \
    \          any |= x[t];\n            vx[t] = _mm256_set1_epi64x(x[t]);\n     \
    \   }\n        if (!any) continue;\n        const E* row = b[i].data();\n    \
    \    int j = 0;\n        for (; j + 4 <= cols; j += 4) {\n            __m256i\
    \ y;\n            if constexpr (is_signed_v<E>) {\n                y = _mm256_loadu_si256((const\
    \ __m256i*)(row + j));\n                seen = _mm256_or_si256(seen, y);\n   \
    \         } else {\n                y = _mm256_cvtepu32_epi64(_mm_loadu_si128((const\
    \ __m128i*)(row + j)));\n            }\n#pragma GCC unroll 4\n            for\
    \ (int t = 0; t < R; ++t) {\n                auto p = (__m256i*)(acc + t * cols\
    \ + j);\n                __m256i sum = _mm256_loadu_si256(p);\n              \
    \  _mm256_storeu_si256(p, _mm256_add_epi64(sum, _mm256_mul_epu32(vx[t], y)));\n\
    \            }\n        }\n        for (; j < cols; ++j) {\n            if constexpr\
    \ (is_signed_v<E>) tail |= row[j];\n#pragma GCC unroll 4\n            for (int\
    \ t = 0; t < R; ++t) acc[t * cols + j] += x[t] * row[j];\n        }\n        if\
    \ (++cnt == limit) {\n            j = 0;\n            for (; j + 4 <= R * cols;\
    \ j += 4) {\n                auto p = (__m256i*)(acc + j);\n                //\
    \ \u5DEE\u306F [-2^63, 2^63) \u306B\u53CE\u307E\u308B\u3002\u8CA0\u306E\u5834\u5408\
    \u3060\u3051\u623B\u3059\u3002\n                __m256i d = _mm256_sub_epi64(_mm256_loadu_si256(p),\
    \ bound);\n                __m256i neg = _mm256_cmpgt_epi64(_mm256_setzero_si256(),\
    \ d);\n                _mm256_storeu_si256(p, _mm256_add_epi64(d, _mm256_and_si256(neg,\
    \ bound)));\n            }\n            for (; j < R * cols; ++j)\n          \
    \      if (acc[j] >= threshold) acc[j] -= threshold;\n            cnt = 0;\n \
    \       }\n    }\n    // \u8CA0\u6570\u3084\u4E0A\u9650\u3092\u8D85\u3048\u308B\
    \u5024\u3092\u542B\u3080\u5834\u5408\u306F\u3001\u6B63\u898F\u5316\u3059\u308B\
    \u6C4E\u7528\u7248\u3067\u8A08\u7B97\u3057\u76F4\u3059\u3002\n    if constexpr\
    \ (is_signed_v<E>) {\n        __m256i high = _mm256_set1_epi64x(-(1LL << bits));\n\
    \        if ((tail >> bits) || !_mm256_testz_si256(seen, high)) return false;\n\
    \    }\n    for (int t = 0; t < R; ++t)\n        for (int j = 0; j < cols; ++j)\
    \ c[t][j] = acc[t * cols + j] % mod;\n    return true;\n}\n#endif\n\n// \u884C\
    \u5217\u7A4D\u3067\u306F\u6B63\u898F\u5316\u3057\u305F\u53F3\u884C\u5217\u3092\
    \u4F7F\u3044\u56DE\u3059\u3002\u30D9\u30AF\u30C8\u30EB\u7A4D\u3067\u306F\u5143\
    \u306E\u884C\u3092\u76F4\u63A5\u8AAD\u3080\u3002\ntemplate <int R, class E, class\
    \ Acc>\nvoid multiply_rows(const vector<long long>* a, const vector<vector<E>>&\
    \ b,\n                   vector<long long>* c, uint64_t mod, Acc* __restrict__\
    \ acc) {\n    int cols = b.front().size(), k = b.size();\n#if defined(__x86_64__)\
    \ && defined(__GNUC__)\n    if constexpr (is_same_v<Acc, uint64_t>) {\n      \
    \  if (cols >= 4 && __builtin_cpu_supports(\"avx2\") &&\n            multiply_avx2<R>(a,\
    \ b, c, mod, acc)) return;\n    }\n#endif\n    int limit = mod <= (1ULL << 30)\
    \ ? 8 : 2;\n    Acc threshold = Acc(limit) * mod * mod;\n    fill_n(acc, R * cols,\
    \ 0);\n    int cnt = 0;\n    for (int i = 0; i < k; ++i) {\n        uint64_t x[R],\
    \ any = 0;\n#pragma GCC unroll 4\n        for (int t = 0; t < R; ++t) {\n    \
    \        x[t] = matrix_norm_mod(a[t][i], mod);\n            any |= x[t];\n   \
    \     }\n        if (!any) continue;\n        const E* row = b[i].data();\n  \
    \      for (int j = 0; j < cols; ++j) {\n            uint64_t y = row[j];\n  \
    \          if constexpr (is_signed_v<E>) y = matrix_norm_mod(row[j], mod);\n#pragma\
    \ GCC unroll 4\n            for (int t = 0; t < R; ++t) acc[t * cols + j] += Acc(x[t])\
    \ * y;\n        }\n        if (++cnt == limit) {\n            for (int j = 0;\
    \ j < R * cols; ++j)\n                acc[j] -= threshold & -Acc(acc[j] >= threshold);\n\
    \            cnt = 0;\n        }\n    }\n    for (int t = 0; t < R; ++t)\n   \
    \     for (int j = 0; j < cols; ++j) c[t][j] = acc[t * cols + j] % mod;\n}\n\n\
    template <class E, class Acc>\nvoid multiply(const Matrix& a, const Matrix& b,\
    \ Matrix& c, uint64_t mod) {\n    int rows = a.size(), k = b.size(), cols = b.front().size();\n\
    \    vector<vector<E>> normalized(k);\n    for (int i = 0; i < k; ++i) {\n   \
    \     normalized[i].resize(cols);\n        for (int j = 0; j < cols; ++j) normalized[i][j]\
    \ = matrix_norm_mod(b[i][j], mod);\n    }\n    vector<Acc> acc(4 * cols);\n  \
    \  int i = 0;\n    for (; i + 4 <= rows; i += 4)\n        multiply_rows<4>(&a[i],\
    \ normalized, &c[i], mod, acc.data());\n    for (; i < rows; ++i)\n        multiply_rows<1>(&a[i],\
    \ normalized, &c[i], mod, acc.data());\n}\n}  // namespace matrix_detail\n\nvector<long\
    \ long> vec_mul(const vector<long long>& v, const Matrix& m, long long mod) {\n\
    \    assert(v.size() == m.size() && mod > 0);\n    int n = m.empty() ? 0 : (int)m[0].size();\n\
    \    vector<long long> ans(n);\n    if (!n || mod == 1) return ans;\n    if (mod\
    \ <= (1LL << 31)) {\n        vector<uint64_t> acc(n);\n        matrix_detail::multiply_rows<1>(&v,\
    \ m, &ans, mod, acc.data());\n    } else {\n        vector<__uint128_t> acc(n);\n\
    \        matrix_detail::multiply_rows<1>(&v, m, &ans, mod, acc.data());\n    }\n\
    \    return ans;\n}\n\nMatrix mat_mul(const Matrix& a, const Matrix& b, long long\
    \ mod) {\n    assert(mod > 0);\n    int cols = b.empty() ? 0 : (int)b.front().size();\n\
    \    Matrix c(a.size(), vector<long long>(cols));\n    if (a.empty() || !cols\
    \ || mod == 1) return c;\n    for (const auto& row : a) assert(row.size() == b.size());\n\
    \    if (mod <= (1LL << 31))\n        matrix_detail::multiply<uint32_t, uint64_t>(a,\
    \ b, c, mod);\n    else\n        matrix_detail::multiply<uint64_t, __uint128_t>(a,\
    \ b, c, mod);\n    return c;\n}\n\nMatrix mat_pow(Matrix m, unsigned long long\
    \ k, long long mod) {\n    assert(mod > 0);\n    Matrix res;\n    if (!k) {\n\
    \        res.assign(m.size(), vector<long long>(m.size(), 0));\n        for (size_t\
    \ i = 0; i < m.size(); i++)\n            res[i][i] = 1 % mod;\n        return\
    \ res;\n    }\n    for (auto& row : m)\n        for (auto& x : row)\n        \
    \    x = static_cast<long long>(matrix_norm_mod(x, mod));\n    while (k) {\n \
    \       if (k & 1) res = res.empty() ? m : mat_mul(m, res, mod);\n        k >>=\
    \ 1;\n        if (k) m = mat_mul(m, m, mod);\n    }\n    return res;\n}\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/MatrixPower.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/math/pow_of_matrix.cpp
  - library-checker-submitcode/cpp-from-py/math/pow_of_matrix_vec.cpp
  - library-checker-submitcode/cpp-from-py/math/matrix_product.cpp
  timestamp: '2026-12-23 15:38:29+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/MatrixPower.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/MatrixPower.cpp
- /library/algorithm_library/cpp-from-py/math/MatrixPower.cpp.html
title: algorithm_library/cpp-from-py/math/MatrixPower.cpp
---
