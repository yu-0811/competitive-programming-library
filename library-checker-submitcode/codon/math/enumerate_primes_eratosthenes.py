# problem: https://judge.yosupo.jp/problem/enumerate_primes
# include: algorithm_library/codon/math/factorization.py


def main():
    nab = ms()
    N, A, B = nab[0], nab[1], nab[2]
    # bool の表を返す版は小さいケース、奇数だけの篩は大きいケースに使う。
    if N <= 1_000_000:
        primes, isprime = eratosthenes(N)
        count = 0
        for flag in isprime:
            if flag:
                count += 1
    else:
        primes = res_primeList(N)
        count = len(primes)
    selected = primes[B::A]
    sys.stdout.write(f"{count} {len(selected)}\n")
    sys.stdout.write(" ".join(str(x) for x in selected) + "\n")


if __name__ == "__main__":
    main()
