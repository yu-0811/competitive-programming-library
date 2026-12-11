# 入出力と共通定数は template.py を先に貼る。


# ハッシュ可能な位置引数のタプル型と戻り値の型を指定する。
def cache(f, Key: type, Value: type):
    memo: dict[Key, Value] = {}

    def call(*args):
        if args not in memo:
            memo[args] = f(*args)
        return memo[args]

    return call
