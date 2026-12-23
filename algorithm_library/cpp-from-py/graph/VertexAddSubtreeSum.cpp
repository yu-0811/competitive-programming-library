#include "../data_structure/BIT.cpp"
// parents[0]=-1, parents[v]<v。浅い木は祖先を直接更新し、深い木は帰りがけ順の BIT を使う。
struct VertexAddSubtreeSum {
    vector<int> parents, size, end;
    vector<long long> sums;
    BIT bit{0};
    bool shallow;
    VertexAddSubtreeSum(const vector<int>& parents, const vector<long long>& values)
        : parents(parents), sums(values) {
        int n = parents.size();
        assert(n > 0);
        vector<int> depth(n);
        for (int v = 1; v < n; v++)
            depth[v] = depth[parents[v]] + 1;
        shallow = *max_element(depth.begin(), depth.end()) <= 2 * (32 - __builtin_clz(n));
        size.assign(n, 1);
        for (int v = n - 1; v; v--) {
            sums[parents[v]] += sums[v];
            size[parents[v]] += size[v];
        }
        if (!shallow) {
            end.assign(n, 1);
            for (int v = 1; v < n; v++) {
                int p = parents[v];
                end[v] = end[p];
                end[p] += size[v];
            }
            bit = BIT(n);
        }
    }
    void add(int v, long long x) {
        if (shallow) {
            for (; v >= 0; v = parents[v])
                sums[v] += x;
        } else
            bit.add(end[v] - 1, x);
    }
    long long subtree_sum(int v) const {
        return sums[v] + (shallow ? 0 : bit.prod(end[v] - size[v], end[v]));
    }
};
