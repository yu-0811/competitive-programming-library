"""問題の入力と期待出力を in/ と out/ に生成する。"""

from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent
MAX_N = 300_000


def cases():
    yield "sample_1", "1101", [1, 1, 2]
    yield "sample_2", "1101011011", [1, 1, 2, 2, 3, 4, 4, 7, 7]
    for bits in ("00", "01", "10", "11"):
        yield f"min_{bits}", bits, [1]

    yield "leading_zeros", "000010110101", [1, 2, 3, 4, 4, 5, 7, 6, 8, 8, 9]
    yield "cancel", "001100", [1, 1, 2, 3, 4]
    yield "carry", "101111110111111111", range(1, 18)
    yield "modulo", "10110100" * 10, range(1, 80)

    rng = Random(919)

    def bits_for(n):
        return "".join(rng.choices("01", k=n))

    n = MAX_N
    yield "star", bits_for(n), [1] * (n - 1)
    yield "binary", "1" * (n - 1), [v // 2 for v in range(2, n)]
    yield "random_tree", bits_for(n), [rng.randrange(1, v) for v in range(2, n + 1)]
    yield "chain_ones", "1" * n, range(1, n)
    yield "chain_mixed", "1" + bits_for(n - 1), range(1, n)

    # 長い幹の途中からも枝を伸ばし、深い位置での分岐と繰り上がりを混ぜる。
    m = n // 2
    parents = list(range(1, m))
    parents.extend(rng.randrange(m // 2, v) for v in range(m + 1, n + 1))
    yield "deep_branches", bits_for(m) + "1" * m, parents


def answer(bits, parents):
    children = [[] for _ in bits]
    for v, p in enumerate(parents, 1):
        children[p - 1].append(v)

    # DFS 順に直前のパスの末尾を削り、共通部分の二進数を再利用する。
    stack = [(0, 0)]
    value = length = result = 0
    while stack:
        v, depth = stack.pop()
        value >>= length - depth
        value = (value << 1) | int(bits[v])
        length = depth + 1
        result ^= value + 1
        stack.extend((u, length) for u in children[v])
    return result % 998244353


if __name__ == "__main__":
    for folder in ("in", "out"):
        (ROOT / folder).mkdir(exist_ok=True)
    for name, bits, parents in cases():
        data = f"{len(bits)}\n{bits}\n{' '.join(map(str, parents))}\n"
        (ROOT / "in" / f"{name}.in").write_text(data)
        (ROOT / "out" / f"{name}.out").write_text(f"{answer(bits, parents)}\n")
