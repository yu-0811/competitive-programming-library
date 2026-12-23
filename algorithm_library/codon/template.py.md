---
data:
  _extendedDependsOn: []
  _extendedRequiredBy: []
  _extendedVerifiedWith: []
  _isVerificationFailed: false
  _pathExtension: py
  _verificationStatusIcon: ':warning:'
  attributes:
    links:
    - https://github.com/yu-0811/competitive-programming-library
  bundledCode: "Traceback (most recent call last):\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/documentation/build.py\"\
    , line 71, in _render_source_code_stat\n    bundled_code = language.bundle(stat.path,\
    \ basedir=basedir, options={'include_paths': [basedir]}).decode()\n          \
    \                  ^^^^^^\n  File \"/opt/hostedtoolcache/PyPy/3.11.17/x64/lib/pypy3.11/site-packages/onlinejudge_verify/languages/python.py\"\
    , line 96, in bundle\n    raise NotImplementedError\nNotImplementedError\n"
  code: "# library: https://github.com/yu-0811/competitive-programming-library\nimport\
    \ sys\nimport internal.gc as _tpl_gc\nfrom C import read(int, Ptr[byte], int)\
    \ -> int as _tpl_read\n\n\ndef bit_length(n: int) -> int:\n    return 64 - abs(n).__ctlz__()\n\
    \n\n_TPL_BUF_CAP = 1 << 18\n_tpl_buf = Ptr[byte](_TPL_BUF_CAP)\n_tpl_pos = 0\n\
    _tpl_end = 0\n\n\ndef _tpl_refill() -> int:\n    global _tpl_pos, _tpl_end\n \
    \   n = _tpl_read(0, _tpl_buf, _TPL_BUF_CAP)\n    _tpl_pos = 0\n    _tpl_end =\
    \ n if n > 0 else 0\n    return _tpl_end\n\n\ndef _tpl_copy_str(ptr: Ptr[byte],\
    \ length: int) -> str:\n    if length == 0:\n        return \"\"\n    out = _tpl_gc.alloc_atomic(length)\n\
    \    str.memcpy(out, ptr, length)\n    return str(out, length)\n\n\ndef readline()\
    \ -> str:\n    global _tpl_pos, _tpl_end\n    chunks: list[str] = []\n    buf\
    \ = _tpl_buf\n    while True:\n        p = _tpl_pos\n        e = _tpl_end\n  \
    \      if p >= e:\n            e = _tpl_refill()\n            if e == 0:\n   \
    \             break\n            p = 0\n        start = p\n        while p < e:\n\
    \            if buf[p] == byte(10):\n                p += 1\n                _tpl_pos\
    \ = p\n                seg = _tpl_copy_str(buf + start, p - start)\n         \
    \       if not chunks:\n                    return seg\n                chunks.append(seg)\n\
    \                return \"\".join(chunks)\n            p += 1\n        _tpl_pos\
    \ = e\n        chunks.append(_tpl_copy_str(buf + start, e - start))\n    return\
    \ \"\".join(chunks) if chunks else \"\"\n\n\ndef input() -> str:\n    return readline().rstrip()\n\
    \n\ndef ii() -> int:\n    global _tpl_pos, _tpl_end\n    buf = _tpl_buf\n    p\
    \ = _tpl_pos\n    e = _tpl_end\n    while True:\n        while p < e and int(buf[p])\
    \ <= 32:\n            p += 1\n        if p < e:\n            break\n        e\
    \ = _tpl_refill()\n        if e == 0:\n            return 0\n        p = 0\n \
    \   neg = False\n    c0 = int(buf[p])\n    if c0 == 45:\n        neg = True\n\
    \        p += 1\n    elif c0 == 43:\n        p += 1\n    val = u64(0)\n    while\
    \ True:\n        while p < e:\n            c = int(buf[p])\n            if c <=\
    \ 32:\n                while True:\n                    while p < e:\n       \
    \                 c2 = int(buf[p])\n                        p += 1\n         \
    \               if c2 == 10:\n                            _tpl_pos = p\n     \
    \                       return int(-val) if neg else int(val)\n              \
    \      e = _tpl_refill()\n                    if e == 0:\n                   \
    \     _tpl_pos = 0\n                        return int(-val) if neg else int(val)\n\
    \                    p = 0\n            val = val * u64(10) + u64(c - 48)\n  \
    \          p += 1\n        e = _tpl_refill()\n        if e == 0:\n           \
    \ _tpl_pos = 0\n            return int(-val) if neg else int(val)\n        p =\
    \ 0\n\n\ndef ms() -> list[int]:\n    global _tpl_pos, _tpl_end\n    res = List[int](4)\n\
    \    buf = _tpl_buf\n    p = _tpl_pos\n    e = _tpl_end\n    while True:\n   \
    \     while p < e:\n            c = int(buf[p])\n            if c == 10:\n   \
    \             _tpl_pos = p + 1\n                return res\n            if c >\
    \ 32:\n                break\n            p += 1\n        if p >= e:\n       \
    \     e = _tpl_refill()\n            if e == 0:\n                _tpl_pos = 0\n\
    \                return res\n            p = 0\n            continue\n       \
    \ neg = False\n        c0 = int(buf[p])\n        if c0 == 45:\n            neg\
    \ = True\n            p += 1\n            if p >= e:\n                e = _tpl_refill()\n\
    \                if e == 0:\n                    _tpl_pos = 0\n              \
    \      return res\n                p = 0\n        elif c0 == 43:\n           \
    \ p += 1\n            if p >= e:\n                e = _tpl_refill()\n        \
    \        if e == 0:\n                    _tpl_pos = 0\n                    return\
    \ res\n                p = 0\n        val = u64(0)\n        while True:\n    \
    \        while p < e:\n                c = int(buf[p])\n                if c <=\
    \ 32:\n                    res.append(int(-val) if neg else int(val))\n      \
    \              break\n                val = val * u64(10) + u64(c - 48)\n    \
    \            p += 1\n            else:\n                e = _tpl_refill()\n  \
    \              if e == 0:\n                    res.append(int(-val) if neg else\
    \ int(val))\n                    _tpl_pos = 0\n                    return res\n\
    \                p = 0\n                continue\n            break\n\n\ndef li()\
    \ -> list[int]:\n    return ms()\n\n\ninf = 10**18\nmod = 998244353\n"
  dependsOn: []
  isVerificationFile: false
  path: algorithm_library/codon/template.py
  requiredBy: []
  timestamp: '2026-12-23 12:45:38+09:00'
  verificationStatus: LIBRARY_NO_TESTS
  verifiedWith: []
documentation_of: algorithm_library/codon/template.py
layout: document
redirect_from:
- /library/algorithm_library/codon/template.py
- /library/algorithm_library/codon/template.py.html
title: algorithm_library/codon/template.py
---
