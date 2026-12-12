## graph

- EulerTourOrder.py
    - 反復 DFS で行きがけ順と部分木の半開区間を O(N) で構築
    - [使い方](documents/algo_library/graph/EulerTourOrder.md)

## string

- RollingHash.py
    - 文字列 S の任意の区間 [l1,r1) と [l2,r2) が一致しているか判定
        - [l2,r2) を反転させたものとの一致判定なども可能

- changeable_RollingHash.py
    - 文字列 S の任意の区間 [l1,r1) と [l2,r2) が一致しているか判定
    - 文字列の 1 文字変更クエリにも対応

- SuffixArray.py
    - 文字列 S の連続部分文字列の中に文字列 T が何個あるかを求める
    - 文字列 S の連続部分文字列のうち相異なるものの数を求める

- Z_algo.py
    - S[0,|S|) と S[i,|S|) の共通接頭辞の長さを求める

## math
### 幾何
- AngularSort.py
    - 比較関数 `compare` による偏角ソート。`cmp_sort(A, compare)` で利用
    - 2点 p1, p2 が原点から見て同じ偏角（同じ方向）にあるか判定する

- geometry.py
    - (x1,y1) - (x2,y2) の正規化ベクトルを返す
    - (x0,y0) - (x1,y1) を通る直線の上に (px,py) があるか判定
    - 2点 (x0, y0), (x1, y1) を通る直線 ax + by + c = 0 の (a, b, c) を返す
    - 始点(sx, sy) → 終点(gx, gy) を速さ v で動くとき、t 秒後の位置を返す

- line.py
    - 点 p が直線 l 上にあるか
    - 点 p が線分 l 上にあるか
    - 点 p から直線 l へ下ろした垂線の足
    - 点 p を直線 l に関して対称移動した点
    - 点 p と直線 l の距離
    - 点 p と線分 l の距離
    - 2直線が平行か
    - 2直線が直交するか
    - 2直線の交点
    - 2線分が交差するか
    - 2線分間の距離

- circle.py
    - 直線 L と円 C の交点
    - 2円 C1, C2 の交点
    - 点 P から円 C へ引いた 2 本の接線の接点
    - 2円 C1, C2 の共通接線

- geometry3d.py
    - 3次元点・ベクトルの四則演算、内積、外積、スカラー三重積
    - 直線・線分・平面の交差判定、射影、反射、距離
    - 球と直線・線分・平面・球の交差
    - 三角形面積、四面体体積、軸回り回転

- Polygon.py
    - 多角形 q と点 p の内外判定

- Truangle.py
    - 3点を頂点とする三角形の面積を求める

### 整数
- extGCD.py
    - ax + by = gcd(a,b) を満たす (x,y) を求める
    - ax ≡ 1 (mod m) を満たす x (a の逆元) を求める 
    - ax ≡ b (mod m) を満たす x を求める
    - x ≡ B[i] (mod M[i]) を満たす x ≡ r (mod lcm(M)) を求める

- modDiv.py
    - P/Q mod m
    - R 以下で r ≡ x (mod m) を満たす最大の整数 x を求める
    - L 以上で r ≡ x (mod m) を満たす最小の整数 x を求める

- modComb.py
    - 必要なクラスだけ写経する。以下の 2 種類は素数 mod 用（前計算の上限 < mod）
    - 前計算 O(n + log mod)、クエリ O(1) で nCk, nHk を求める
    - 前計算 O(k + log mod)、クエリ O(min(k, n-k)) で nCk を求める（n >= mod も可）
    - 任意 mod (素数でなくていい) で mod 上の nCk を O(N^2) で求める (パスカルの三角形)

- factorization.py
    - 64 ビット整数の決定的 Miller–Rabin 素数判定は、1 回につき O(k log n) 回の剰余乗算（基数は最大 7 個）
    - 最小素因数表の前計算は時間 O(N log log N)、空間 O(N)。各整数 x（1 ≤ x ≤ N）の分解は最悪 O(log x)
    - エラトステネスの篩 O(N log log N)
    - M 以下の素数を O(M log log M) で列挙

- PIE.py
    - クエリの引数の最大値を N として前処理 O(N)、整数 n の素因数分解クエリを O(log n)、約数列挙クエリを O(n^(1/3))

- mobius.py
    - 高速メビウス変換

- FFT.py

- MatrixPower.py
    - 行列 A,B の積を返す
    - 行列 A の累乗 A^K

## data_structure

- TupleHeap.py / PackedTupleHeap.py
    - TupleHeap はタプルの先頭 k 成分だけを比較する最小ヒープ。後続のデータは比較しない
    - PackedTupleHeap は整数タプルの全成分を符号化して比較する最小ヒープ
    - [使い方・計算量・Library Checker での確認](documents/algo_library/data_structure/TupleHeap.md)

## techniques

- TupleSort.py
    - 2・3要素タプルを先頭 k 成分の辞書順で安定ソート。整数キーは PyPy 向けの基数ソートで処理
    - [使い方・PyPy での速度測定](documents/algo_library/techniques/TupleSort.md)

- CmpSort.py
    - 任意の比較関数を直接渡せる安定ソート。入力リストを並べ替えて返す
    - [使い方・PyPy での速度測定](documents/algo_library/techniques/CmpSort.md)
