#include <bits/stdc++.h>
using namespace std;

// 線形篩。min_factor は最小素因数、mebius はメビウス関数。
struct PIE {
    int MAX;
    vector<bool> isprime;
    vector<int> mebius, min_factor;
    explicit PIE(int n) : MAX(n), isprime(n + 1), mebius(n + 1), min_factor(n + 1) {
        if (n) min_factor[1] = mebius[1] = 1;
        vector<int> primes;
        for (int i = 2; i <= n; i++) {
            if (!min_factor[i]) {
                isprime[i] = true;
                min_factor[i] = i;
                mebius[i] = -1;
                primes.push_back(i);
            }
            for (int p : primes) {
                if (1LL * i * p > n) break;
                min_factor[i * p] = p;
                if (p == min_factor[i]) break;
                mebius[i * p] = -mebius[i];
            }
        }
    }
    vector<pair<int, int>> prime_factors(int n) const {
        vector<pair<int, int>> res;
        while (n > 1) {
            int p = min_factor[n], e = 0;
            while (min_factor[n] == p) {
                ++e;
                n /= p;
            }
            res.emplace_back(p, e);
        }
        return res;
    }
    vector<int> divisors(int n) const {
        vector<int> res{1};
        for (auto [p, e] : prime_factors(n)) {
            int m = res.size() * e;
            for (int i = 0; i < m; i++)
                res.push_back(res[i] * p);
        }
        return res;
    }
};
