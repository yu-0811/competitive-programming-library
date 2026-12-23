---
data:
  _extendedDependsOn: []
  _extendedRequiredBy:
  - icon: ':warning:'
    path: library-checker-submitcode/cpp-from-py/data_structure/range_chmin_chmax_add_range_sum.cpp
    title: library-checker-submitcode/cpp-from-py/data_structure/range_chmin_chmax_add_range_sum.cpp
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: cpp
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://judge.yosupo.jp/submission/426477
  bundledCode: "#line 1 \"algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp\"\
    \n#include <bits/stdc++.h>\nusing namespace std;\n\n// \u53C2\u8003 https://judge.yosupo.jp/submission/426477\
    \ (YuuuT)\n// 0-index\u3001\u534A\u958B\u533A\u9593 [l,r)\u3002\u8981\u7D20\u306F\
    \ (-inf,inf)\u3001\u548C\u3068\u9045\u5EF6\u52A0\u7B97\u306F\u7B26\u53F7\u4ED8\
    \u304D64\u30D3\u30C3\u30C8\u3002\n// eager=false \u3067\u306F\u548C\u3092\u5FC5\
    \u8981\u306A\u6642\u70B9\u3067\u5FA9\u5143\u3059\u308B\u3002true \u3067\u306F\u66F4\
    \u65B0\u6642\u306B\u5FA9\u5143\u3057\u3001all_sum \u306F O(1)\u3002\nclass SegtreeBeats\
    \ {\n    using T = long long;\n    enum Update { Chmin, Chmax, Add, Assign };\n\
    \    enum Query { Sum, Min, Max };\n    static constexpr int block = 16;\n\n \
    \   // nlo>0 \u306F\u7B2C2\u6975\u5024\u307E\u3067\u78BA\u5B9A\u3001-1 \u306F\u548C\
    \u307E\u3067\u78BA\u5B9A\u30010 \u306F\u4E21\u7AEF\u306E\u5024\u57DF\u3060\u3051\
    \u78BA\u5B9A\u3002\n    // split!=0 \u306F\u524D\u534A\u3068\u5F8C\u534A\u304C\
    \u305D\u308C\u305E\u308C\u5B9A\u6570\u3002\u7B26\u53F7\u3067\u5927\u5C0F\u306E\
    \u9806\u3092\u533A\u5225\u3059\u308B\u3002\n    struct Node {\n        T lo, hi,\
    \ lo2, hi2, total, add;\n        int nlo, nhi, split;\n        bool clip;\n\n\
    \        void flat(T x, int len) {\n            lo = hi = x;\n            lo2\
    \ = LLONG_MAX;\n            hi2 = LLONG_MIN;\n            nlo = nhi = len;\n \
    \           total = x * len;\n            split = 0;\n            add = 0;\n \
    \           clip = false;\n        }\n        void pair_values(T a, T b, int count,\
    \ int len) {\n            lo = hi2 = a;\n            hi = lo2 = b;\n         \
    \   nlo = count;\n            nhi = len - count;\n            total = a * nlo\
    \ + b * nhi;\n            clip = true;\n        }\n        void runs(T a, T b,\
    \ int k, int len) {\n            if (k <= 0 || a == b) return flat(b, len);\n\
    \            if (k >= len) return flat(a, len);\n            if (a < b)\n    \
    \            pair_values(a, b, k, len);\n            else\n                pair_values(b,\
    \ a, len - k, len);\n            split = a < b ? k : -k;\n            add = 0;\n\
    \            clip = false;\n        }\n        T first() const { return split\
    \ > 0 ? lo : hi; }\n        T last() const { return split > 0 ? hi : lo; }\n \
    \       T value(T raw, int offset) const {\n            if (split) return offset\
    \ < abs(split) ? first() : last();\n            return clamp(raw + add, lo, hi);\n\
    \        }\n        void shift(T x, int len) {\n            if (lo == hi) return\
    \ flat(lo + x, len);\n            lo += x;\n            hi += x;\n           \
    \ if (nlo) total += x * len;\n            if (nlo > 0) {\n                lo2\
    \ += x;\n                hi2 += x;\n            }\n            if (!split) add\
    \ += x;\n        }\n        void cap(T x, int len) {\n            if (hi <= x)\
    \ return;\n            if (x <= lo) return flat(x, len);\n            if (nlo\
    \ > 0 && x > hi2) {\n                total += (x - hi) * nhi;\n              \
    \  if (lo2 == hi) lo2 = x;\n            } else if (nlo > 0 && x <= lo2)\n    \
    \            return pair_values(lo, x, nlo, len);\n            else\n        \
    \        nlo = 0;\n            hi = x;\n            clip = true;\n        }\n\
    \        void floor_at(T x, int len) {\n            if (x <= lo) return;\n   \
    \         if (x >= hi) return flat(x, len);\n            if (nlo > 0 && x < lo2)\
    \ {\n                total += (x - lo) * nlo;\n                if (hi2 == lo)\
    \ hi2 = x;\n            } else if (nlo > 0 && x >= hi2)\n                return\
    \ pair_values(x, hi, len - nhi, len);\n            else\n                nlo =\
    \ 0;\n            lo = x;\n            clip = true;\n        }\n        // \u66F4\
    \u65B0\u306E\u5883\u754C\u3067\u306F\u96C6\u7D04\u3092\u7701\u304D\u3001\u9045\
    \u5EF6\u5199\u50CF\u3060\u3051\u3092\u5408\u6210\u3059\u308B\u3002\n        void\
    \ inherit(const Node& p, int offset, int len, bool updating) {\n            if\
    \ (p.lo == p.hi) return flat(p.lo, len);\n            if (p.split) return runs(p.first(),\
    \ p.last(), abs(p.split) - offset, len);\n            if (updating && p.clip &&\
    \ !split) {\n                lo = clamp(lo + p.add, p.lo, p.hi);\n           \
    \     hi = clamp(hi + p.add, p.lo, p.hi);\n                if (lo == hi) return\
    \ flat(lo, len);\n                add += p.add;\n                clip = true;\n\
    \                nlo = 0;\n                return;\n            }\n          \
    \  if (p.add) shift(p.add, len);\n            if (p.clip) {\n                if\
    \ (nlo > 0 && hi2 <= p.lo) {\n                    floor_at(p.lo, len);\n     \
    \               cap(p.hi, len);\n                } else {\n                  \
    \  cap(p.hi, len);\n                    floor_at(p.lo, len);\n               \
    \ }\n            }\n        }\n        void join(const Node& a, const Node& b,\
    \ int len, bool full) {\n            lo = min(a.lo, b.lo);\n            hi = max(a.hi,\
    \ b.hi);\n            if (lo == hi) return flat(lo, len);\n            add = 0;\n\
    \            clip = false;\n            split = 0;\n            nlo = 0;\n   \
    \         if (!a.nlo || !b.nlo) return;\n            total = a.total + b.total;\n\
    \            if (!full || a.nlo < 0 || b.nlo < 0) {\n                nlo = -1;\n\
    \                return;\n            }\n            nlo = (lo == a.lo ? a.nlo\
    \ : 0) + (lo == b.lo ? b.nlo : 0);\n            nhi = (hi == a.hi ? a.nhi : 0)\
    \ + (hi == b.hi ? b.nhi : 0);\n            lo2 = min(lo == a.lo ? a.lo2 : a.lo,\
    \ lo == b.lo ? b.lo2 : b.lo);\n            hi2 = max(hi == a.hi ? a.hi2 : a.hi,\
    \ hi == b.hi ? b.hi2 : b.hi);\n        }\n    };\n\n    struct Tree {\n      \
    \  vector<T> raw;\n        vector<Node> d;\n        // \u884C\u304D\u304C\u3051\
    \u9806\u306B\u8A70\u3081\u308B\u3002\u5DE6\u90E8\u5206\u6728\u306F\u5E38\u306B\
    \u5B8C\u5168\u4E8C\u5206\u6728\u3067 2*m/block-1 \u7BC0\u70B9\u3002\n        static\
    \ int left_size(int len) { return 1 << (31 - __builtin_clz(len - 1)); }\n    \
    \    static int right(int k, int m) { return k + 2 * (m / block); }\n        void\
    \ init(vector<T> a) {\n            raw = move(a);\n            d.resize(2 * ((raw.size()\
    \ + block - 1) / block));\n            if (!raw.empty()) build(0, 0, raw.size());\n\
    \        }\n        void build(int k, int start, int len) {\n            if (len\
    \ <= block) {\n                auto it = raw.begin() + start;\n              \
    \  auto [lo, hi] = minmax_element(it, it + len);\n                d[k].lo = *lo;\n\
    \                d[k].hi = *hi;\n                finish(d[k], start, len);\n \
    \               return;\n            }\n            int m = left_size(len), j\
    \ = right(k, m);\n            build(k + 1, start, m);\n            build(j, start\
    \ + m, len - m);\n            d[k].join(d[k + 1], d[j], len, true);\n        }\n\
    \        void finish(Node& p, int start, int len) {\n            if (p.lo == p.hi)\
    \ return p.flat(p.lo, len);\n            T total = 0, a = LLONG_MAX, b = LLONG_MIN;\n\
    \            int na = 0, nb = 0;\n            for (int i = 0; i < len; i++) {\n\
    \                T x = clamp(raw[start + i] + p.add, p.lo, p.hi);\n          \
    \      total += x;\n                if (x == p.lo)\n                    ++na;\n\
    \                else\n                    a = min(a, x);\n                if\
    \ (x == p.hi)\n                    ++nb;\n                else\n             \
    \       b = max(b, x);\n            }\n            p.total = total;\n        \
    \    p.lo2 = a;\n            p.hi2 = b;\n            p.nlo = na;\n           \
    \ p.nhi = nb;\n        }\n        void push(int k, int m, int len, bool updating)\
    \ {\n            Node& p = d[k];\n            if (!p.clip && !p.add && !p.split\
    \ && p.lo != p.hi) return;\n            d[k + 1].inherit(p, 0, m, updating);\n\
    \            d[right(k, m)].inherit(p, m, len - m, updating);\n            p.add\
    \ = 0;\n            p.clip = false;\n            p.split = 0;\n        }\n   \
    \     void repair(int k, int start, int len) {\n            if (d[k].nlo > 0)\
    \ return;\n            if (len <= block) return finish(d[k], start, len);\n  \
    \          int m = left_size(len), j = right(k, m);\n            push(k, m, len,\
    \ false);\n            repair(k + 1, start, m);\n            repair(j, start +\
    \ m, len - m);\n            d[k].join(d[k + 1], d[j], len, true);\n        }\n\
    \        void ensure_sum() {\n            if (!d.empty() && !d[0].nlo) repair(0,\
    \ 0, raw.size());\n        }\n\n        template <Update op> static T map_value(T\
    \ v, T x) {\n            if constexpr (op == Chmin) return min(v, x);\n      \
    \      if constexpr (op == Chmax) return max(v, x);\n            if constexpr\
    \ (op == Add) return v + x;\n            return x;\n        }\n        template\
    \ <Update op> void edit(Node& p, int start, int len, int l, int r, T x) {\n  \
    \          T lo = LLONG_MAX, hi = LLONG_MIN, sum = 0;\n            for (int i\
    \ = 0; i < len; i++) {\n                T v = p.value(raw[start + i], i);\n  \
    \              if (l <= i && i < r) v = map_value<op>(v, x);\n               \
    \ raw[start + i] = v;\n                lo = min(lo, v);\n                hi =\
    \ max(hi, v);\n                sum += v;\n            }\n            if (lo ==\
    \ hi) return p.flat(lo, len);\n            p.lo = lo;\n            p.hi = hi;\n\
    \            p.total = sum;\n            p.nlo = -1;\n            p.add = 0;\n\
    \            p.clip = false;\n            p.split = 0;\n        }\n        template\
    \ <Update op> void update(int k, int start, int len, int l, int r, T x) {\n  \
    \          Node& p = d[k];\n            if ((op == Chmin && p.hi <= x) || (op\
    \ == Chmax && p.lo >= x)) return;\n            if (!l && r == len) {\n       \
    \         if constexpr (op == Chmin) return p.cap(x, len);\n                if\
    \ constexpr (op == Chmax) return p.floor_at(x, len);\n                if constexpr\
    \ (op == Add) return p.shift(x, len);\n                return p.flat(x, len);\n\
    \            }\n            if (p.lo == p.hi) {\n                T y = map_value<op>(p.lo,\
    \ x);\n                if (!l) return p.runs(y, p.lo, r, len);\n             \
    \   if (r == len) return p.runs(p.lo, y, l, len);\n            }\n           \
    \ if (len <= block) return edit<op>(p, start, len, l, r, x);\n            int\
    \ m = left_size(len), j = right(k, m);\n            push(k, m, len, true);\n \
    \           if (l < m) update<op>(k + 1, start, m, l, min(m, r), x);\n       \
    \     if (r > m) update<op>(j, start + m, len - m, max(0, l - m), r - m, x);\n\
    \            p.join(d[k + 1], d[j], len, false);\n        }\n        template\
    \ <Update op> bool change(int l, int r, T x) {\n            if (l == r || (op\
    \ == Chmin && d[0].hi <= x) || (op == Chmax && d[0].lo >= x))\n              \
    \  return false;\n            update<op>(0, 0, raw.size(), l, r, x);\n       \
    \     return l != 0 || r != (int)raw.size();\n        }\n        template <Query\
    \ q> static T combine(T a, T b) {\n            if constexpr (q == Sum) return\
    \ a + b;\n            if constexpr (q == Min) return min(a, b);\n            return\
    \ max(a, b);\n        }\n        template <Query q> static T repeat(T x, int len)\
    \ { return q == Sum ? x * len : x; }\n        template <Query q> T read(int k,\
    \ int start, int len, int l, int r) {\n            Node& p = d[k];\n         \
    \   if (!l && r == len) {\n                if constexpr (q == Min) return p.lo;\n\
    \                if constexpr (q == Max) return p.hi;\n                if (!p.nlo)\
    \ repair(k, start, len);\n                return p.total;\n            }\n   \
    \         if (p.lo == p.hi) return repeat<q>(p.lo, r - l);\n            if (p.split)\
    \ {\n                int cut = abs(p.split);\n                if (r <= cut) return\
    \ repeat<q>(p.first(), r - l);\n                if (l >= cut) return repeat<q>(p.last(),\
    \ r - l);\n                return combine<q>(repeat<q>(p.first(), cut - l), repeat<q>(p.last(),\
    \ r - cut));\n            }\n            if (len <= block) {\n               \
    \ T ans = clamp(raw[start + l] + p.add, p.lo, p.hi);\n                for (int\
    \ i = l + 1; i < r; i++)\n                    ans = combine<q>(ans, clamp(raw[start\
    \ + i] + p.add, p.lo, p.hi));\n                return ans;\n            }\n  \
    \          int m = left_size(len), j = right(k, m);\n            if (p.clip) push(k,\
    \ m, len, false);\n            T ans;\n            if (r <= m)\n             \
    \   ans = read<q>(k + 1, start, m, l, r);\n            else if (l >= m)\n    \
    \            ans = read<q>(j, start + m, len - m, l - m, r - m);\n           \
    \ else\n                ans = combine<q>(read<q>(k + 1, start, m, l, m),\n   \
    \                              read<q>(j, start + m, len - m, 0, r - m));\n  \
    \          return ans + repeat<q>(p.add, r - l);\n        }\n        template\
    \ <Query q> T query(int l, int r) { return read<q>(0, 0, raw.size(), l, r); }\n\
    \        void collect(int k, int start, int len, vector<T>& out) {\n         \
    \   Node& p = d[k];\n            if (p.lo == p.hi) {\n                fill_n(out.begin()\
    \ + start, len, p.lo);\n                return;\n            }\n            if\
    \ (len <= block || p.split) {\n                for (int i = 0; i < len; i++)\n\
    \                    out[start + i] = p.value(raw[start + i], i);\n          \
    \      return;\n            }\n            int m = left_size(len);\n         \
    \   push(k, m, len, false);\n            collect(k + 1, start, m, out);\n    \
    \        collect(right(k, m), start + m, len - m, out);\n        }\n        vector<T>\
    \ values() {\n            vector<T> out(raw.size());\n            if (!out.empty())\
    \ collect(0, 0, raw.size(), out);\n            return out;\n        }\n    };\n\
    \    Tree low, high;\n    vector<int> rank;\n    int debt = 0, limit = 0;\n  \
    \  void reunite() {\n        auto a = values();\n        rank.clear();\n     \
    \   high = Tree{};\n        low = Tree{};\n        low.init(move(a));\n    }\n\
    \    template <Update op> void change(int l, int r, T x) {\n        assert(0 <=\
    \ l && l <= r && r <= n);\n        if (l == r || (op == Add && !x)) return;\n\
    \        if (rank.empty())\n            low.change<op>(l, r, x);\n        else\
    \ {\n            int a = rank[l], b = rank[r];\n            bool u = low.change<op>(a,\
    \ b, x), v = high.change<op>(l - a, r - b, x);\n            if (u && v)\n    \
    \            ++debt;\n            else if (u != v && debt)\n                --debt;\n\
    \            if (eager && debt >= limit) reunite();\n        }\n        if (eager)\
    \ {\n            low.ensure_sum();\n            high.ensure_sum();\n        }\n\
    \    }\n    template <Query q> T query(int l, int r) {\n        assert(0 <= l\
    \ && l <= r && r <= n);\n        if (l == r) return q == Sum ? 0 : q == Min ?\
    \ inf : -inf;\n        if (q == Sum && !rank.empty() && debt >= limit) reunite();\n\
    \        if (rank.empty()) return low.query<q>(l, r);\n        int a = rank[l],\
    \ b = rank[r];\n        if (a == b) return high.query<q>(l - a, r - b);\n    \
    \    T x = low.query<q>(a, b);\n        if (b - a == r - l) return x;\n      \
    \  return Tree::combine<q>(x, high.query<q>(l - a, r - b));\n    }\n\npublic:\n\
    \    int n;\n    T inf;\n    bool eager;\n    explicit SegtreeBeats(vector<T>\
    \ a, T inf = 1LL << 62, bool eager = false)\n        : n(a.size()), inf(inf),\
    \ eager(eager) {\n        // \u5B89\u5B9A\u5206\u5272\u3067\u540C\u5024\u533A\u9593\
    \u6570\u304C\u534A\u6E1B\u3059\u308B\u304B\u30012 \u7FA4\u306E\u9593\u9694\u304C\
    \u4E21\u7FA4\u306E\u5E45\u306E\u548C\u3088\u308A\u5927\u304D\u3044\u3068\u304D\
    \u306B\u5206\u5272\u3002\n        if (n >= 2) {\n            auto [mn, mx] = minmax_element(a.begin(),\
    \ a.end());\n            T pivot = *mn + (__int128_t(*mx) - *mn) / 2;\n      \
    \      T last[2] = {inf, inf}, lmax = *mn, hmin = *mx;\n            int runs =\
    \ 0, projected = 0;\n            for (int i = 0; i < n; i++) {\n             \
    \   int side = a[i] > pivot;\n                if (side)\n                    hmin\
    \ = min(hmin, a[i]);\n                else\n                    lmax = max(lmax,\
    \ a[i]);\n                runs += i == 0 || a[i] != a[i - 1];\n              \
    \  projected += a[i] != last[side];\n                last[side] = a[i];\n    \
    \        }\n            if (2 * projected <= runs ||\n                (runs >\
    \ 2 &&\n                 __int128_t(hmin) - lmax > (__int128_t(lmax) - *mn) +\
    \ (__int128_t(*mx) - hmin))) {\n                vector<T> b, c;\n            \
    \    rank.resize(n + 1);\n                for (int i = 0; i < n; i++) {\n    \
    \                (a[i] <= pivot ? b : c).push_back(a[i]);\n                  \
    \  rank[i + 1] = b.size();\n                }\n                limit = n / (32\
    \ - __builtin_clz(n)) + 1;\n                low.init(move(b));\n             \
    \   high.init(move(c));\n                return;\n            }\n        }\n \
    \       low.init(move(a));\n    }\n    void range_chmin(int l, int r, T x) { change<Chmin>(l,\
    \ r, x); }\n    void range_chmax(int l, int r, T x) { change<Chmax>(l, r, x);\
    \ }\n    void range_add(int l, int r, T x) { change<Add>(l, r, x); }\n    void\
    \ range_update(int l, int r, T x) { change<Assign>(l, r, x); }\n    T range_sum(int\
    \ l, int r) { return query<Sum>(l, r); }\n    T range_min(int l, int r) { return\
    \ query<Min>(l, r); }\n    T range_max(int l, int r) { return query<Max>(l, r);\
    \ }\n    void set(int i, T x) { range_update(i, i + 1, x); }\n    T get(int i)\
    \ { return range_min(i, i + 1); }\n    T all_sum() { return range_sum(0, n); }\n\
    \    T all_min() { return range_min(0, n); }\n    T all_max() { return range_max(0,\
    \ n); }\n    vector<T> values() {\n        auto a = low.values();\n        if\
    \ (rank.empty()) return a;\n        auto b = high.values();\n        vector<T>\
    \ out(n);\n        for (int i = 0; i < n; i++) {\n            int k = rank[i];\n\
    \            out[i] = rank[i + 1] != k ? a[k] : b[i - k];\n        }\n       \
    \ return out;\n    }\n};\n"
  code: "#include <bits/stdc++.h>\nusing namespace std;\n\n// \u53C2\u8003 https://judge.yosupo.jp/submission/426477\
    \ (YuuuT)\n// 0-index\u3001\u534A\u958B\u533A\u9593 [l,r)\u3002\u8981\u7D20\u306F\
    \ (-inf,inf)\u3001\u548C\u3068\u9045\u5EF6\u52A0\u7B97\u306F\u7B26\u53F7\u4ED8\
    \u304D64\u30D3\u30C3\u30C8\u3002\n// eager=false \u3067\u306F\u548C\u3092\u5FC5\
    \u8981\u306A\u6642\u70B9\u3067\u5FA9\u5143\u3059\u308B\u3002true \u3067\u306F\u66F4\
    \u65B0\u6642\u306B\u5FA9\u5143\u3057\u3001all_sum \u306F O(1)\u3002\nclass SegtreeBeats\
    \ {\n    using T = long long;\n    enum Update { Chmin, Chmax, Add, Assign };\n\
    \    enum Query { Sum, Min, Max };\n    static constexpr int block = 16;\n\n \
    \   // nlo>0 \u306F\u7B2C2\u6975\u5024\u307E\u3067\u78BA\u5B9A\u3001-1 \u306F\u548C\
    \u307E\u3067\u78BA\u5B9A\u30010 \u306F\u4E21\u7AEF\u306E\u5024\u57DF\u3060\u3051\
    \u78BA\u5B9A\u3002\n    // split!=0 \u306F\u524D\u534A\u3068\u5F8C\u534A\u304C\
    \u305D\u308C\u305E\u308C\u5B9A\u6570\u3002\u7B26\u53F7\u3067\u5927\u5C0F\u306E\
    \u9806\u3092\u533A\u5225\u3059\u308B\u3002\n    struct Node {\n        T lo, hi,\
    \ lo2, hi2, total, add;\n        int nlo, nhi, split;\n        bool clip;\n\n\
    \        void flat(T x, int len) {\n            lo = hi = x;\n            lo2\
    \ = LLONG_MAX;\n            hi2 = LLONG_MIN;\n            nlo = nhi = len;\n \
    \           total = x * len;\n            split = 0;\n            add = 0;\n \
    \           clip = false;\n        }\n        void pair_values(T a, T b, int count,\
    \ int len) {\n            lo = hi2 = a;\n            hi = lo2 = b;\n         \
    \   nlo = count;\n            nhi = len - count;\n            total = a * nlo\
    \ + b * nhi;\n            clip = true;\n        }\n        void runs(T a, T b,\
    \ int k, int len) {\n            if (k <= 0 || a == b) return flat(b, len);\n\
    \            if (k >= len) return flat(a, len);\n            if (a < b)\n    \
    \            pair_values(a, b, k, len);\n            else\n                pair_values(b,\
    \ a, len - k, len);\n            split = a < b ? k : -k;\n            add = 0;\n\
    \            clip = false;\n        }\n        T first() const { return split\
    \ > 0 ? lo : hi; }\n        T last() const { return split > 0 ? hi : lo; }\n \
    \       T value(T raw, int offset) const {\n            if (split) return offset\
    \ < abs(split) ? first() : last();\n            return clamp(raw + add, lo, hi);\n\
    \        }\n        void shift(T x, int len) {\n            if (lo == hi) return\
    \ flat(lo + x, len);\n            lo += x;\n            hi += x;\n           \
    \ if (nlo) total += x * len;\n            if (nlo > 0) {\n                lo2\
    \ += x;\n                hi2 += x;\n            }\n            if (!split) add\
    \ += x;\n        }\n        void cap(T x, int len) {\n            if (hi <= x)\
    \ return;\n            if (x <= lo) return flat(x, len);\n            if (nlo\
    \ > 0 && x > hi2) {\n                total += (x - hi) * nhi;\n              \
    \  if (lo2 == hi) lo2 = x;\n            } else if (nlo > 0 && x <= lo2)\n    \
    \            return pair_values(lo, x, nlo, len);\n            else\n        \
    \        nlo = 0;\n            hi = x;\n            clip = true;\n        }\n\
    \        void floor_at(T x, int len) {\n            if (x <= lo) return;\n   \
    \         if (x >= hi) return flat(x, len);\n            if (nlo > 0 && x < lo2)\
    \ {\n                total += (x - lo) * nlo;\n                if (hi2 == lo)\
    \ hi2 = x;\n            } else if (nlo > 0 && x >= hi2)\n                return\
    \ pair_values(x, hi, len - nhi, len);\n            else\n                nlo =\
    \ 0;\n            lo = x;\n            clip = true;\n        }\n        // \u66F4\
    \u65B0\u306E\u5883\u754C\u3067\u306F\u96C6\u7D04\u3092\u7701\u304D\u3001\u9045\
    \u5EF6\u5199\u50CF\u3060\u3051\u3092\u5408\u6210\u3059\u308B\u3002\n        void\
    \ inherit(const Node& p, int offset, int len, bool updating) {\n            if\
    \ (p.lo == p.hi) return flat(p.lo, len);\n            if (p.split) return runs(p.first(),\
    \ p.last(), abs(p.split) - offset, len);\n            if (updating && p.clip &&\
    \ !split) {\n                lo = clamp(lo + p.add, p.lo, p.hi);\n           \
    \     hi = clamp(hi + p.add, p.lo, p.hi);\n                if (lo == hi) return\
    \ flat(lo, len);\n                add += p.add;\n                clip = true;\n\
    \                nlo = 0;\n                return;\n            }\n          \
    \  if (p.add) shift(p.add, len);\n            if (p.clip) {\n                if\
    \ (nlo > 0 && hi2 <= p.lo) {\n                    floor_at(p.lo, len);\n     \
    \               cap(p.hi, len);\n                } else {\n                  \
    \  cap(p.hi, len);\n                    floor_at(p.lo, len);\n               \
    \ }\n            }\n        }\n        void join(const Node& a, const Node& b,\
    \ int len, bool full) {\n            lo = min(a.lo, b.lo);\n            hi = max(a.hi,\
    \ b.hi);\n            if (lo == hi) return flat(lo, len);\n            add = 0;\n\
    \            clip = false;\n            split = 0;\n            nlo = 0;\n   \
    \         if (!a.nlo || !b.nlo) return;\n            total = a.total + b.total;\n\
    \            if (!full || a.nlo < 0 || b.nlo < 0) {\n                nlo = -1;\n\
    \                return;\n            }\n            nlo = (lo == a.lo ? a.nlo\
    \ : 0) + (lo == b.lo ? b.nlo : 0);\n            nhi = (hi == a.hi ? a.nhi : 0)\
    \ + (hi == b.hi ? b.nhi : 0);\n            lo2 = min(lo == a.lo ? a.lo2 : a.lo,\
    \ lo == b.lo ? b.lo2 : b.lo);\n            hi2 = max(hi == a.hi ? a.hi2 : a.hi,\
    \ hi == b.hi ? b.hi2 : b.hi);\n        }\n    };\n\n    struct Tree {\n      \
    \  vector<T> raw;\n        vector<Node> d;\n        // \u884C\u304D\u304C\u3051\
    \u9806\u306B\u8A70\u3081\u308B\u3002\u5DE6\u90E8\u5206\u6728\u306F\u5E38\u306B\
    \u5B8C\u5168\u4E8C\u5206\u6728\u3067 2*m/block-1 \u7BC0\u70B9\u3002\n        static\
    \ int left_size(int len) { return 1 << (31 - __builtin_clz(len - 1)); }\n    \
    \    static int right(int k, int m) { return k + 2 * (m / block); }\n        void\
    \ init(vector<T> a) {\n            raw = move(a);\n            d.resize(2 * ((raw.size()\
    \ + block - 1) / block));\n            if (!raw.empty()) build(0, 0, raw.size());\n\
    \        }\n        void build(int k, int start, int len) {\n            if (len\
    \ <= block) {\n                auto it = raw.begin() + start;\n              \
    \  auto [lo, hi] = minmax_element(it, it + len);\n                d[k].lo = *lo;\n\
    \                d[k].hi = *hi;\n                finish(d[k], start, len);\n \
    \               return;\n            }\n            int m = left_size(len), j\
    \ = right(k, m);\n            build(k + 1, start, m);\n            build(j, start\
    \ + m, len - m);\n            d[k].join(d[k + 1], d[j], len, true);\n        }\n\
    \        void finish(Node& p, int start, int len) {\n            if (p.lo == p.hi)\
    \ return p.flat(p.lo, len);\n            T total = 0, a = LLONG_MAX, b = LLONG_MIN;\n\
    \            int na = 0, nb = 0;\n            for (int i = 0; i < len; i++) {\n\
    \                T x = clamp(raw[start + i] + p.add, p.lo, p.hi);\n          \
    \      total += x;\n                if (x == p.lo)\n                    ++na;\n\
    \                else\n                    a = min(a, x);\n                if\
    \ (x == p.hi)\n                    ++nb;\n                else\n             \
    \       b = max(b, x);\n            }\n            p.total = total;\n        \
    \    p.lo2 = a;\n            p.hi2 = b;\n            p.nlo = na;\n           \
    \ p.nhi = nb;\n        }\n        void push(int k, int m, int len, bool updating)\
    \ {\n            Node& p = d[k];\n            if (!p.clip && !p.add && !p.split\
    \ && p.lo != p.hi) return;\n            d[k + 1].inherit(p, 0, m, updating);\n\
    \            d[right(k, m)].inherit(p, m, len - m, updating);\n            p.add\
    \ = 0;\n            p.clip = false;\n            p.split = 0;\n        }\n   \
    \     void repair(int k, int start, int len) {\n            if (d[k].nlo > 0)\
    \ return;\n            if (len <= block) return finish(d[k], start, len);\n  \
    \          int m = left_size(len), j = right(k, m);\n            push(k, m, len,\
    \ false);\n            repair(k + 1, start, m);\n            repair(j, start +\
    \ m, len - m);\n            d[k].join(d[k + 1], d[j], len, true);\n        }\n\
    \        void ensure_sum() {\n            if (!d.empty() && !d[0].nlo) repair(0,\
    \ 0, raw.size());\n        }\n\n        template <Update op> static T map_value(T\
    \ v, T x) {\n            if constexpr (op == Chmin) return min(v, x);\n      \
    \      if constexpr (op == Chmax) return max(v, x);\n            if constexpr\
    \ (op == Add) return v + x;\n            return x;\n        }\n        template\
    \ <Update op> void edit(Node& p, int start, int len, int l, int r, T x) {\n  \
    \          T lo = LLONG_MAX, hi = LLONG_MIN, sum = 0;\n            for (int i\
    \ = 0; i < len; i++) {\n                T v = p.value(raw[start + i], i);\n  \
    \              if (l <= i && i < r) v = map_value<op>(v, x);\n               \
    \ raw[start + i] = v;\n                lo = min(lo, v);\n                hi =\
    \ max(hi, v);\n                sum += v;\n            }\n            if (lo ==\
    \ hi) return p.flat(lo, len);\n            p.lo = lo;\n            p.hi = hi;\n\
    \            p.total = sum;\n            p.nlo = -1;\n            p.add = 0;\n\
    \            p.clip = false;\n            p.split = 0;\n        }\n        template\
    \ <Update op> void update(int k, int start, int len, int l, int r, T x) {\n  \
    \          Node& p = d[k];\n            if ((op == Chmin && p.hi <= x) || (op\
    \ == Chmax && p.lo >= x)) return;\n            if (!l && r == len) {\n       \
    \         if constexpr (op == Chmin) return p.cap(x, len);\n                if\
    \ constexpr (op == Chmax) return p.floor_at(x, len);\n                if constexpr\
    \ (op == Add) return p.shift(x, len);\n                return p.flat(x, len);\n\
    \            }\n            if (p.lo == p.hi) {\n                T y = map_value<op>(p.lo,\
    \ x);\n                if (!l) return p.runs(y, p.lo, r, len);\n             \
    \   if (r == len) return p.runs(p.lo, y, l, len);\n            }\n           \
    \ if (len <= block) return edit<op>(p, start, len, l, r, x);\n            int\
    \ m = left_size(len), j = right(k, m);\n            push(k, m, len, true);\n \
    \           if (l < m) update<op>(k + 1, start, m, l, min(m, r), x);\n       \
    \     if (r > m) update<op>(j, start + m, len - m, max(0, l - m), r - m, x);\n\
    \            p.join(d[k + 1], d[j], len, false);\n        }\n        template\
    \ <Update op> bool change(int l, int r, T x) {\n            if (l == r || (op\
    \ == Chmin && d[0].hi <= x) || (op == Chmax && d[0].lo >= x))\n              \
    \  return false;\n            update<op>(0, 0, raw.size(), l, r, x);\n       \
    \     return l != 0 || r != (int)raw.size();\n        }\n        template <Query\
    \ q> static T combine(T a, T b) {\n            if constexpr (q == Sum) return\
    \ a + b;\n            if constexpr (q == Min) return min(a, b);\n            return\
    \ max(a, b);\n        }\n        template <Query q> static T repeat(T x, int len)\
    \ { return q == Sum ? x * len : x; }\n        template <Query q> T read(int k,\
    \ int start, int len, int l, int r) {\n            Node& p = d[k];\n         \
    \   if (!l && r == len) {\n                if constexpr (q == Min) return p.lo;\n\
    \                if constexpr (q == Max) return p.hi;\n                if (!p.nlo)\
    \ repair(k, start, len);\n                return p.total;\n            }\n   \
    \         if (p.lo == p.hi) return repeat<q>(p.lo, r - l);\n            if (p.split)\
    \ {\n                int cut = abs(p.split);\n                if (r <= cut) return\
    \ repeat<q>(p.first(), r - l);\n                if (l >= cut) return repeat<q>(p.last(),\
    \ r - l);\n                return combine<q>(repeat<q>(p.first(), cut - l), repeat<q>(p.last(),\
    \ r - cut));\n            }\n            if (len <= block) {\n               \
    \ T ans = clamp(raw[start + l] + p.add, p.lo, p.hi);\n                for (int\
    \ i = l + 1; i < r; i++)\n                    ans = combine<q>(ans, clamp(raw[start\
    \ + i] + p.add, p.lo, p.hi));\n                return ans;\n            }\n  \
    \          int m = left_size(len), j = right(k, m);\n            if (p.clip) push(k,\
    \ m, len, false);\n            T ans;\n            if (r <= m)\n             \
    \   ans = read<q>(k + 1, start, m, l, r);\n            else if (l >= m)\n    \
    \            ans = read<q>(j, start + m, len - m, l - m, r - m);\n           \
    \ else\n                ans = combine<q>(read<q>(k + 1, start, m, l, m),\n   \
    \                              read<q>(j, start + m, len - m, 0, r - m));\n  \
    \          return ans + repeat<q>(p.add, r - l);\n        }\n        template\
    \ <Query q> T query(int l, int r) { return read<q>(0, 0, raw.size(), l, r); }\n\
    \        void collect(int k, int start, int len, vector<T>& out) {\n         \
    \   Node& p = d[k];\n            if (p.lo == p.hi) {\n                fill_n(out.begin()\
    \ + start, len, p.lo);\n                return;\n            }\n            if\
    \ (len <= block || p.split) {\n                for (int i = 0; i < len; i++)\n\
    \                    out[start + i] = p.value(raw[start + i], i);\n          \
    \      return;\n            }\n            int m = left_size(len);\n         \
    \   push(k, m, len, false);\n            collect(k + 1, start, m, out);\n    \
    \        collect(right(k, m), start + m, len - m, out);\n        }\n        vector<T>\
    \ values() {\n            vector<T> out(raw.size());\n            if (!out.empty())\
    \ collect(0, 0, raw.size(), out);\n            return out;\n        }\n    };\n\
    \    Tree low, high;\n    vector<int> rank;\n    int debt = 0, limit = 0;\n  \
    \  void reunite() {\n        auto a = values();\n        rank.clear();\n     \
    \   high = Tree{};\n        low = Tree{};\n        low.init(move(a));\n    }\n\
    \    template <Update op> void change(int l, int r, T x) {\n        assert(0 <=\
    \ l && l <= r && r <= n);\n        if (l == r || (op == Add && !x)) return;\n\
    \        if (rank.empty())\n            low.change<op>(l, r, x);\n        else\
    \ {\n            int a = rank[l], b = rank[r];\n            bool u = low.change<op>(a,\
    \ b, x), v = high.change<op>(l - a, r - b, x);\n            if (u && v)\n    \
    \            ++debt;\n            else if (u != v && debt)\n                --debt;\n\
    \            if (eager && debt >= limit) reunite();\n        }\n        if (eager)\
    \ {\n            low.ensure_sum();\n            high.ensure_sum();\n        }\n\
    \    }\n    template <Query q> T query(int l, int r) {\n        assert(0 <= l\
    \ && l <= r && r <= n);\n        if (l == r) return q == Sum ? 0 : q == Min ?\
    \ inf : -inf;\n        if (q == Sum && !rank.empty() && debt >= limit) reunite();\n\
    \        if (rank.empty()) return low.query<q>(l, r);\n        int a = rank[l],\
    \ b = rank[r];\n        if (a == b) return high.query<q>(l - a, r - b);\n    \
    \    T x = low.query<q>(a, b);\n        if (b - a == r - l) return x;\n      \
    \  return Tree::combine<q>(x, high.query<q>(l - a, r - b));\n    }\n\npublic:\n\
    \    int n;\n    T inf;\n    bool eager;\n    explicit SegtreeBeats(vector<T>\
    \ a, T inf = 1LL << 62, bool eager = false)\n        : n(a.size()), inf(inf),\
    \ eager(eager) {\n        // \u5B89\u5B9A\u5206\u5272\u3067\u540C\u5024\u533A\u9593\
    \u6570\u304C\u534A\u6E1B\u3059\u308B\u304B\u30012 \u7FA4\u306E\u9593\u9694\u304C\
    \u4E21\u7FA4\u306E\u5E45\u306E\u548C\u3088\u308A\u5927\u304D\u3044\u3068\u304D\
    \u306B\u5206\u5272\u3002\n        if (n >= 2) {\n            auto [mn, mx] = minmax_element(a.begin(),\
    \ a.end());\n            T pivot = *mn + (__int128_t(*mx) - *mn) / 2;\n      \
    \      T last[2] = {inf, inf}, lmax = *mn, hmin = *mx;\n            int runs =\
    \ 0, projected = 0;\n            for (int i = 0; i < n; i++) {\n             \
    \   int side = a[i] > pivot;\n                if (side)\n                    hmin\
    \ = min(hmin, a[i]);\n                else\n                    lmax = max(lmax,\
    \ a[i]);\n                runs += i == 0 || a[i] != a[i - 1];\n              \
    \  projected += a[i] != last[side];\n                last[side] = a[i];\n    \
    \        }\n            if (2 * projected <= runs ||\n                (runs >\
    \ 2 &&\n                 __int128_t(hmin) - lmax > (__int128_t(lmax) - *mn) +\
    \ (__int128_t(*mx) - hmin))) {\n                vector<T> b, c;\n            \
    \    rank.resize(n + 1);\n                for (int i = 0; i < n; i++) {\n    \
    \                (a[i] <= pivot ? b : c).push_back(a[i]);\n                  \
    \  rank[i + 1] = b.size();\n                }\n                limit = n / (32\
    \ - __builtin_clz(n)) + 1;\n                low.init(move(b));\n             \
    \   high.init(move(c));\n                return;\n            }\n        }\n \
    \       low.init(move(a));\n    }\n    void range_chmin(int l, int r, T x) { change<Chmin>(l,\
    \ r, x); }\n    void range_chmax(int l, int r, T x) { change<Chmax>(l, r, x);\
    \ }\n    void range_add(int l, int r, T x) { change<Add>(l, r, x); }\n    void\
    \ range_update(int l, int r, T x) { change<Assign>(l, r, x); }\n    T range_sum(int\
    \ l, int r) { return query<Sum>(l, r); }\n    T range_min(int l, int r) { return\
    \ query<Min>(l, r); }\n    T range_max(int l, int r) { return query<Max>(l, r);\
    \ }\n    void set(int i, T x) { range_update(i, i + 1, x); }\n    T get(int i)\
    \ { return range_min(i, i + 1); }\n    T all_sum() { return range_sum(0, n); }\n\
    \    T all_min() { return range_min(0, n); }\n    T all_max() { return range_max(0,\
    \ n); }\n    vector<T> values() {\n        auto a = low.values();\n        if\
    \ (rank.empty()) return a;\n        auto b = high.values();\n        vector<T>\
    \ out(n);\n        for (int i = 0; i < n; i++) {\n            int k = rank[i];\n\
    \            out[i] = rank[i + 1] != k ? a[k] : b[i - k];\n        }\n       \
    \ return out;\n    }\n};\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp
  requiredBy:
  - library-checker-submitcode/cpp-from-py/data_structure/range_chmin_chmax_add_range_sum.cpp
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp
layout: document
redirect_from:
- /library/algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp
- /library/algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp.html
title: algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp
---
