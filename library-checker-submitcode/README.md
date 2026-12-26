# Library Checker 提出コード

`pypy/src/` の問題ごとのコードに、`pypy/template.py` と `# include:` で指定した
ライブラリの最新の内容を埋め込み、単独で提出できる Python ファイルを生成します。

```bash
python3 library-checker-submitcode/generate.py
```

たとえば `pypy/src/graph/unionfind.py` から `pypy/graph/unionfind.test.py` を生成します。
生成コードの先頭に `verification-helper: PROBLEM` を付け、提出用と検証用で兼用します。
生成されたファイルを Library Checker に提出してください。
提出コードを直す場合は `pypy/src/`、ライブラリを直す場合は
`algorithm_library/python/` を編集します。

## 自動更新

リポジトリの pre-commit フックで、コミット前に自動生成します。
ライブラリやテンプレートの変更も反映されます。更新した生成ファイルは
フック内で自動的にステージし、同じコミットに含めます。

新しい作業環境では、最初にフックを有効にします。

```bash
pre-commit install
```

CI でも以下を実行し、更新漏れがあれば失敗します。

```bash
python3 library-checker-submitcode/generate.py --check
```

## 問題の追加

`pypy/src/graph/xxx.py` などを作り、問題 URL と必要なライブラリを指定してから、
問題ごとの入出力コードを書きます。`# include:` のパスはリポジトリ直下からの
相対パスです。複数のライブラリが必要なら、必要な順序で複数行指定できます。
指定したファイル内の `from algorithm_library.python... import ...` も再帰的に
展開します。同じライブラリは一度だけ埋め込まれます。
内部ライブラリの import には絶対パスを使い、別名や `*` は使いません。

Library Checker の PyPy 3.9 では整数の `x.bit_count()` が使えないため、
`generate.py` が提出コード内の呼び出しを `_lc_bit_count(x)` に置き換えます。
互換関数は必要な提出コードにだけ埋め込みます。ライブラリ本体では
引き続き `x.bit_count()` を使えます。

同じファイルに写経用の同名クラスが複数ある場合は、
`# include: algorithm_library/python/math/modComb.py:Comb:1` のように
クラス名と定義順（1 始まり）を指定して、そのクラスだけを埋め込めます。
クラス内のコメントも残ります。クラス外の import や補助定義が必要な場合は、
別途含めてください。

```python
# problem: https://judge.yosupo.jp/problem/unionfind
# include: algorithm_library/python/graph/UnionFind.py


def main():
    # template.py の readline なども利用可能
    ...


if __name__ == "__main__":
    main()
```

## 追加済みの提出コード

43 個のライブラリを、56 問・76 本の提出コードで確認できます。
同じ問題に複数の実装を用意しているものもあります。

