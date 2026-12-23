# problem: https://judge.yosupo.jp/problem/binomial_coefficient_prime_mod
# include: algorithm_library/codon/math/modComb.py


def main():
    tm = ms()
    T, m = tm[0], tm[1]
    queries: list[tuple[int, int]] = []
    N = 0
    for _ in range(T):
        nk = ms()
        n, k = nk[0], nk[1]
        queries.append((n, k))
        if n > N:
            N = n
    limit = min(N, 64)
    small = SmallComb(limit, m)
    table = Comb(N, m)
    ans: list[str] = []
    for n, k in queries:
        # 小さい k の版は O(k)。大きい k の公式ケースには階乗表を使う。
        if not 0 <= k <= n or min(k, n - k) <= limit:
            answer = small.nCk(n, k)
        else:
            answer = table.H(n - k + 1, k)
        ans.append(str(answer))
    if ans:
        sys.stdout.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
