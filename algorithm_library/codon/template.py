# library: https://github.com/yu-0811/competitive-programming-library
import sys


def bit_length(n: int) -> int:
    return 64 - abs(n).__ctlz__()


stdin_lines = iter(sys.stdin)


def readline() -> str:
    return next(stdin_lines, "")


def input() -> str:
    return readline().rstrip()


def ii() -> int:
    return int(input())


def ms() -> list[int]:
    return list(map(int, readline().split()))


def li() -> list[int]:
    return ms()


inf = 10**18
mod = 998244353
