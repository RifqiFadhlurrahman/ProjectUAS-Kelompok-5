"""Hash Table: separate chaining + resizing (key = ID Pinjaman)."""


class Entry:
    __slots__ = ("key", "value", "next")

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    MAX_LOAD = 0.75

    def __init__(self, capacity=11):
        self.capacity = capacity
        self.buckets = [None] * capacity
        self.size = 0
        self.collisions = 0          # jumlah collision sejak awal
        self.last_collision = None   # (key baru, key yang sudah ada, indeks)
        self.resize_log = []         # riwayat resizing: (kapasitas lama, baru, n)

    # ---------- fungsi hash: polynomial rolling hash basis 31 ----------
    def _hash(self, key, capacity=None):
        capacity = capacity or self.capacity
        h = 0
        for ch in key:
            h = (h * 31 + ord(ch)) % 4294967296
        return h % capacity

    def explain_index(self, key):
        return f"hash('{key}') = polynomial(31) lalu mod {self.capacity} = {self._hash(key)}"

    def load_factor(self):
        return self.size / self.capacity

    # ---------- insert ----------
    def insert(self, key, value):
        idx = self._hash(key)
        cur = self.buckets[idx]
        while cur:
            if cur.key == key:
                cur.value = value    # update
                return False
            cur = cur.next
        e = Entry(key, value)
        if self.buckets[idx] is not None:        # bucket sudah terisi -> collision
            self.collisions += 1
            self.last_collision = (key, self.buckets[idx].key, idx)
        e.next = self.buckets[idx]               # chaining: sisip di kepala chain
        self.buckets[idx] = e
        self.size += 1
        if self.load_factor() > self.MAX_LOAD:
            self._resize(self.capacity * 2 + 1)
        return True

    def search(self, key):
        cur = self.buckets[self._hash(key)]
        while cur:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

    def delete(self, key):
        idx = self._hash(key)
        prev, cur = None, self.buckets[idx]
        while cur:
            if cur.key == key:
                if prev is None:
                    self.buckets[idx] = cur.next
                else:
                    prev.next = cur.next
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def _resize(self, new_capacity):
        lama = self.capacity
        baru = [None] * new_capacity
        for head in self.buckets:
            cur = head
            while cur:
                nxt = cur.next
                idx = self._hash(cur.key, new_capacity)
                cur.next = baru[idx]
                baru[idx] = cur
                cur = nxt
        self.buckets = baru
        self.capacity = new_capacity
        self.resize_log.append((lama, new_capacity, self.size))

    def items(self):
        for head in self.buckets:
            cur = head
            while cur:
                yield cur.key, cur.value
                cur = cur.next

    def longest_chain(self):
        best = 0
        for head in self.buckets:
            n, cur = 0, head
            while cur:
                n, cur = n + 1, cur.next
            best = max(best, n)
        return best

    def stats(self):
        return {
            "n (jumlah elemen)": self.size,
            "m (kapasitas)": self.capacity,
            "load factor n/m": round(self.load_factor(), 4),
            "total collision": self.collisions,
            "chain terpanjang": self.longest_chain(),
            "jumlah resize": len(self.resize_log),
        }

    def display(self, limit=10):
        shown = 0
        for i, head in enumerate(self.buckets):
            if head is None:
                continue
            chain, cur = [], head
            while cur:
                chain.append(cur.key)
                cur = cur.next
            print(f"bucket[{i:>3}]: " + " -> ".join(chain))
            shown += 1
            if shown >= limit:
                print("...")
                break
