// problem: https://judge.yosupo.jp/problem/sort_points_by_argument
#include "algorithm_library/cpp-from-py/math/AngularSort.cpp"
#include "algorithm_library/cpp-from-py/techniques/CmpSort.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;
    using Point = pair<long long, long long>;
    vector<Point> lower, zeros, upper;
    for (int i = 0; i < N; i++) {
        long long x, y;
        cin >> x >> y;
        if (x == 0 && y == 0) {
            zeros.emplace_back(x, y);
        } else if (y < 0) {
            lower.emplace_back(x, y);
        } else {
            upper.emplace_back(x, y);
        }
    }
    // The library starts at angle 0; the problem uses (-pi, pi], with arg(0)=0.
    cmp_sort(lower, compare);
    cmp_sort(upper, compare);
    for (auto [x, y] : lower) cout << x << ' ' << y << '\n';
    for (auto [x, y] : zeros) cout << x << ' ' << y << '\n';
    for (auto [x, y] : upper) cout << x << ' ' << y << '\n';
    return 0;
}