| ライブラリ | 提出コード | Library Checker 問題 |
| --- | --- | --- |
| `graph/UnionFind.py` | [pypy/graph/unionfind.test.py](pypy/graph/unionfind.test.py) | [Unionfind](https://judge.yosupo.jp/problem/unionfind) |
| `graph/UnionFind.py` + `techniques/TupleSort.py` | [pypy/graph/minimum_spanning_tree.test.py](pypy/graph/minimum_spanning_tree.test.py) | [Minimum Spanning Tree](https://judge.yosupo.jp/problem/minimum_spanning_tree) |
| `graph/CSR.py` | [pypy/graph/shortest_path.test.py](pypy/graph/shortest_path.test.py) | [Shortest Path](https://judge.yosupo.jp/problem/shortest_path) |
| `graph/PotentialUnionFind.py` | [pypy/graph/unionfind_with_potential.test.py](pypy/graph/unionfind_with_potential.test.py) | [Unionfind with Potential](https://judge.yosupo.jp/problem/unionfind_with_potential) |
| `graph/SCC.py` | [pypy/graph/scc.test.py](pypy/graph/scc.test.py) | [Strongly Connected Components](https://judge.yosupo.jp/problem/scc) |
| `graph/LCA.py` | [pypy/graph/lca.test.py](pypy/graph/lca.test.py) | [Lowest Common Ancestor](https://judge.yosupo.jp/problem/lca) |
| `graph/EulerTour.py` | [pypy/graph/lca_euler_tour.test.py](pypy/graph/lca_euler_tour.test.py) | [Lowest Common Ancestor](https://judge.yosupo.jp/problem/lca) |
| `graph/EulerTour.py` | [pypy/graph/vertex_add_path_sum_euler_tour.test.py](pypy/graph/vertex_add_path_sum_euler_tour.test.py) | [Vertex Add Path Sum](https://judge.yosupo.jp/problem/vertex_add_path_sum) |
| `graph/LCA.py` + `techniques/Doubling.py` | [pypy/graph/jump_on_tree.test.py](pypy/graph/jump_on_tree.test.py) | [Jump on Tree](https://judge.yosupo.jp/problem/jump_on_tree) |
| `graph/LCA.py`（`jump`、`kth_ancestor`） | [pypy/graph/jump_on_tree_hld.test.py](pypy/graph/jump_on_tree_hld.test.py) | [Jump on Tree](https://judge.yosupo.jp/problem/jump_on_tree) |
| `graph/LCA.py`（`subtree_range`） + `data_structure/BIT.py` | [pypy/graph/vertex_add_subtree_sum_hld.test.py](pypy/graph/vertex_add_subtree_sum_hld.test.py) | [Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/vertex_add_subtree_sum) |
| `graph/LCA.py`（`path_segments`） + `data_structure/BIT.py` | [pypy/graph/vertex_add_path_sum_hld.test.py](pypy/graph/vertex_add_path_sum_hld.test.py) | [Vertex Add Path Sum](https://judge.yosupo.jp/problem/vertex_add_path_sum) |
| `graph/LCA.py`（`path_segments`、`directed=True`） + `data_structure/Segtree.py` | [pypy/graph/vertex_set_path_composite.test.py](pypy/graph/vertex_set_path_composite.test.py) | [Vertex Set Path Composite](https://judge.yosupo.jp/problem/vertex_set_path_composite) |
| `graph/VertexAddSubtreeSum.py` | [pypy/graph/vertex_add_subtree_sum.test.py](pypy/graph/vertex_add_subtree_sum.test.py) | [Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/vertex_add_subtree_sum) |
| `graph/EulerTourOrder.py` + `data_structure/BIT.py` | [pypy/graph/vertex_add_subtree_sum_euler_tour.test.py](pypy/graph/vertex_add_subtree_sum_euler_tour.test.py) | [Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/vertex_add_subtree_sum) |
| `graph/Rerooting.py` | [pypy/graph/tree_path_composite_sum.test.py](pypy/graph/tree_path_composite_sum.test.py) | [Tree Path Composite Sum](https://judge.yosupo.jp/problem/tree_path_composite_sum) |
| `graph/cycle_detect.py` | [pypy/graph/cycle_detection_undirected.test.py](pypy/graph/cycle_detection_undirected.test.py) | [Cycle Detection (Undirected)](https://judge.yosupo.jp/problem/cycle_detection_undirected) |
| `graph/maxflow.py` | [pypy/graph/bipartitematching.test.py](pypy/graph/bipartitematching.test.py) | [Bipartite Matching](https://judge.yosupo.jp/problem/bipartitematching) |
| `graph/hopcroft_karp.py` | [pypy/graph/bipartitematching_hopcroft_karp.test.py](pypy/graph/bipartitematching_hopcroft_karp.test.py) | [Bipartite Matching](https://judge.yosupo.jp/problem/bipartitematching) |
| `graph/hopcroft_karp.py` | [pypy/graph/bipartite_independent_set.test.py](pypy/graph/bipartite_independent_set.test.py) | [Independent Set on Bipartite Graph](https://judge.yosupo.jp/problem/bipartite_independent_set) |
| `graph/hungarian.py` | [pypy/graph/assignment.test.py](pypy/graph/assignment.test.py) | [Assignment Problem](https://judge.yosupo.jp/problem/assignment) |
| `data_structure/BIT.py` | [pypy/data_structure/point_add_range_sum_bit.test.py](pypy/data_structure/point_add_range_sum_bit.test.py) | [Point Add Range Sum](https://judge.yosupo.jp/problem/point_add_range_sum) |
| `data_structure/BIT.py` | [pypy/data_structure/predecessor_problem_bit.test.py](pypy/data_structure/predecessor_problem_bit.test.py) | [Predecessor Problem](https://judge.yosupo.jp/problem/predecessor_problem) |
| `data_structure/Deque.py` | [pypy/data_structure/deque.test.py](pypy/data_structure/deque.test.py) | [Deque](https://judge.yosupo.jp/problem/deque) |
| `data_structure/BucketList.py` | [pypy/data_structure/deque_bucket_list.test.py](pypy/data_structure/deque_bucket_list.test.py) | [Deque](https://judge.yosupo.jp/problem/deque) |
| `data_structure/SortedSet.py` | [pypy/data_structure/ordered_set.test.py](pypy/data_structure/ordered_set.test.py) | [Ordered Set](https://judge.yosupo.jp/problem/ordered_set) |
| `data_structure/SortedSet.py` | [pypy/data_structure/point_set_range_frequency.test.py](pypy/data_structure/point_set_range_frequency.test.py) | [Point Set Range Frequency](https://judge.yosupo.jp/problem/point_set_range_frequency) |
| `data_structure/Segtree.py` + `data_structure/SortedSet.py` | [pypy/data_structure/majority_voting.test.py](pypy/data_structure/majority_voting.test.py) | [Majority Voting](https://judge.yosupo.jp/problem/majority_voting) |
| `data_structure/SortedMultiset.py` | [pypy/data_structure/ordered_set_multiset.test.py](pypy/data_structure/ordered_set_multiset.test.py) | [Ordered Set](https://judge.yosupo.jp/problem/ordered_set) |
| `data_structure/SortedMultiset.py` | [pypy/data_structure/double_ended_priority_queue_multiset.test.py](pypy/data_structure/double_ended_priority_queue_multiset.test.py) | [Double-Ended Priority Queue](https://judge.yosupo.jp/problem/double_ended_priority_queue) |
| `data_structure/Segtree.py` | [pypy/data_structure/point_add_range_sum_segtree.test.py](pypy/data_structure/point_add_range_sum_segtree.test.py) | [Point Add Range Sum](https://judge.yosupo.jp/problem/point_add_range_sum) |
| `data_structure/Segtree.py` | [pypy/data_structure/point_set_range_composite.test.py](pypy/data_structure/point_set_range_composite.test.py) | [Point Set Range Composite](https://judge.yosupo.jp/problem/point_set_range_composite) |
| `data_structure/Segtree.py`（左右の境界探索） | [pypy/data_structure/predecessor_problem_segtree.test.py](pypy/data_structure/predecessor_problem_segtree.test.py) | [Predecessor Problem](https://judge.yosupo.jp/problem/predecessor_problem) |
| `data_structure/TupleSegtree.py` | [pypy/data_structure/point_set_range_composite_tuple.test.py](pypy/data_structure/point_set_range_composite_tuple.test.py) | [Point Set Range Composite](https://judge.yosupo.jp/problem/point_set_range_composite) |
| `data_structure/SparseTable.py` | [pypy/data_structure/staticrmq.test.py](pypy/data_structure/staticrmq.test.py) | [Static RMQ](https://judge.yosupo.jp/problem/staticrmq) |
| `data_structure/DisjointSparseTable.py` | [pypy/data_structure/static_range_sum.test.py](pypy/data_structure/static_range_sum.test.py) | [Static Range Sum](https://judge.yosupo.jp/problem/static_range_sum) |
| `data_structure/MargeSortTree.py` | [pypy/data_structure/static_range_frequency.test.py](pypy/data_structure/static_range_frequency.test.py) | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) |
| `data_structure/MargeSortTree.py`（値ごとの出現位置） | [pypy/data_structure/static_range_frequency_positions.test.py](pypy/data_structure/static_range_frequency_positions.test.py) | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) |
| `data_structure/WaveletMatrix.py` | [pypy/data_structure/range_kth_smallest.test.py](pypy/data_structure/range_kth_smallest.test.py) | [Range Kth Smallest](https://judge.yosupo.jp/problem/range_kth_smallest) |
| `data_structure/WaveletMatrix.py` | [pypy/data_structure/static_range_frequency_wavelet_matrix.test.py](pypy/data_structure/static_range_frequency_wavelet_matrix.test.py) | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) |
| `data_structure/WaveletMatrix.py`（直前の出現位置） | [pypy/data_structure/static_range_count_distinct.test.py](pypy/data_structure/static_range_count_distinct.test.py) | [Static Range Count Distinct](https://judge.yosupo.jp/problem/static_range_count_distinct) |
| `data_structure/CartesianTree.py` | [pypy/data_structure/cartesian_tree.test.py](pypy/data_structure/cartesian_tree.test.py) | [Cartesian Tree](https://judge.yosupo.jp/problem/cartesian_tree) |
| `data_structure/LazySegtree.py` | [pypy/data_structure/range_affine_range_sum.test.py](pypy/data_structure/range_affine_range_sum.test.py) | [Range Affine Range Sum](https://judge.yosupo.jp/problem/range_affine_range_sum) |
| `data_structure/LazySegtree.py` | [pypy/data_structure/range_add_range_min.test.py](pypy/data_structure/range_add_range_min.test.py) | [Range Add Range Min](https://judge.yosupo.jp/problem/range_add_range_min) |
| `data_structure/LazySegtree.py` | [pypy/data_structure/range_affine_point_get.test.py](pypy/data_structure/range_affine_point_get.test.py) | [Range Affine Point Get](https://judge.yosupo.jp/problem/range_affine_point_get) |
| `data_structure/LazySegtree.py` | [pypy/data_structure/range_set_range_composite.test.py](pypy/data_structure/range_set_range_composite.test.py) | [Range Set Range Composite](https://judge.yosupo.jp/problem/range_set_range_composite) |
| `data_structure/LazySegtree.py` + `techniques/TupleSort.py` | [pypy/data_structure/area_of_union_of_rectangles.test.py](pypy/data_structure/area_of_union_of_rectangles.test.py) | [Area of Union of Rectangles](https://judge.yosupo.jp/problem/area_of_union_of_rectangles) |
| `data_structure/TupleLazySegtree.py` | [pypy/data_structure/range_affine_range_sum_tuple.test.py](pypy/data_structure/range_affine_range_sum_tuple.test.py) | [Range Affine Range Sum](https://judge.yosupo.jp/problem/range_affine_range_sum) |
| `data_structure/SegtreeBeats.py` | [pypy/data_structure/range_chmin_chmax_add_range_sum.test.py](pypy/data_structure/range_chmin_chmax_add_range_sum.test.py) | [Range Chmin Chmax Add Range Sum](https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum) |
| `string/SuffixArray.py` | [pypy/string/suffixarray.test.py](pypy/string/suffixarray.test.py) | [Suffix Array](https://judge.yosupo.jp/problem/suffixarray) |
| `string/SuffixArray.py` | [pypy/string/number_of_substrings.test.py](pypy/string/number_of_substrings.test.py) | [Number of Substrings](https://judge.yosupo.jp/problem/number_of_substrings) |
| `string/SuffixArray.py` | [pypy/string/longest_common_substring.test.py](pypy/string/longest_common_substring.test.py) | [Longest Common Substring](https://judge.yosupo.jp/problem/longest_common_substring) |
| `string/RollingHash.py`（クラス版） | [pypy/string/longest_common_substring_rollinghash.test.py](pypy/string/longest_common_substring_rollinghash.test.py) | [Longest Common Substring](https://judge.yosupo.jp/problem/longest_common_substring) |
| `string/Z_algo.py` | [pypy/string/zalgorithm.test.py](pypy/string/zalgorithm.test.py) | [Z Algorithm](https://judge.yosupo.jp/problem/zalgorithm) |
| `math/FFT.py` | [pypy/math/convolution_mod.test.py](pypy/math/convolution_mod.test.py) | [Convolution](https://judge.yosupo.jp/problem/convolution_mod) |
| `math/modComb.py`（階乗表版） | [pypy/math/binomial_coefficient_prime_mod.test.py](pypy/math/binomial_coefficient_prime_mod.test.py) | [Binomial Coefficient (Prime Mod)](https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod) |
| `math/modComb.py`（小さい k 用・大きい k は階乗表の `H` を使用） | [pypy/math/binomial_coefficient_prime_mod_small_k.test.py](pypy/math/binomial_coefficient_prime_mod_small_k.test.py) | [Binomial Coefficient (Prime Mod)](https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod) |
| `math/MatrixPower.py` | [pypy/math/matrix_product.test.py](pypy/math/matrix_product.test.py) | [Matrix Product](https://judge.yosupo.jp/problem/matrix_product) |
| `math/MatrixPower.py` | [pypy/math/pow_of_matrix.test.py](pypy/math/pow_of_matrix.test.py) | [Power of Matrix](https://judge.yosupo.jp/problem/pow_of_matrix) |
| `math/MatrixPower.py`（`vec_mul`） | [pypy/math/pow_of_matrix_vec.test.py](pypy/math/pow_of_matrix_vec.test.py) | [Power of Matrix](https://judge.yosupo.jp/problem/pow_of_matrix) |
| `math/mobius.py` | [pypy/math/bitwise_and_convolution.test.py](pypy/math/bitwise_and_convolution.test.py) | [Bitwise And Convolution](https://judge.yosupo.jp/problem/bitwise_and_convolution) |
| `math/PIE.py` | [pypy/math/gcd_convolution.test.py](pypy/math/gcd_convolution.test.py) | [Gcd Convolution](https://judge.yosupo.jp/problem/gcd_convolution) |
| `math/PIE.py` | [pypy/math/lcm_convolution.test.py](pypy/math/lcm_convolution.test.py) | [Lcm Convolution](https://judge.yosupo.jp/problem/lcm_convolution) |
| `math/factorization.py`（素数列挙） | [pypy/math/enumerate_primes.test.py](pypy/math/enumerate_primes.test.py) | [Enumerate Primes](https://judge.yosupo.jp/problem/enumerate_primes) |
| `math/factorization.py`（試し割り・64 ビット素数判定） | [pypy/math/primality_test.test.py](pypy/math/primality_test.test.py) | [Primality Test](https://judge.yosupo.jp/problem/primality_test) |
| `math/factorization.py`（最小素因数表・大きいケースは奇数の篩） | [pypy/math/enumerate_primes_spf.test.py](pypy/math/enumerate_primes_spf.test.py) | [Enumerate Primes](https://judge.yosupo.jp/problem/enumerate_primes) |
| `math/factorization.py`（素数フラグ表・大きいケースは奇数の篩） | [pypy/math/enumerate_primes_eratosthenes.test.py](pypy/math/enumerate_primes_eratosthenes.test.py) | [Enumerate Primes](https://judge.yosupo.jp/problem/enumerate_primes) |
| `math/AngularSort.py` + `techniques/CmpSort.py` | [pypy/math/sort_points_by_argument.test.py](pypy/math/sort_points_by_argument.test.py) | [Sort Points by Argument](https://judge.yosupo.jp/problem/sort_points_by_argument) |
| `techniques/2-SAT.py` | [pypy/techniques/two_sat.test.py](pypy/techniques/two_sat.test.py) | [2 Sat](https://judge.yosupo.jp/problem/two_sat) |
| `techniques/TupleSort.py`（先頭1成分） | [pypy/data_structure/associative_array.test.py](pypy/data_structure/associative_array.test.py) | [Associative Array](https://judge.yosupo.jp/problem/associative_array) |
| `techniques/TupleSort.py`（先頭2成分） + `data_structure/BIT.py` | [pypy/data_structure/rectangle_sum.test.py](pypy/data_structure/rectangle_sum.test.py) | [Rectangle Sum](https://judge.yosupo.jp/problem/rectangle_sum) |
| `techniques/TupleSort.py`（先頭2成分） + `data_structure/BIT.py` | [pypy/data_structure/static_range_sum_with_upper_bound.test.py](pypy/data_structure/static_range_sum_with_upper_bound.test.py) | [Static Range Sum with Upper Bound](https://judge.yosupo.jp/problem/static_range_sum_with_upper_bound) |
| `techniques/TupleSort.py`（全3成分） | [pypy/data_structure/static_range_frequency_tuple_sort.test.py](pypy/data_structure/static_range_frequency_tuple_sort.test.py) | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) |
| `techniques/Compression.py` + `data_structure/BIT.py`（Mo テンプレートの具体化） | [pypy/techniques/static_range_inversions_query.test.py](pypy/techniques/static_range_inversions_query.test.py) | [Static Range Inversions Query](https://judge.yosupo.jp/problem/static_range_inversions_query) |
| `techniques/Compression.py`（ロールバック Mo） | [pypy/techniques/static_range_mode_query.test.py](pypy/techniques/static_range_mode_query.test.py) | [Static Range Mode Query](https://judge.yosupo.jp/problem/static_range_mode_query) |
| `data_structure/Segtree.py` + `techniques/Compression.py` | [pypy/techniques/longest_increasing_subsequence.test.py](pypy/techniques/longest_increasing_subsequence.test.py) | [Longest Increasing Subsequence](https://judge.yosupo.jp/problem/longest_increasing_subsequence) |

## ローカルでの確認

Python 3.11 と C++ コンパイラ、Git を用意し、リポジトリ直下で実行します。
`oj-verify` が Library Checker の公式ケースを生成して検証します。
答えが一意でない問題も、公式 checker で判定します。
依存パッケージは、Python の依存解析の修正を含む公式リポジトリの版を
コミット単位で固定しています。

```bash
python3 -m pip install -r library-checker-submitcode/requirements-verify.txt
python3 library-checker-submitcode/generate.py
oj-verify run library-checker-submitcode/pypy/graph/unionfind.test.py
```

全件を検証する場合は `oj-verify run` を実行します。検証済みのコードは、
変更がなければスキップされます。再実行したい場合はローカルの
`.verify-helper/timestamps.local.json` を削除してください。

CI も PR または main の対象コードを検証し、公式ケースと生成ツールをキャッシュします。
初回はケースの生成と全件の検証に時間がかかります。
ケースごとの制限時間は `oj-verify` の既定値の60秒です。
Library Checker 上への提出や AC の記録は行わず、公式サイトと同じ時間・メモリ制限での
通過を保証するものではありません。

## ローカルベンチマーク（PyPy / Codon / C++）

`benchmark/run.py` を使うと、Library Checker の公式テストケースと公式 checker で
PyPy・Codon・C++ の実行速度（Max / Sum / Avg）と最大メモリ（Peak RSS）を計測し、
Markdown 比較表と GitHub Pages 用の HTML ダッシュボードを生成できます。

```bash
# 複数言語が揃っている問題だけベンチマーク
python3 library-checker-submitcode/benchmark/run.py --only-multi

# 特定の問題だけ再計測（既存結果にマージ）
python3 library-checker-submitcode/benchmark/run.py --filter unionfind --filter zalgorithm
```

- 結果データ: [benchmark/results/latest.json](benchmark/results/latest.json)
- Markdown 比較表: [benchmark/results/benchmark.md](benchmark/results/benchmark.md)
- HTML ダッシュボード（GitHub Pages 公開用）: [benchmark/results/index.html](benchmark/results/index.html)

### ベンチマーク対象の言語追加方法

PyPy 版は既存の `pypy/<category>/<name>.test.py` をそのまま使用します。
Codon / C++ 版を比較対象に追加する場合は、同じ `<category>/<name>` で以下を配置します。

- Codon: `codon/<category>/<name>.py`（`# problem:` と `# include: algorithm_library/codon/...` を記述）
- C++: `cpp-from-py/<category>/<name>.cpp`（`// problem:` と `#include "algorithm_library/cpp-from-py/..."` を記述）

公式テストケースは初回実行時に `~/.cache/library-checker-benchmark/library-checker-problems` に
自動クローン・生成されます。手元に `library-checker-problems` がある場合は
`--problems-dir /path/to/library-checker-problems` または環境変数
`LIBRARY_CHECKER_PROBLEMS_DIR` で指定できます。
