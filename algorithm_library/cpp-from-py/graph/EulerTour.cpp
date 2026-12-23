#include "../data_structure/BIT.cpp"
// 行きがけの辺を正、帰りがけの辺を負で記録する。辺番号は 1 始まり。
struct EulerTour {
    int N, m = 0, root = -1;
    vector<vector<tuple<int, long long, int>>> G;
    vector<int> _in, _out, vs, es, depth, rank, order;
    vector<long long> ws;
    static constexpr int block = 16;
    vector<int> parent_rank, pre, suf;
    vector<vector<int>> lca_tab;
    BIT fen{0};
    explicit EulerTour(int n) : N(n), G(n + 1) {}
    void add_edge(int u, int v, long long w) {
        ++m;
        G[u].emplace_back(v, w, m);
        G[v].emplace_back(u, w, m);
    }
    void build_lca() {
        // 行きがけ順の (l, r] の親のうち、最初に訪れた頂点が LCA。
        rank.assign(N + 1, 0);
        order.reserve(m + 1);
        order.assign(1, root);
        parent_rank.clear();
        parent_rank.reserve(m);
        for (int i = 1; i < (int)vs.size(); i++)
            if (es[i] > 0) {
                rank[vs[i]] = order.size();
                order.push_back(vs[i]);
                parent_rank.push_back(rank[abs(vs[i - 1])]);
            }

        // 両端はブロック内の累積最小値で処理し、完全なブロックだけを表に載せる。
        int n = parent_rank.size(), blocks = (n + block - 1) / block;
        pre.resize(n);
        suf.resize(n);
        lca_tab.clear();
        lca_tab.emplace_back(blocks);
        for (int l = 0; l < n; l += block) {
            int r = min(l + block, n);
            pre[l] = parent_rank[l];
            for (int i = l + 1; i < r; ++i) pre[i] = min(pre[i - 1], parent_rank[i]);
            suf[r - 1] = parent_rank[r - 1];
            for (int i = r - 2; i >= l; --i) suf[i] = min(suf[i + 1], parent_rank[i]);
            lca_tab[0][l / block] = suf[l];
        }
        for (int w = 1; 2 * w <= blocks; w *= 2) {
            auto& row = lca_tab.back();
            vector<int> next(row.size() - w);
            for (int i = 0; i < (int)next.size(); ++i)
                next[i] = min(row[i], row[i + w]);
            lca_tab.push_back(move(next));
        }
    }
    void build(int r, bool lca = true, bool path_sum = true) {
        root = r;
        fen = BIT(0);
        lca_tab.clear();
        vs.clear();
        ws.clear();
        es.clear();
        depth.clear();
        vs.reserve(2 * m + 1);
        ws.reserve(2 * m + 1);
        es.reserve(2 * m + 1);
        depth.reserve(2 * m + 1);
        _in.assign(N + 1, -1);
        _out = _in;
        vector<int> par(N + 1, -1), st{r};
        int d = -1;
        while (!st.empty()) {
            int v = st.back();
            st.pop_back();
            long long w = 0;
            int id = 0;
            if (v >= 0) {
                _in[v] = _out[v] = vs.size();
                ++d;
                for (auto [u, c, i] : G[v]) {
                    if (u == par[v]) {
                        w = c;
                        id = i;
                    } else {
                        par[u] = v;
                        st.push_back(~u);
                        st.push_back(u);
                    }
                }
            } else {
                int child = ~v;
                v = -par[child];
                _out[-v] = vs.size();
                --d;
                w = -ws[_in[child]];
                id = -es[_in[child]];
            }
            vs.push_back(v);
            ws.push_back(w);
            es.push_back(id);
            depth.push_back(d);
        }
        if (path_sum) fen = BIT(ws);
        if (lca) build_lca();
    }
    long long path_sum(int u) {
        if (!fen.n) fen = BIT(ws);
        return fen.prod0(_in[u] + 1);
    }
    int lca(int u, int v) {
        if (u == v) return u;
        if (lca_tab.empty()) {
            if (_in[u] > _in[v]) swap(u, v);
            if (_in[v] <= _out[u]) return u;
            build_lca();
        }
        int l = min(rank[u], rank[v]), r = max(rank[u], rank[v]) - 1;
        int a = l / block, b = r / block;
        if (a == b)
            return order[*min_element(parent_rank.begin() + l, parent_rank.begin() + r + 1)];
        int best = min(suf[l], pre[r]);
        if (a + 1 < b) {
            int k = 31 - __builtin_clz(b - a - 1);
            const auto& row = lca_tab[k];
            best = min(best, min(row[a + 1], row[b - (1 << k)]));
        }
        return order[best];
    }
    long long get_distance(int u, int v) {
        return path_sum(u) + path_sum(v) - 2 * path_sum(lca(u, v));
    }
};
