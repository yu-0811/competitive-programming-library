# template.py の bit_length を使う。
def doubling(nxt: list[int], max_steps: int) -> list[list[int]]:
    """dp[i][v] に v から 2**i 回遷移した先を格納する。"""
    dp = [nxt[:]]
    for _ in range(1, bit_length(max_steps)):
        prev = dp[-1]
        dp.append([prev[v] for v in prev])
    return dp


def query(dp: list[list[int]], v: int, k: int) -> int:
    """v から k 回遷移した先を返す。"""
    while k:
        v = dp[k.__cttz__()][v]
        k &= k - 1
    return v
