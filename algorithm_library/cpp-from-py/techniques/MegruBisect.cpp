#include <bits/stdc++.h>
using namespace std;

template <class Judge>
pair<long long, long long> megru_bisect(long long ng, long long ok, Judge judge) {
    while (__int128_t(ok) - ng > 1 || __int128_t(ng) - ok > 1) {
        long long mid = (__int128_t(ok) + ng) >> 1;
        if (judge(mid))
            ok = mid;
        else
            ng = mid;
    }
    return {ng, ok};
}
