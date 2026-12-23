#ifndef CPP_FROM_PY_EXTGCD
#define CPP_FROM_PY_EXTGCD
#include <bits/stdc++.h>
using namespace std;

tuple<long long, long long, long long> extGCD(long long a, long long b) {
    if (b == 0) return {abs(a), a < 0 ? -1 : 1, 0};
    auto [g, s, t] = extGCD(b, a % b);
    long long x = t;
    long long y = s - a / b * t;
    return {g, x, y};
}

long long modinv(long long a, long long m) {
    auto [g, x, y] = extGCD(a, m);
    assert(g == 1);
    x %= m;
    if (x < 0) x += m;
    return x;
}

optional<long long> modlin(long long a, long long b, long long m) {
    auto [g, x, y] = extGCD(a, m);
    if (b % g != 0) return nullopt;
    b /= g;
    m /= g;
    long long v = __int128_t(x) * b % m;
    return v < 0 ? v + m : v;
}

pair<optional<long long>, optional<long long>> chineseRem(const vector<long long>& B,
                                                          const vector<long long>& M) {
    assert(B.size() == M.size());
    long long r = 0, m = 1;
    for (int i = 0; i < (int)B.size(); i++) {
        auto [d, p, q] = extGCD(m, M[i]);
        __int128_t diff = __int128_t(B[i]) - r;
        if (diff % d != 0) return {nullopt, nullopt};
        long long tmp = (diff / d * p) % (M[i] / d);
        r += m * tmp;
        m *= M[i] / d;
        r %= m;
        if (r < 0) r += m;
    }
    return {r, m};
}

#endif
