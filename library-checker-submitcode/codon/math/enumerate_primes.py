# problem: https://judge.yosupo.jp/problem/enumerate_primes
# include: algorithm_library/codon/math/factorization.py


def main():
    nab = ms()
    N, A, B = nab[0], nab[1], nab[2]
    primes = res_primeList(N)
    selected = primes[B::A]
    sys.stdout.write(f"{len(primes)} {len(selected)}\n")
    sys.stdout.write(" ".join(str(x) for x in selected) + "\n")


if __name__ == "__main__":
    main()
