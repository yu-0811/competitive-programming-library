# 線形篩と約数・倍数に関する包除


class PIE:
    def __init__(self, MAX):
        """
        初期化 : O(MAX)
        """
        self.MAX = MAX
        self.isprime = ip = [False] * (MAX + 1)
        self.mebius = mu = [0] * (MAX + 1)  # メビウス関数
        self.min_factor = f = [0] * (MAX + 1)  # 最小の素因数
        f[1] = mu[1] = 1
        primes = []
        for i in range(2, MAX + 1):
            if not f[i]:
                f[i] = i
                ip[i] = True
                mu[i] = -1
                primes.append(i)
            p, m = f[i], mu[i]
            for q in primes:
                j = i * q
                if j > MAX:
                    break
                f[j] = q
                if q == p:
                    break
                mu[j] = -m
        self.primes = primes

    def prime_factors(self, n):
        """
        素因数分解: (素因数, 指数) のリストを返す
        O(log n)
        """
        f = self.min_factor
        res = []
        while n > 1:
            p, e = f[n], 0
            while f[n] == p:
                e += 1
                n //= p
            res.append((p, e))
        return res

    def divisors(self, n):
        """
        約数列挙: n の約数をすべてリストで返す
        O(d(n)) (d(n): n の約数の個数, d(n) < O(n^(1/3)))
        """
        f = self.min_factor
        res = [1]
        while n > 1:
            p = f[n]
            e = 0
            while f[n] == p:
                e += 1
                n //= p
            for i in range(len(res) * e):
                res.append(res[i] * p)
        return res

    # 以下の変換は 1-indexed の配列を直接更新する。a[0] は使わない。
    # n = len(a) - 1 として O(n log log n)。途中の和や差が型に収まること。
    def multiple_zeta(self, a):
        """各 a[i] を i の倍数 j に対する a[j] の総和に置き換える。"""
        n = len(a) - 1
        assert 0 <= n <= self.MAX
        for p in self.primes:
            if p > n:
                break
            # 降順に足すと i*p, i*p**2, ... の寄与が一度に伝わる。
            for i in range(n // p, 0, -1):
                a[i] += a[i * p]

    def multiple_mobius(self, a):
        """multiple_zeta の逆変換。"""
        n = len(a) - 1
        assert 0 <= n <= self.MAX
        for p in self.primes:
            if p > n:
                break
            for i in range(1, n // p + 1):
                a[i] -= a[i * p]

    def divisor_zeta(self, a):
        """各 a[i] を i の約数 j に対する a[j] の総和に置き換える。"""
        n = len(a) - 1
        assert 0 <= n <= self.MAX
        for p in self.primes:
            if p > n:
                break
            for i in range(1, n // p + 1):
                a[i * p] += a[i]

    def divisor_mobius(self, a):
        """divisor_zeta の逆変換。"""
        n = len(a) - 1
        assert 0 <= n <= self.MAX
        for p in self.primes:
            if p > n:
                break
            for i in range(n // p, 0, -1):
                a[i * p] -= a[i]
