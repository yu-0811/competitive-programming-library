class TwoWayList:
    # 値はハッシュ可能で重複しない。空の初期列には要素型を指定する。
    def __init__(self, values: list[T], T: type):
        self.head: Optional[T] = None
        self.tail: Optional[T] = None
        self.prev: dict[T, Optional[T]] = {}
        self.next: dict[T, Optional[T]] = {}
        last: Optional[T] = None
        for x in values:
            self.prev[x] = last
            self.next[x] = None
            if last is not None:
                self.next[unwrap(last)] = x
            else:
                self.head = x
            last = x
        self.tail = last

    def append(s, x):
        last = s.tail
        if last is None:
            s.head = x
            s.tail = x
            s.prev[x] = None
            s.next[x] = None
        else:
            s.insert_back(unwrap(last), x)

    def appendleft(s, x):
        first = s.head
        if first is None:
            s.append(x)
        else:
            s.insert_front(unwrap(first), x)

    def insert_front(s, x, y):
        previous = s.prev[x]
        s.prev[x] = y
        s.prev[y], s.next[y] = previous, x
        if previous is None:
            s.head = y
        else:
            s.next[unwrap(previous)] = y

    def insert_back(s, x, y):
        following = s.next[x]
        s.next[x] = y
        s.prev[y], s.next[y] = x, following
        if following is None:
            s.tail = y
        else:
            s.prev[unwrap(following)] = y

    def del_x(s, x):
        a, b = s.prev.pop(x), s.next.pop(x)
        if a is None:
            s.head = b
        else:
            s.next[unwrap(a)] = b
        if b is None:
            s.tail = a
        else:
            s.prev[unwrap(b)] = a

    def res_LIST(s):
        ans = []
        x = s.head
        while x is not None:
            value = unwrap(x)
            ans.append(value)
            x = s.next[value]
        return ans
