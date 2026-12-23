# Codon ライブラリ

AtCoder の Codon 0.19.3 向けです。手で提出コードを作る場合は、`template.py`、必要なライブラリ、解答コードの順に貼り合わせます。依存するスニペットは各ファイルの冒頭に記載しています。

```sh
codon build --release -o a.out Main.py
```

`Mos_algorithm.py` には、両端の追加・削除と回答取得を行う関数を渡します。

文字列の位置はバイト単位です。整数演算の基本型は 64 ビットの `int` で、ハッシュや剰余乗算など中間値に幅が必要な箇所では固定幅の広い整数型を使っています。

## ライブラリの使い分け

- 静的な配列で特定の値の出現回数を数えるなら、`MargeSortTree.py` の `range_frequency(data)` が返す関数を `count(l, r, x)` として使えます。値域を指定するなら `MergeSortTree.query_range(l, r, a, b)` で、添字が `[l, r)`、値が `[a, b)` の要素を数えます。順位も必要なら `WaveletMatrix` が使えます。
- `SortedSet` と `SortedMultiset` は順位検索にバケット長の Fenwick Tree を使います。バケット数を B とすると、初回とバケット分割・削除直後の構築は O(B)、構築後の順位検索は O(log N) です。
- `MatrixPower.py` の法は正の整数です。負の要素も扱い、結果は `[0, mod)` にそろえます。法が 2 の 30 乗以下なら 4 項ずつ積和をまとめ、それを超える場合は中間値に `Int[128]` を使います。
