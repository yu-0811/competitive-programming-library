# Library Checker ローカルベンチマーク結果

- 更新日時: `2026-12-23 15:29:23`
- CPU: `AMD Ryzen AI 7 350 w/ Radeon 860M`
- OS: `Linux 6.6.114.1-microsoft-standard-WSL2 (x86_64)`
- 計測条件: `AtCoder 2025/10 (1-CPU pinned via taskset)`
- PyPy: `Python 3.11.13 (7.3.20+dfsg-4, Oct 29 2025, 17:24:08)` (`pypy3 -X int_max_str_digits=0 Main.py`)
- Codon: `0.19.3` (`codon build --release -o a.out Main.py && ./a.out`)
- C++: `g++ (Ubuntu 15.2.0-16ubuntu1) 15.2.0` (`g++ -std=gnu++23 -O2 -DONLINE_JUDGE -DATCODER -o a.out Main.cpp && ./a.out`)

## サマリー

- 計測済み提出コード: **72** 件（複数言語比較: **72** 件）
- PyPy 比 高速化倍率（Max 時間の幾何平均）: Codon **3.10x** / C++ **3.56x**

## 速度比較表（Max / Sum）

| カテゴリ | 提出コード | ライブラリ | 問題 | PyPy (Max / Sum) | Codon (Max / Sum) | C++ (Max / Sum) | Codon倍率 (vs PyPy) | C++倍率 (vs PyPy) |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| `data_structure` | `area_of_union_of_rectangles` | `LazySegtree` + `TupleSort` | [Area of Union of Rectangles](https://judge.yosupo.jp/problem/area_of_union_of_rectangles) | 3605 ms / 47035 ms | 1370 ms / 15411 ms | 924 ms / 12425 ms | 2.63x | 3.90x |
| `data_structure` | `associative_array` | `TupleSort` | [Associative Array](https://judge.yosupo.jp/problem/associative_array) | 496 ms / 5726 ms | 163 ms / 2347 ms | 217 ms / 2650 ms | 3.05x | 2.29x |
| `data_structure` | `cartesian_tree` | `CartesianTree` | [Cartesian Tree](https://judge.yosupo.jp/problem/cartesian_tree) | 641 ms / 6217 ms | 97.7 ms / 1024 ms | 73.1 ms / 680 ms | 6.56x | 8.77x |
| `data_structure` | `deque` | `Deque` | [Deque](https://judge.yosupo.jp/problem/deque) | 135 ms / 2774 ms | 68.6 ms / 1203 ms | 58.0 ms / 918 ms | 1.97x | 2.33x |
| `data_structure` | `deque_bucket_list` | `BucketList` | [Deque](https://judge.yosupo.jp/problem/deque) | 206 ms / 3784 ms | 121 ms / 1453 ms | 126 ms / 1198 ms | 1.71x | 1.64x |
| `data_structure` | `double_ended_priority_queue_multiset` | `SortedMultiset` | [Double-Ended Priority Queue](https://judge.yosupo.jp/problem/double_ended_priority_queue) | 433 ms / 3356 ms | 155 ms / 1252 ms | 177 ms / 1211 ms | 2.80x | 2.45x |
| `data_structure` | `majority_voting` | `Segtree` + `SortedSet` | [Majority Voting](https://judge.yosupo.jp/problem/majority_voting) | 2322 ms / 12385 ms | 1034 ms / 4703 ms | 637 ms / 3036 ms | 2.25x | 3.65x |
| `data_structure` | `ordered_set` | `SortedSet` | [Ordered Set](https://judge.yosupo.jp/problem/ordered_set) | 764 ms / 11899 ms | 182 ms / 3828 ms | 188 ms / 3279 ms | 4.20x | 4.07x |
| `data_structure` | `ordered_set_multiset` | `SortedMultiset` | [Ordered Set](https://judge.yosupo.jp/problem/ordered_set) | 668 ms / 11171 ms | 179 ms / 3904 ms | 186 ms / 3216 ms | 3.73x | 3.60x |
| `data_structure` | `point_add_range_sum_bit` | `BIT` | [Point Add Range Sum](https://judge.yosupo.jp/problem/point_add_range_sum) | 384 ms / 2439 ms | 123 ms / 1017 ms | 155 ms / 1016 ms | 3.11x | 2.48x |
| `data_structure` | `point_add_range_sum_segtree` | `Segtree` | [Point Add Range Sum](https://judge.yosupo.jp/problem/point_add_range_sum) | 335 ms / 2871 ms | 154 ms / 1325 ms | 193 ms / 1409 ms | 2.18x | 1.74x |
| `data_structure` | `point_set_range_composite` | `Segtree` | [Point Set Range Composite](https://judge.yosupo.jp/problem/point_set_range_composite) | 1549 ms / 11174 ms | 203 ms / 1593 ms | 339 ms / 2230 ms | 7.62x | 4.56x |
| `data_structure` | `point_set_range_composite_tuple` | `TupleSegtree` | [Point Set Range Composite](https://judge.yosupo.jp/problem/point_set_range_composite) | 632 ms / 4679 ms | 216 ms / 1643 ms | 316 ms / 2211 ms | 2.92x | 2.00x |
| `data_structure` | `point_set_range_frequency` | `SortedSet` | [Point Set Range Frequency](https://judge.yosupo.jp/problem/point_set_range_frequency) | 748 ms / 6438 ms | 552 ms / 3643 ms | 267 ms / 2230 ms | 1.35x | 2.80x |
| `data_structure` | `predecessor_problem_bit` | `BIT` | [Predecessor Problem](https://judge.yosupo.jp/problem/predecessor_problem) | 1200 ms / 9111 ms | 650 ms / 5027 ms | 642 ms / 4813 ms | 1.85x | 1.87x |
| `data_structure` | `predecessor_problem_segtree` | `Segtree` | [Predecessor Problem](https://judge.yosupo.jp/problem/predecessor_problem) | 863 ms / 7265 ms | 512 ms / 4660 ms | 469 ms / 4129 ms | 1.69x | 1.84x |
| `data_structure` | `range_add_range_min` | `LazySegtree` | [Range Add Range Min](https://judge.yosupo.jp/problem/range_add_range_min) | 917 ms / 7518 ms | 350 ms / 2752 ms | 300 ms / 2522 ms | 2.62x | 3.05x |
| `data_structure` | `range_affine_point_get` | `LazySegtree` | [Range Affine Point Get](https://judge.yosupo.jp/problem/range_affine_point_get) | 1271 ms / 6798 ms | 550 ms / 2715 ms | 560 ms / 2485 ms | 2.31x | 2.27x |
| `data_structure` | `range_affine_range_sum` | `LazySegtree` | [Range Affine Range Sum](https://judge.yosupo.jp/problem/range_affine_range_sum) | 2078 ms / 10818 ms | 865 ms / 3619 ms | 757 ms / 3209 ms | 2.40x | 2.74x |
| `data_structure` | `range_affine_range_sum_tuple` | `TupleLazySegtree` | [Range Affine Range Sum](https://judge.yosupo.jp/problem/range_affine_range_sum) | 1864 ms / 10021 ms | 796 ms / 3625 ms | 696 ms / 3312 ms | 2.34x | 2.68x |
| `data_structure` | `range_chmin_chmax_add_range_sum` | `SegtreeBeats` | [Range Chmin Chmax Add Range Sum](https://judge.yosupo.jp/problem/range_chmin_chmax_add_range_sum) | 1008 ms / 12577 ms | 124 ms / 1591 ms | 80.6 ms / 1256 ms | 8.12x | 12.5x |
| `data_structure` | `range_kth_smallest` | `WaveletMatrix` | [Range Kth Smallest](https://judge.yosupo.jp/problem/range_kth_smallest) | 342 ms / 3075 ms | 159 ms / 1315 ms | 121 ms / 978 ms | 2.15x | 2.82x |
| `data_structure` | `range_set_range_composite` | `LazySegtree` | [Range Set Range Composite](https://judge.yosupo.jp/problem/range_set_range_composite) | 3156 ms / 22745 ms | 889 ms / 6173 ms | 1281 ms / 7092 ms | 3.55x | 2.46x |
| `data_structure` | `rectangle_sum` | `TupleSort` + `BIT` | [Rectangle Sum](https://judge.yosupo.jp/problem/rectangle_sum) | 1359 ms / 10843 ms | 219 ms / 1905 ms | 264 ms / 1631 ms | 6.19x | 5.15x |
| `data_structure` | `static_range_count_distinct` | `WaveletMatrix` | [Static Range Count Distinct](https://judge.yosupo.jp/problem/static_range_count_distinct) | 1145 ms / 5107 ms | 253 ms / 1460 ms | 231 ms / 1271 ms | 4.53x | 4.96x |
| `data_structure` | `static_range_frequency` | `MargeSortTree` | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) | 2478 ms / 11006 ms | 387 ms / 1946 ms | 354 ms / 1799 ms | 6.40x | 7.00x |
| `data_structure` | `static_range_frequency_positions` | `MargeSortTree` | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) | 792 ms / 3118 ms | 290 ms / 1429 ms | 207 ms / 1231 ms | 2.73x | 3.83x |
| `data_structure` | `static_range_frequency_tuple_sort` | `TupleSort` | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) | 786 ms / 5712 ms | 201 ms / 1651 ms | 166 ms / 1140 ms | 3.91x | 4.74x |
| `data_structure` | `static_range_frequency_wavelet_matrix` | `WaveletMatrix` | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) | 1505 ms / 3527 ms | 355 ms / 1171 ms | 353 ms / 1237 ms | 4.24x | 4.27x |
| `data_structure` | `static_range_sum` | `DisjointSparseTable` | [Static Range Sum](https://judge.yosupo.jp/problem/static_range_sum) | 344 ms / 2581 ms | 245 ms / 1727 ms | 182 ms / 1318 ms | 1.41x | 1.89x |
| `data_structure` | `static_range_sum_with_upper_bound` | `TupleSort` + `BIT` | [Static Range Sum with Upper Bound](https://judge.yosupo.jp/problem/static_range_sum_with_upper_bound) | 1704 ms / 10753 ms | 296 ms / 2230 ms | 289 ms / 1803 ms | 5.76x | 5.89x |
| `data_structure` | `staticrmq` | `SparseTable` | [Static RMQ](https://judge.yosupo.jp/problem/staticrmq) | 355 ms / 4246 ms | 173 ms / 2405 ms | 175 ms / 1836 ms | 2.05x | 2.03x |
| `graph` | `assignment` | `hungarian` | [Assignment Problem](https://judge.yosupo.jp/problem/assignment) | 140 ms / 872 ms | 118 ms / 408 ms | 111 ms / 303 ms | 1.18x | 1.26x |
| `graph` | `bipartite_independent_set` | `hopcroft_karp` | [Maximum Independent Set in a Bipartite Graph](https://judge.yosupo.jp/problem/bipartite_independent_set) | 455 ms / 1764 ms | 92.8 ms / 496 ms | 71.3 ms / 277 ms | 4.91x | 6.38x |
| `graph` | `bipartitematching` | `maxflow` | [Matching on Bipartite Graph](https://judge.yosupo.jp/problem/bipartitematching) | 3947 ms / 48422 ms | 1302 ms / 15050 ms | 774 ms / 8052 ms | 3.03x | 5.10x |
| `graph` | `bipartitematching_hopcroft_karp` | `hopcroft_karp` | [Matching on Bipartite Graph](https://judge.yosupo.jp/problem/bipartitematching) | 1019 ms / 12184 ms | 335 ms / 4064 ms | 242 ms / 2189 ms | 3.05x | 4.20x |
| `graph` | `cycle_detection_undirected` | `cycle_detect` | [Cycle Detection (Undirected)](https://judge.yosupo.jp/problem/cycle_detection_undirected) | 1031 ms / 8194 ms | 332 ms / 2738 ms | 282 ms / 2304 ms | 3.11x | 3.65x |
| `graph` | `jump_on_tree` | `LCA` + `Doubling` | [Jump on Tree](https://judge.yosupo.jp/problem/jump_on_tree) | 1202 ms / 12001 ms | 1014 ms / 8327 ms | 849 ms / 6875 ms | 1.18x | 1.42x |
| `graph` | `lca` | `LCA` | [Lowest Common Ancestor](https://judge.yosupo.jp/problem/lca) | 404 ms / 5702 ms | 282 ms / 3487 ms | 236 ms / 2764 ms | 1.43x | 1.71x |
| `graph` | `lca_euler_tour` | `EulerTour` | [Lowest Common Ancestor](https://judge.yosupo.jp/problem/lca) | 1790 ms / 20847 ms | 699 ms / 8974 ms | 592 ms / 6862 ms | 2.56x | 3.02x |
| `graph` | `minimum_spanning_tree` | `UnionFind` + `TupleSort` | [Minimum Spanning Tree](https://judge.yosupo.jp/problem/minimum_spanning_tree) | 1060 ms / 10807 ms | 170 ms / 1892 ms | 101 ms / 1315 ms | 6.24x | 10.5x |
| `graph` | `scc` | `SCC` | [Strongly Connected Components](https://judge.yosupo.jp/problem/scc) | 679 ms / 5134 ms | 407 ms / 2936 ms | 212 ms / 1545 ms | 1.67x | 3.21x |
| `graph` | `shortest_path` | `CSR` | [Shortest Path](https://judge.yosupo.jp/problem/shortest_path) | 814 ms / 8491 ms | 193 ms / 1947 ms | 172 ms / 1858 ms | 4.22x | 4.73x |
| `graph` | `tree_path_composite_sum` | `Rerooting` | [Tree Path Composite Sum](https://judge.yosupo.jp/problem/tree_path_composite_sum) | 683 ms / 5660 ms | 340 ms / 2990 ms | 213 ms / 1849 ms | 2.01x | 3.21x |
| `graph` | `unionfind` | `UnionFind` | [Unionfind](https://judge.yosupo.jp/problem/unionfind) | 122 ms / 1395 ms | 48.3 ms / 478 ms | 32.9 ms / 326 ms | 2.53x | 3.71x |
| `graph` | `unionfind_with_potential` | `PotentialUnionFind` | [Unionfind with Potential](https://judge.yosupo.jp/problem/unionfind_with_potential) | 200 ms / 2372 ms | 51.4 ms / 592 ms | 43.0 ms / 474 ms | 3.89x | 4.64x |
| `graph` | `vertex_add_path_sum_euler_tour` | `EulerTour` | [Vertex Add Path Sum](https://judge.yosupo.jp/problem/vertex_add_path_sum) | 3067 ms / 28518 ms | 879 ms / 8472 ms | 776 ms / 6954 ms | 3.49x | 3.95x |
| `graph` | `vertex_add_subtree_sum` | `VertexAddSubtreeSum` | [Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/vertex_add_subtree_sum) | 270 ms / 2012 ms | 207 ms / 1334 ms | 215 ms / 1295 ms | 1.30x | 1.26x |
| `graph` | `vertex_add_subtree_sum_euler_tour` | `EulerTourOrder` + `BIT` | [Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/vertex_add_subtree_sum) | 757 ms / 5704 ms | 337 ms / 2433 ms | 401 ms / 2565 ms | 2.25x | 1.89x |
| `math` | `binomial_coefficient_prime_mod` | `modComb` | [Binomial Coefficient (Prime Mod)](https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod) | 727 ms / 8614 ms | 427 ms / 4099 ms | 422 ms / 3901 ms | 1.70x | 1.72x |
| `math` | `binomial_coefficient_prime_mod_small_k` | `modComb` | [Binomial Coefficient (Prime Mod)](https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod) | 764 ms / 9819 ms | 446 ms / 4236 ms | 408 ms / 3977 ms | 1.71x | 1.87x |
| `math` | `bitwise_and_convolution` | `mobius` | [Bitwise And Convolution](https://judge.yosupo.jp/problem/bitwise_and_convolution) | 787 ms / 2809 ms | 114 ms / 501 ms | 115 ms / 410 ms | 6.88x | 6.84x |
| `math` | `convolution_mod` | `FFT` | [Convolution](https://judge.yosupo.jp/problem/convolution_mod) | 1060 ms / 17939 ms | 233 ms / 5084 ms | 217 ms / 3873 ms | 4.55x | 4.88x |
| `math` | `enumerate_primes` | `factorization` | [Enumerate Primes](https://judge.yosupo.jp/problem/enumerate_primes) | 2260 ms / 9079 ms | 674 ms / 2574 ms | 553 ms / 2363 ms | 3.35x | 4.09x |
| `math` | `enumerate_primes_eratosthenes` | `factorization` | [Enumerate Primes](https://judge.yosupo.jp/problem/enumerate_primes) | 1940 ms / 8806 ms | 562 ms / 2450 ms | 600 ms / 2389 ms | 3.45x | 3.24x |
| `math` | `enumerate_primes_spf` | `factorization` | [Enumerate Primes](https://judge.yosupo.jp/problem/enumerate_primes) | 2204 ms / 8954 ms | 598 ms / 2530 ms | 629 ms / 2422 ms | 3.68x | 3.50x |
| `math` | `gcd_convolution` | `PIE` | [Gcd Convolution](https://judge.yosupo.jp/problem/gcd_convolution) | 1563 ms / 13138 ms | 462 ms / 4104 ms | 276 ms / 2400 ms | 3.38x | 5.65x |
| `math` | `lcm_convolution` | `PIE` | [Lcm Convolution](https://judge.yosupo.jp/problem/lcm_convolution) | 1054 ms / 9369 ms | 262 ms / 2352 ms | 223 ms / 1764 ms | 4.02x | 4.72x |
| `math` | `matrix_product` | `MatrixPower` | [Matrix Product](https://judge.yosupo.jp/problem/matrix_product) | 1652 ms / 6527 ms | 207 ms / 1091 ms | 332 ms / 1207 ms | 8.00x | 4.98x |
| `math` | `pow_of_matrix` | `MatrixPower` | [Pow of Matrix](https://judge.yosupo.jp/problem/pow_of_matrix) | 1136 ms / 17439 ms | 108 ms / 2207 ms | 136 ms / 2257 ms | 10.5x | 8.37x |
| `math` | `pow_of_matrix_vec` | `MatrixPower` | [Pow of Matrix](https://judge.yosupo.jp/problem/pow_of_matrix) | 975 ms / 15945 ms | 195 ms / 3515 ms | 190 ms / 3269 ms | 5.01x | 5.13x |
| `math` | `primality_test` | `factorization` | [Primality Test](https://judge.yosupo.jp/problem/primality_test) | 425 ms / 1499 ms | 307 ms / 633 ms | 300 ms / 533 ms | 1.38x | 1.42x |
| `math` | `sort_points_by_argument` | `AngularSort` + `CmpSort` | [Sort Points by Argument](https://judge.yosupo.jp/problem/sort_points_by_argument) | 459 ms / 5546 ms | 68.5 ms / 1029 ms | 62.9 ms / 810 ms | 6.71x | 7.30x |
| `string` | `longest_common_substring` | `SuffixArray` | [Longest Common Substring](https://judge.yosupo.jp/problem/longest_common_substring) | 385 ms / 4038 ms | 154 ms / 1722 ms | 105 ms / 1059 ms | 2.50x | 3.67x |
| `string` | `longest_common_substring_rollinghash` | `RollingHash` | [Longest Common Substring](https://judge.yosupo.jp/problem/longest_common_substring) | 3478 ms / 23312 ms | 938 ms / 6152 ms | 1450 ms / 9193 ms | 3.71x | 2.40x |
| `string` | `number_of_substrings` | `SuffixArray` | [Number of Substrings](https://judge.yosupo.jp/problem/number_of_substrings) | 220 ms / 2375 ms | 88.7 ms / 979 ms | 43.4 ms / 501 ms | 2.48x | 5.07x |
| `string` | `suffixarray` | `SuffixArray` | [Suffix Array](https://judge.yosupo.jp/problem/suffixarray) | 526 ms / 9337 ms | 92.3 ms / 1911 ms | 48.9 ms / 997 ms | 5.70x | 10.8x |
| `string` | `zalgorithm` | `Z_algo` | [Z Algorithm](https://judge.yosupo.jp/problem/zalgorithm) | 268 ms / 5159 ms | 39.5 ms / 753 ms | 21.4 ms / 349 ms | 6.80x | 12.5x |
| `techniques` | `longest_increasing_subsequence` | `Segtree` + `Compression` | [Longest Increasing Subsequence](https://judge.yosupo.jp/problem/longest_increasing_subsequence) | 1423 ms / 10530 ms | 301 ms / 2576 ms | 189 ms / 1694 ms | 4.73x | 7.55x |
| `techniques` | `static_range_inversions_query` | `BIT` + `Compression` | [Static Range Inversions Query](https://judge.yosupo.jp/problem/static_range_inversions_query) | 2244 ms / 10078 ms | 1163 ms / 4566 ms | 1236 ms / 4610 ms | 1.93x | 1.82x |
| `techniques` | `static_range_mode_query` | `Compression` | [Static Range Mode Query](https://judge.yosupo.jp/problem/static_range_mode_query) | 376 ms / 1400 ms | 117 ms / 602 ms | 81.7 ms / 348 ms | 3.20x | 4.60x |
| `techniques` | `two_sat` | `2-SAT` | [2 Sat](https://judge.yosupo.jp/problem/two_sat) | 613 ms / 4999 ms | 257 ms / 2143 ms | 107 ms / 1166 ms | 2.38x | 5.73x |
