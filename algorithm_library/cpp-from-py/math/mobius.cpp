#include <bits/stdc++.h>
using namespace std;

template <class T> vector<T>& mobius(vector<T>& A) {
    int n = 0;
    while ((1 << n) < (int)A.size())
        n++;
    assert((int)A.size() == (1 << n));
    for (int i = 0; i < n; i++) {
        int bit = 1 << i;
        for (int start = 0; start < (1 << n); start += 2 * bit) {
            for (int i = start; i < start + bit; i++)
                A[i] -= A[i + bit];
        }
    }
    return A;
}
