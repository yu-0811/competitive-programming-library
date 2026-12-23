# problem: https://judge.yosupo.jp/problem/number_of_substrings
# include: algorithm_library/codon/string/SuffixArray.py


def main():
    S = input()
    sa = suffix_array(S)
    n = len(S)
    ans = n * (n + 1) // 2 - sum(lcp_array(S, sa))
    sys.stdout.write(f"{ans}\n")


if __name__ == "__main__":
    main()
