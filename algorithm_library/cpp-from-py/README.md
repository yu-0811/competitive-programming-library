# Python ライブラリの C++ 版

`algorithm_library/python` と同じ相対パスで、拡張子を `.cpp` に置き換えています。GNU C++17 を想定しています。必要なファイルを解答の先頭で読み込んでください。

```cpp
#include "algorithm_library/cpp-from-py/data_structure/SegtreeBeats.cpp"

int main() {
    vector<long long> a = {3, 1, 4};
    SegtreeBeats seg(a);
    seg.range_chmin(0, 3, 2);
    cout << seg.range_sum(0, 3) << '\n';
}
```

提出時はローカルの `#include` も展開してください。平面幾何は実数版と整数版から一方を選びます。直線と三次元幾何は `algorithm_library/cpp` の実装を読み込みます。

## Python 版との対応

- 区間は原則 0 始まりの半開区間です。`SparseTable2D`、`CrossAccumulate`、`imos` の矩形は右下を含みます。
- `SegtreeBeats(a, inf, true)` は Python の `eager=True` に対応します。区間和と遅延加算は `long long` の範囲で使ってください。
- `TupleSegtree` は `pair`、`tuple`、`array` をそのまま格納します。成分数は型から推論でき、明示するときは `Columns4{}` などを渡します。
- `UnionFind` と `PotentialUnionFind` の結合は `union_` です。`rerooting<false>(...)` は各根の答えだけを返します。
- `Comb` は階乗表を使う `C` と、小さい k 向けの `nCk` を両方持ちます。`ZobristHash::isEqual` は引数が 2 個なら接頭辞をハッシュで、4 個なら任意区間を厳密に比較します。
- `SortedSet` と `SortedMultiset` は GNU PBDS を使います。文字列の長さと添字はバイト単位です。
