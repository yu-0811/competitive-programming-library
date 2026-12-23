# problem: https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod
# include: algorithm_library/codon/math/modComb.py


def main():
    tm = ms()
    T, m = tm[0], tm[1]
    queries: list[tuple[int, int]] = []
    max_n = 0
    for _ in range(T):
        nk = ms()
        n, k = nk[0], nk[1]
        queries.append((n, k))
        if n > max_n:
            max_n = n
    comb = Comb(max_n, m)
    ans = [str(comb.C(n, k)) for n, k in queries]
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
