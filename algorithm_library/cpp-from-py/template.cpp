#include <bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr ll inf = 1000000000000000000LL;
constexpr ll mod = 998244353;

string input() {
    string s;
    getline(cin, s);
    return s;
}
ll ii() { return stoll(input()); }
vector<ll> ms() {
    istringstream row(input());
    return {istream_iterator<ll>(row), istream_iterator<ll>()};
}
vector<ll> li() { return ms(); }

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    return 0;
}
