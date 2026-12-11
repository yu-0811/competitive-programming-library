# template.py の bit_length を使う。
class DisjointSparseTable:
    def __init__(self, arr, op):
        """
        arr: 配列
        op: 演算 (結合律を満たすこと)
        """
        self.n = n = len(arr)
        self.arr = arr[:]
        self.op = op

        self.max_k = bit_length(n)
        self.table = [list(arr) for _ in range(self.max_k)]

        # レベル 0 は左右とも幅 1 なので、元の値をそのまま使う。
        for k, row in enumerate(self.table[1:], 1):
            half = 1 << k
            for start in range(0, n, 2 * half):
                mid = min(start + half, n)
                end = min(start + 2 * half, n)
                # 左半分の接尾辞と右半分の接頭辞を、順序を保って累積する。
                for i in range(mid - 2, start - 1, -1):
                    row[i] = op(arr[i], row[i + 1])
                for i in range(mid + 1, end):
                    row[i] = op(row[i - 1], arr[i])

    def query(s, l, r):
        assert 0 <= l < r <= s.n
        if r - l == 1:
            return s.arr[l]

        # クエリに答えるために使うレベル k を求める
        k = bit_length(l ^ (r - 1)) - 1
        row = s.table[k]
        return s.op(row[l], row[r - 1])
