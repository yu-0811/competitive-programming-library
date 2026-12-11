# template.py の bit_length を使う。
# メモリ使用量に注意


class SparseTable2D:
    def __init__(self, grid, op):
        """
        grid: 空でない2次元配列
        op: 演算 (結合則、可換性、冪等性が必要)
        構築・空間: O(H * W * logH * logW), クエリ: O(1)
        """
        self.op = op
        self.H = len(grid)
        self.W = len(grid[0])
        self.K = bit_length(self.H)
        self.L = bit_length(self.W)

        # table[k][l][i][j]: 左上 (i, j)、高さ 2^k、幅 2^l の矩形
        # 各段は矩形が収まる位置だけ保持する
        self.table = table = [[[row[:] for row in grid]]]

        for l in range(1, self.L):
            half = 1 << (l - 1)
            table[0].append([[op(a, b) for a, b in zip(row, row[half:])] for row in table[0][-1]])
        for k in range(1, self.K):
            half = 1 << (k - 1)
            table.append(
                [
                    [[op(a, b) for a, b in zip(top, bottom)] for top, bottom in zip(prev, prev[half:])]
                    for prev in table[-1]
                ]
            )

    def query(self, r1, c1, r2, c2):
        """
        (r1, c1) を左上, (r2, c2) を右下とする閉区間矩形の演算結果を返す
        0 <= r1 <= r2 < H, 0 <= c1 <= c2 < W
        """
        assert 0 <= r1 <= r2 < self.H
        assert 0 <= c1 <= c2 < self.W

        k = bit_length(r2 - r1 + 1) - 1
        l = bit_length(c2 - c1 + 1) - 1
        rows = self.table[k][l]
        top = rows[r1]
        bottom = rows[r2 - (1 << k) + 1]
        c2 = c2 - (1 << l) + 1
        op = self.op
        return op(op(top[c1], top[c2]), op(bottom[c1], bottom[c2]))
