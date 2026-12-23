# library: https://github.com/yu-0811/competitive-programming-library
import sys
import internal.gc as _tpl_gc
from C import read(int, Ptr[byte], int) -> int as _tpl_read


def bit_length(n: int) -> int:
    return 64 - abs(n).__ctlz__()


_TPL_BUF_CAP = 1 << 18
_tpl_buf = Ptr[byte](_TPL_BUF_CAP)
_tpl_pos = 0
_tpl_end = 0


def _tpl_refill() -> int:
    global _tpl_pos, _tpl_end
    n = _tpl_read(0, _tpl_buf, _TPL_BUF_CAP)
    _tpl_pos = 0
    _tpl_end = n if n > 0 else 0
    return _tpl_end


def _tpl_copy_str(ptr: Ptr[byte], length: int) -> str:
    if length == 0:
        return ""
    out = _tpl_gc.alloc_atomic(length)
    str.memcpy(out, ptr, length)
    return str(out, length)


def readline() -> str:
    global _tpl_pos, _tpl_end
    chunks: list[str] = []
    buf = _tpl_buf
    while True:
        p = _tpl_pos
        e = _tpl_end
        if p >= e:
            e = _tpl_refill()
            if e == 0:
                break
            p = 0
        start = p
        while p < e:
            if buf[p] == byte(10):
                p += 1
                _tpl_pos = p
                seg = _tpl_copy_str(buf + start, p - start)
                if not chunks:
                    return seg
                chunks.append(seg)
                return "".join(chunks)
            p += 1
        _tpl_pos = e
        chunks.append(_tpl_copy_str(buf + start, e - start))
    return "".join(chunks) if chunks else ""


def input() -> str:
    return readline().rstrip()


def ii() -> int:
    global _tpl_pos, _tpl_end
    buf = _tpl_buf
    p = _tpl_pos
    e = _tpl_end
    while True:
        while p < e and int(buf[p]) <= 32:
            p += 1
        if p < e:
            break
        e = _tpl_refill()
        if e == 0:
            return 0
        p = 0
    neg = False
    c0 = int(buf[p])
    if c0 == 45:
        neg = True
        p += 1
    elif c0 == 43:
        p += 1
    val = u64(0)
    while True:
        while p < e:
            c = int(buf[p])
            if c <= 32:
                while True:
                    while p < e:
                        c2 = int(buf[p])
                        p += 1
                        if c2 == 10:
                            _tpl_pos = p
                            return int(-val) if neg else int(val)
                    e = _tpl_refill()
                    if e == 0:
                        _tpl_pos = 0
                        return int(-val) if neg else int(val)
                    p = 0
            val = val * u64(10) + u64(c - 48)
            p += 1
        e = _tpl_refill()
        if e == 0:
            _tpl_pos = 0
            return int(-val) if neg else int(val)
        p = 0


def ms() -> list[int]:
    global _tpl_pos, _tpl_end
    res = List[int](4)
    buf = _tpl_buf
    p = _tpl_pos
    e = _tpl_end
    while True:
        while p < e:
            c = int(buf[p])
            if c == 10:
                _tpl_pos = p + 1
                return res
            if c > 32:
                break
            p += 1
        if p >= e:
            e = _tpl_refill()
            if e == 0:
                _tpl_pos = 0
                return res
            p = 0
            continue
        neg = False
        c0 = int(buf[p])
        if c0 == 45:
            neg = True
            p += 1
            if p >= e:
                e = _tpl_refill()
                if e == 0:
                    _tpl_pos = 0
                    return res
                p = 0
        elif c0 == 43:
            p += 1
            if p >= e:
                e = _tpl_refill()
                if e == 0:
                    _tpl_pos = 0
                    return res
                p = 0
        val = u64(0)
        while True:
            while p < e:
                c = int(buf[p])
                if c <= 32:
                    res.append(int(-val) if neg else int(val))
                    break
                val = val * u64(10) + u64(c - 48)
                p += 1
            else:
                e = _tpl_refill()
                if e == 0:
                    res.append(int(-val) if neg else int(val))
                    _tpl_pos = 0
                    return res
                p = 0
                continue
            break


def li() -> list[int]:
    return ms()


inf = 10**18
mod = 998244353
