#include <bits/stdc++.h>
using namespace std;

bool is_prime(long long n) {
    if (n < 2 || n % 2 == 0) return n == 2;
    for (long long i = 3; i <= n / i; i += 2)
        if (n % i == 0) return false;
    return true;
}
// 64 ビット整数の決定的 Miller–Rabin 素数判定。
bool is_prime64(uint64_t n) {
    if (n < 2) return false;
    for (int p : {2, 3, 5, 7})
        if (n % p == 0) return n == uint64_t(p);
    int r = __builtin_ctzll(n - 1);
    auto mul = [n](uint64_t a, uint64_t b) { return uint64_t(__uint128_t(a) * b % n); };
    for (uint64_t a : {2, 325, 9375, 28178, 450775, 9780504, 1795265022}) {
        a %= n;
        if (!a) continue;
        uint64_t x = 1;
        for (uint64_t k = (n - 1) >> r; k; k >>= 1) {
            if (k & 1) x = mul(x, a);
            a = mul(a, a);
        }
        if (x == 1) continue;
        for (int i = 1; i < r && x != n - 1; i++)
            x = mul(x, x);
        if (x != n - 1) return false;
    }
    return true;
}
vector<int> init_factorization(int n) {
    vector<int> d(n + 1);
    iota(d.begin(), d.end(), 0);
    for (int p = 2; 1LL * p * p <= n; ++p)
        if (d[p] == p)
            for (int j = p * p; j <= n; j += p)
                if (d[j] == j) d[j] = p;
    return d;
}
inline vector<int> D;
map<int, int> factorization(int x, const vector<int>& d = D) {
    assert(x >= 1 && x < (int)d.size());
    map<int, int> res;
    while (x > 1) {
        ++res[d[x]];
        x /= d[x];
    }
    return res;
}
pair<vector<int>, vector<bool>> eratosthenes(int n) {
    vector<bool> flag(n + 1, true);
    flag[0] = false;
    if (n) flag[1] = false;
    vector<int> primes;
    for (int i = 2; i <= n; i++)
        if (flag[i]) {
            primes.push_back(i);
            for (long long j = 1LL * i * i; j <= n; j += i)
                flag[j] = false;
        }
    return {move(primes), move(flag)};
}
// 奇数だけをブロック単位で篩にかける。
vector<int> res_primeList(int m) {
    if (m < 2) return {};
    auto small = eratosthenes(int(sqrt(m))).first;
    vector<int> res{2};
    constexpr int width = 1 << 18;
    int end = m / 2 + m % 2;
    for (int lo = 1; lo < end; lo += width) {
        int n = min(end - lo, width);
        vector<char> flag(n, true);
        for (int p : small)
            if (p > 2) {
                int j = p * p / 2 - lo;
                if (j >= n) break;
                if (j < 0) j = (j % p + p) % p;
                for (; j < n; j += p)
                    flag[j] = false;
            }
        for (int i = 0; i < n; i++)
            if (flag[i]) res.push_back(2 * (lo + i) + 1);
    }
    return res;
}
