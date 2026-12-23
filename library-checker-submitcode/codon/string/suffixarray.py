# problem: https://judge.yosupo.jp/problem/suffixarray
# include: algorithm_library/codon/string/SuffixArray.py


def main():
    S = input()
    sa = suffix_array(S)
    sys.stdout.write(" ".join(str(x) for x in sa) + "\n")


if __name__ == "__main__":
    main()
