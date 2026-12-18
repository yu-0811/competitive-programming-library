既出問題の改変、没問題などの格納場所

- [Path XOR（根から頂点へ）](path-xor-root-to-vertex/)

## 解答のテスト

リポジトリのルートから、問題名と解答ファイルを指定します。

```bash
pypy3 problem/judge.py path-xor-root-to-vertex main.py
pypy3 problem/judge.py path-xor-root-to-vertex main.cpp --case 'sample_*'
pypy3 problem/judge.py path-xor-root-to-vertex ./a.out --case chain_mixed --case deep_branches --timeout 5
```

問題名の代わりにディレクトリのパスも指定できます。省略するとカレントディレクトリを使います。解答ファイルの相対パスは実行場所が基準です。

```bash
cd problem/path-xor-root-to-vertex
pypy3 ../judge.py main.py
```

Python は PyPy で実行します。C++ は `g++ -std=c++20 -O2` で一時ディレクトリにコンパイルします。実行ファイルも直接指定できます。

各ケースの判定（AC・WA・RE・TLE）と実行時間、最後に判定別の件数を表示します。全件 AC のときだけ終了コードが 0 になります。

- 制限時間は既定で 1 ケースあたり 2 秒です。プロセスの起動を含む実時間で判定し、コンパイル時間は含めません。
- 標準出力と期待出力を空白・改行で区切り、各トークンを順に完全一致で比較します。浮動小数点の誤差や複数の正解には対応していません。
- メモリ制限やサンドボックスは設けていません。信頼できる解答のみ実行してください。

## 問題の追加

`problem/` 直下に問題ごとのディレクトリを作り、入力と期待出力を同じ名前で配置します。ジャッジへの登録は不要です。

```text
problem/
├── judge.py
└── example/
    ├── README.md
    ├── in/
    │   ├── sample_1.in
    │   └── max.in
    └── out/
        ├── sample_1.out
        └── max.out
```
