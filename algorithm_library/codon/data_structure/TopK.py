# SortedMultiset.py と併用する。
class SumTopK:
    # 長さ N の配列 A の大きい方からK個の和を高速に管理する
    def __init__(self, N, A, K):
        self.A = A
        self.K = K
        values = sorted(A)
        self.ok = SortedMultiset(values[N - K:])  # 使うやつ
        self.ng = SortedMultiset(values[:N - K])  # 使わないやつ
        self.ans = sum(values[N - K:])  # 大きい方からK個の和

    def add(self, y):  # どこかの値がyに変わる
        self.ok.add(y)
        self.ans += y
        if len(self.ok) > self.K:
            yy = self.ok.pop(0)
            self.ans -= yy
            self.ng.add(yy)

    def DEL(self, y):  # yを削除する
        if len(self.ok) and y >= self.ok[0]:
            self.ok.discard(y)
            self.ans -= y
            if len(self.ng):
                yy = self.ng.pop()
                self.ok.add(yy)
                self.ans += yy
        else:
            self.ng.discard(y)

    def update(self, x, y):  # A[x]をyに更新し、K個の和を返す
        self.add(y)
        self.DEL(self.A[x])
        self.A[x] = y
        return self.ans
