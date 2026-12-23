// problem: https://judge.yosupo.jp/problem/static_range_mode_query
#include "algorithm_library/cpp-from-py/techniques/Compression.cpp"

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    if (q == 0) return 0;

    auto comp = compression(a);
    int m = *max_element(comp.begin(), comp.end()) + 1;
    vector<int> orig(m);
    for (int i = 0; i < n; i++) orig[comp[i]] = a[i];

    int block = max(1, n / max(1, (int)sqrt((double)q)));
    int num_blocks = (n + block - 1) / block;
    vector<vector<tuple<int, int, int>>> buckets(num_blocks);
    vector<int> ans_val(q), ans_cnt(q), freq(m, 0);

    for (int qi = 0; qi < q; qi++) {
        int l, r;
        cin >> l >> r;
        int bl = l / block;
        int border = (bl + 1) * block;
        if (r <= border) {
            int best_c = 0, best_v = 0;
            for (int i = l; i < r; i++) {
                int v = comp[i];
                int c = ++freq[v];
                if (c > best_c) {
                    best_c = c;
                    best_v = v;
                }
            }
            for (int i = l; i < r; i++) freq[comp[i]] = 0;
            ans_val[qi] = orig[best_v];
            ans_cnt[qi] = best_c;
        } else {
            buckets[bl].emplace_back(r, l, qi);
        }
    }

    for (int bl = 0; bl < num_blocks; bl++) {
        auto& qs = buckets[bl];
        if (qs.empty()) continue;
        sort(qs.begin(), qs.end());
        int border = (bl + 1) * block;
        int cur_r = border;
        int best_c = 0, best_v = 0;
        for (const auto& [r, l, qi] : qs) {
            while (cur_r < r) {
                int v = comp[cur_r++];
                int c = ++freq[v];
                if (c > best_c) {
                    best_c = c;
                    best_v = v;
                }
            }
            int tmp_c = best_c, tmp_v = best_v;
            for (int i = l; i < border; i++) {
                int v = comp[i];
                int c = ++freq[v];
                if (c > tmp_c) {
                    tmp_c = c;
                    tmp_v = v;
                }
            }
            ans_val[qi] = orig[tmp_v];
            ans_cnt[qi] = tmp_c;
            for (int i = l; i < border; i++) --freq[comp[i]];
        }
        for (int i = border; i < cur_r; i++) freq[comp[i]] = 0;
    }

    for (int i = 0; i < q; i++) {
        cout << ans_val[i] << ' ' << ans_cnt[i] << '\n';
    }
    return 0;
}
