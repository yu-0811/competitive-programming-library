#include "extGCD.cpp"
long long modDiv(long long p, long long q, long long mod) {
    auto x = __int128_t(p) * modinv(q, mod) % mod;
    return x < 0 ? x + mod : x;
}
long long max_leq_congruent(long long r, long long residue, long long m) {
    assert(m > 0);
    return r - ((__int128_t(r) - residue) % m + m) % m;
}
long long min_geq_congruent(long long l, long long residue, long long m) {
    assert(m > 0);
    return l + ((__int128_t(residue) - l) % m + m) % m;
}
