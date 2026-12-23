# problem: https://judge.yosupo.jp/problem/enumerate_primes
# include: algorithm_library/codon/math/factorization.py


def main():
    nab = ms()
    N, A, B = nab[0], nab[1], nab[2]
    # 最小素因数表は N 以下の整数をすべて持つ。大きいケースは奇数だけの篩を使う。
    if N <= 1_000_000:
        factors = init_factorization(N)
        primes = [i for i in range(2, N + 1) if factors[i] == i]
    else:
        primes = res_primeList(N)
    selected = primes[B::A]
    sys.stdout.write(f"{len(primes)} {len(selected)}\n")
    sys.stdout.write(" ".join(str(x) for x in selected) + "\n")


if __name__ == "__main__":
    main()
