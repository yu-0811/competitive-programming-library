def megru_bisect(ng: int, ok: int, judge):

    while abs(ok - ng) > 1:
        mid = ng + (ok - ng) // 2
        if judge(mid):  # 条件を満たすなら
            ok = mid
        else:
            ng = mid

    return ng, ok
