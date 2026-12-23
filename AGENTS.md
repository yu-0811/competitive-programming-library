# 検証方針

- 通常の動作確認はPyPyのみでよい
- ライブラリの動作確認は、`library-checker-submitcode` の提出コードを使い、Library Checker の公式ケースだけで行う。
- `library-checker-submitcode/generate.py` が生成する `library-checker-submitcode/**/*.test.py` を提出用と検証用で兼用する。`tests` ディレクトリや重複する検証コードは作らない。
- 独自の単体テスト、乱数テスト、回帰テストなどの補助テストは不要。リポジトリに追加・保存しない。
- PyPy / Codon / C++ のローカルベンチマークと結果表・HTML ダッシュボードは `library-checker-submitcode/benchmark/` で管理する。それ以外の一時的な調査用スクリプトや出力は `/tmp` などリポジトリ外に置き、リポジトリ内には残さない。
- ライブラリや提出コードを変更したら `python3 library-checker-submitcode/generate.py` で生成物を更新し、`python3 library-checker-submitcode/generate.py --check` で整合性を確認する。
