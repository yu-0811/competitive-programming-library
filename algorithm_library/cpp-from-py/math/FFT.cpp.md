---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/math/convolution_mod.cpp
    title: library-checker-submitcode/cpp-from-py/math/convolution_mod.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links: []
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/math/FFT.cpp\"\n#include <bits/stdc++.h>\n\
    using namespace std;\n\nstruct FFT {\n    int mod, g;\n\n    using T = long long;\n\
    \    static int bsf(unsigned x) { return __builtin_ctz(x); }\n    int rank2;\n\
    \    vector<T> root, iroot, rate2, irate2, rate3, irate3;\n    explicit FFT(int\
    \ m)\n        : mod(m), g(primitive_root_constexpr(m)), rank2(bsf(m - 1)), root(rank2\
    \ + 1),\n          iroot(rank2 + 1), rate2(rank2), irate2(rank2), rate3(rank2),\
    \ irate3(rank2) {\n        root[rank2] = modpow(g, (mod - 1) >> rank2);\n    \
    \    iroot[rank2] = modpow(root[rank2], mod - 2);\n        for (int i = rank2;\
    \ i > 0; --i) {\n            root[i - 1] = root[i] * root[i] % mod;\n        \
    \    iroot[i - 1] = iroot[i] * iroot[i] % mod;\n        }\n        for (int k\
    \ : {2, 3}) {\n            T w = 1, iw = 1;\n            for (int i = k; i <=\
    \ rank2; i++) {\n                (k == 2 ? rate2 : rate3)[i - k] = root[i] * w\
    \ % mod;\n                (k == 2 ? irate2 : irate3)[i - k] = iroot[i] * iw %\
    \ mod;\n                w = w * iroot[i] % mod;\n                iw = iw * root[i]\
    \ % mod;\n            }\n        }\n    }\n\n    long long modpow(long long a,\
    \ long long e) const {\n        long long r = 1;\n        while (e) {\n      \
    \      if (e & 1) r = r * a % mod;\n            a = a * a % mod;\n           \
    \ e >>= 1;\n        }\n        return r;\n    }\n\n    static int primitive_root_constexpr(int\
    \ m) {\n        if (m == 2) return 1;\n        if (m == 167772161) return 3;\n\
    \        if (m == 469762049) return 3;\n        if (m == 754974721) return 11;\n\
    \        if (m == 998244353) return 3;\n        vector<int> divs;\n        int\
    \ x = (m - 1) / 2;\n        divs.push_back(2);\n        while (x % 2 == 0)\n \
    \           x /= 2;\n        for (long long i = 3; i * i <= x; i += 2) {\n   \
    \         if (x % i == 0) {\n                divs.push_back((int)i);\n       \
    \         while (x % i == 0)\n                    x /= i;\n            }\n   \
    \     }\n        if (x > 1) divs.push_back(x);\n        for (int g = 2;; g++)\
    \ {\n            bool ok = true;\n            for (int d : divs) {\n         \
    \       long long r = 1, a = g, e = (m - 1) / d;\n                while (e) {\n\
    \                    if (e & 1) r = r * a % m;\n                    a = a * a\
    \ % m;\n                    e >>= 1;\n                }\n                if (r\
    \ == 1) {\n                    ok = false;\n                    break;\n     \
    \           }\n            }\n            if (ok) return g;\n        }\n    }\n\
    \n    T plus_mod(T a, T b) const { return a + b >= mod ? a + b - mod : a + b;\
    \ }\n    T minus_mod(T a, T b) const { return a < b ? a + mod - b : a - b; }\n\
    \n    // 4 \u70B9\u305A\u3064\u307E\u3068\u3081\u3066\u8A08\u7B97\u3057\u3001\u6BB5\
    \u6570\u304C\u5947\u6570\u306E\u3068\u304D\u3060\u3051 2 \u70B9\u306E\u6BB5\u3092\
    \u4F7F\u3046\u3002\n    template <bool Inv> void transform(vector<T>& a) const\
    \ {\n        int n = a.size();\n        assert(n > 0 && !(n & (n - 1)) && bsf(n)\
    \ <= rank2);\n        int h = bsf(n);\n        for (int done = 0; done < h;) {\n\
    \            int step = min(2, h - done), groups = 1 << (Inv ? h - done - step\
    \ : done),\n                p = n / groups >> step;\n            const auto& rate\
    \ = step == 1 ? (Inv ? irate2 : rate2) : (Inv ? irate3 : rate3);\n           \
    \ T w = 1;\n            for (int s = 0; s < groups; s++) {\n                T*\
    \ b = a.data() + (s * p << step);\n                if (step == 1) {\n        \
    \            for (int i = 0; i < p; i++) {\n                        T x = b[i],\
    \ y = b[i + p];\n                        if (!Inv) y = y * w % mod;\n        \
    \                b[i] = plus_mod(x, y);\n                        b[i + p] = minus_mod(x,\
    \ y);\n                        if (Inv) b[i + p] = b[i + p] * w % mod;\n     \
    \               }\n                } else {\n                    T w2 = w * w\
    \ % mod, w3 = w2 * w % mod, imag = Inv ? iroot[2] : root[2];\n               \
    \     for (int i = 0; i < p; i++) {\n                        T x = b[i], y = b[i\
    \ + p], z = b[i + 2 * p], t = b[i + 3 * p];\n                        if constexpr\
    \ (Inv) {\n                            T a0 = plus_mod(x, y), a1 = minus_mod(x,\
    \ y);\n                            T a2 = plus_mod(z, t), a3 = minus_mod(z, t)\
    \ * imag % mod;\n                            b[i] = plus_mod(a0, a2);\n      \
    \                      b[i + p] = plus_mod(a1, a3) * w % mod;\n              \
    \              b[i + 2 * p] = minus_mod(a0, a2) * w2 % mod;\n                \
    \            b[i + 3 * p] = minus_mod(a1, a3) * w3 % mod;\n                  \
    \      } else {\n                            y = y * w % mod;\n              \
    \              z = z * w2 % mod;\n                            t = t * w3 % mod;\n\
    \                            T a0 = plus_mod(x, z), a1 = minus_mod(x, z);\n  \
    \                          T a2 = plus_mod(y, t), a3 = minus_mod(y, t) * imag\
    \ % mod;\n                            b[i] = plus_mod(a0, a2);\n             \
    \               b[i + p] = minus_mod(a0, a2);\n                            b[i\
    \ + 2 * p] = plus_mod(a1, a3);\n                            b[i + 3 * p] = minus_mod(a1,\
    \ a3);\n                        }\n                    }\n                }\n\
    \                if (s + 1 < groups) w = w * rate[bsf(~s)] % mod;\n          \
    \  }\n            done += step;\n        }\n    }\n    void butterfly(vector<T>&\
    \ a) const { transform<false>(a); }\n    void butterfly_inv(vector<T>& a) const\
    \ { transform<true>(a); }\n    void ntt(vector<T>& a, bool inverse) const {\n\
    \        if (!inverse) return butterfly(a);\n        butterfly_inv(a);\n     \
    \   T inv = modpow(a.size(), mod - 2);\n        for (T& x : a)\n            x\
    \ = x * inv % mod;\n    }\n\n    vector<long long> convolution(vector<long long>\
    \ a, vector<long long> b) const {\n        int n = (int)a.size(), m = (int)b.size();\n\
    \        if (n == 0 || m == 0) return {};\n        for (auto& x : a)\n       \
    \     x = (x % mod + mod) % mod;\n        for (auto& x : b)\n            x = (x\
    \ % mod + mod) % mod;\n        if (min(n, m) <= 40) {\n            vector<long\
    \ long> res(n + m - 1);\n            for (int i = 0; i < n; i++)\n           \
    \     for (int j = 0; j < m; j++)\n                    res[i + j] = (res[i + j]\
    \ + a[i] * b[j]) % mod;\n            return res;\n        }\n        int z = 1;\n\
    \        while (z < n + m - 1)\n            z <<= 1;\n        a.resize(z);\n \
    \       b.resize(z);\n        ntt(a, false);\n        ntt(b, false);\n       \
    \ for (int i = 0; i < z; i++)\n            a[i] = a[i] * b[i] % mod;\n       \
    \ ntt(a, true);\n        a.resize(n + m - 1);\n        return a;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\nstruct FFT {\n    int mod,\
    \ g;\n\n    using T = long long;\n    static int bsf(unsigned x) { return __builtin_ctz(x);\
    \ }\n    int rank2;\n    vector<T> root, iroot, rate2, irate2, rate3, irate3;\n\
    \    explicit FFT(int m)\n        : mod(m), g(primitive_root_constexpr(m)), rank2(bsf(m\
    \ - 1)), root(rank2 + 1),\n          iroot(rank2 + 1), rate2(rank2), irate2(rank2),\
    \ rate3(rank2), irate3(rank2) {\n        root[rank2] = modpow(g, (mod - 1) >>\
    \ rank2);\n        iroot[rank2] = modpow(root[rank2], mod - 2);\n        for (int\
    \ i = rank2; i > 0; --i) {\n            root[i - 1] = root[i] * root[i] % mod;\n\
    \            iroot[i - 1] = iroot[i] * iroot[i] % mod;\n        }\n        for\
    \ (int k : {2, 3}) {\n            T w = 1, iw = 1;\n            for (int i = k;\
    \ i <= rank2; i++) {\n                (k == 2 ? rate2 : rate3)[i - k] = root[i]\
    \ * w % mod;\n                (k == 2 ? irate2 : irate3)[i - k] = iroot[i] * iw\
    \ % mod;\n                w = w * iroot[i] % mod;\n                iw = iw * root[i]\
    \ % mod;\n            }\n        }\n    }\n\n    long long modpow(long long a,\
    \ long long e) const {\n        long long r = 1;\n        while (e) {\n      \
    \      if (e & 1) r = r * a % mod;\n            a = a * a % mod;\n           \
    \ e >>= 1;\n        }\n        return r;\n    }\n\n    static int primitive_root_constexpr(int\
    \ m) {\n        if (m == 2) return 1;\n        if (m == 167772161) return 3;\n\
    \        if (m == 469762049) return 3;\n        if (m == 754974721) return 11;\n\
    \        if (m == 998244353) return 3;\n        vector<int> divs;\n        int\
    \ x = (m - 1) / 2;\n        divs.push_back(2);\n        while (x % 2 == 0)\n \
    \           x /= 2;\n        for (long long i = 3; i * i <= x; i += 2) {\n   \
    \         if (x % i == 0) {\n                divs.push_back((int)i);\n       \
    \         while (x % i == 0)\n                    x /= i;\n            }\n   \
    \     }\n        if (x > 1) divs.push_back(x);\n        for (int g = 2;; g++)\
    \ {\n            bool ok = true;\n            for (int d : divs) {\n         \
    \       long long r = 1, a = g, e = (m - 1) / d;\n                while (e) {\n\
    \                    if (e & 1) r = r * a % m;\n                    a = a * a\
    \ % m;\n                    e >>= 1;\n                }\n                if (r\
    \ == 1) {\n                    ok = false;\n                    break;\n     \
    \           }\n            }\n            if (ok) return g;\n        }\n    }\n\
    \n    T plus_mod(T a, T b) const { return a + b >= mod ? a + b - mod : a + b;\
    \ }\n    T minus_mod(T a, T b) const { return a < b ? a + mod - b : a - b; }\n\
    \n    // 4 \u70B9\u305A\u3064\u307E\u3068\u3081\u3066\u8A08\u7B97\u3057\u3001\u6BB5\
    \u6570\u304C\u5947\u6570\u306E\u3068\u304D\u3060\u3051 2 \u70B9\u306E\u6BB5\u3092\
    \u4F7F\u3046\u3002\n    template <bool Inv> void transform(vector<T>& a) const\
    \ {\n        int n = a.size();\n        assert(n > 0 && !(n & (n - 1)) && bsf(n)\
    \ <= rank2);\n        int h = bsf(n);\n        for (int done = 0; done < h;) {\n\
    \            int step = min(2, h - done), groups = 1 << (Inv ? h - done - step\
    \ : done),\n                p = n / groups >> step;\n            const auto& rate\
    \ = step == 1 ? (Inv ? irate2 : rate2) : (Inv ? irate3 : rate3);\n           \
    \ T w = 1;\n            for (int s = 0; s < groups; s++) {\n                T*\
    \ b = a.data() + (s * p << step);\n                if (step == 1) {\n        \
    \            for (int i = 0; i < p; i++) {\n                        T x = b[i],\
    \ y = b[i + p];\n                        if (!Inv) y = y * w % mod;\n        \
    \                b[i] = plus_mod(x, y);\n                        b[i + p] = minus_mod(x,\
    \ y);\n                        if (Inv) b[i + p] = b[i + p] * w % mod;\n     \
    \               }\n                } else {\n                    T w2 = w * w\
    \ % mod, w3 = w2 * w % mod, imag = Inv ? iroot[2] : root[2];\n               \
    \     for (int i = 0; i < p; i++) {\n                        T x = b[i], y = b[i\
    \ + p], z = b[i + 2 * p], t = b[i + 3 * p];\n                        if constexpr\
    \ (Inv) {\n                            T a0 = plus_mod(x, y), a1 = minus_mod(x,\
    \ y);\n                            T a2 = plus_mod(z, t), a3 = minus_mod(z, t)\
    \ * imag % mod;\n                            b[i] = plus_mod(a0, a2);\n      \
    \                      b[i + p] = plus_mod(a1, a3) * w % mod;\n              \
    \              b[i + 2 * p] = minus_mod(a0, a2) * w2 % mod;\n                \
    \            b[i + 3 * p] = minus_mod(a1, a3) * w3 % mod;\n                  \
    \      } else {\n                            y = y * w % mod;\n              \
    \              z = z * w2 % mod;\n                            t = t * w3 % mod;\n\
    \                            T a0 = plus_mod(x, z), a1 = minus_mod(x, z);\n  \
    \                          T a2 = plus_mod(y, t), a3 = minus_mod(y, t) * imag\
    \ % mod;\n                            b[i] = plus_mod(a0, a2);\n             \
    \               b[i + p] = minus_mod(a0, a2);\n                            b[i\
    \ + 2 * p] = plus_mod(a1, a3);\n                            b[i + 3 * p] = minus_mod(a1,\
    \ a3);\n                        }\n                    }\n                }\n\
    \                if (s + 1 < groups) w = w * rate[bsf(~s)] % mod;\n          \
    \  }\n            done += step;\n        }\n    }\n    void butterfly(vector<T>&\
    \ a) const { transform<false>(a); }\n    void butterfly_inv(vector<T>& a) const\
    \ { transform<true>(a); }\n    void ntt(vector<T>& a, bool inverse) const {\n\
    \        if (!inverse) return butterfly(a);\n        butterfly_inv(a);\n     \
    \   T inv = modpow(a.size(), mod - 2);\n        for (T& x : a)\n            x\
    \ = x * inv % mod;\n    }\n\n    vector<long long> convolution(vector<long long>\
    \ a, vector<long long> b) const {\n        int n = (int)a.size(), m = (int)b.size();\n\
    \        if (n == 0 || m == 0) return {};\n        for (auto& x : a)\n       \
    \     x = (x % mod + mod) % mod;\n        for (auto& x : b)\n            x = (x\
    \ % mod + mod) % mod;\n        if (min(n, m) <= 40) {\n            vector<long\
    \ long> res(n + m - 1);\n            for (int i = 0; i < n; i++)\n           \
    \     for (int j = 0; j < m; j++)\n                    res[i + j] = (res[i + j]\
    \ + a[i] * b[j]) % mod;\n            return res;\n        }\n        int z = 1;\n\
    \        while (z < n + m - 1)\n            z <<= 1;\n        a.resize(z);\n \
    \       b.resize(z);\n        ntt(a, false);\n        ntt(b, false);\n       \
    \ for (int i = 0; i < z; i++)\n            a[i] = a[i] * b[i] % mod;\n       \
    \ ntt(a, true);\n        a.resize(n + m - 1);\n        return a;\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/math/FFT.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/math/convolution_mod.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/math/FFT.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/math/FFT.cpp
- /library/algorithm_library/cpp-from-py/math/FFT.cpp.html
title: algorithm_library/cpp-from-py/math/FFT.cpp
---
