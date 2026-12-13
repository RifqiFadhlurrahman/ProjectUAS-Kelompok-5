"""Struktur data linear: DynamicArray, LinkedList, Stack, Queue."""


class DynamicArray:
    """Array dinamis: kapasitas digandakan saat penuh (append amortized O(1))."""

    def __init__(self, capacity=4):
        self._capacity = capacity
        self._data = [None] * capacity   # blok memori mentah
        self._size = 0

    def __len__(self):
        return self._size

    def __iter__(self):
        for i in range(self._size):
            yield self._data[i]

    def _resize(self, new_capacity):
        baru = [None] * new_capacity
        for i in range(self._size):
            baru[i] = self._data[i]
        self._data = baru
        self._capacity = new_capacity

    def append(self, item):                     # tambah  O(1) amortized
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = item
        self._size += 1

    def get(self, index):                       # akses   O(1)
        if not 0 <= index < self._size:
            raise IndexError("indeks di luar jangkauan")
        return self._data[index]

    def set(self, index, value):                # ubah    O(1)
        if not 0 <= index < self._size:
            raise IndexError("indeks di luar jangkauan")
        self._data[index] = value

    def remove_at(self, index):                 # hapus   O(n) (geser elemen)
        if not 0 <= index < self._size:
            raise IndexError("indeks di luar jangkauan")
        item = self._data[index]
        for j in range(index, self._size - 1):
            self._data[j] = self._data[j + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        if self._capacity > 4 and self._size <= self._capacity // 4:
            self._resize(self._capacity // 2)
        return item

    def find_index(self, predicate):            # cari    O(n)
        for i in range(self._size):
            if predicate(self._data[i]):
                return i
        return -1

    def search(self, predicate):
        i = self.find_index(predicate)
        return None if i == -1 else self._data[i]

    def remove_if(self, predicate):
        i = self.find_index(predicate)
        return None if i == -1 else self.remove_at(i)

    def capacity(self):
        return self._capacity

    def display(self, limit=None):
        for i, item in enumerate(self):
            if limit is not None and i >= limit:
                print(f"... ({self._size - limit} data lainnya)")
                break
            print(f"[{i:>3}] {item}")


class Node:
    __slots__ = ("data", "next")

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list dengan pointer head dan tail."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self):
        return self.size

    def __iter__(self):                         # traversal O(n)
        cur = self.head
        while cur:
            yield cur.data
            cur = cur.next

    def insert_first(self, data):               # O(1)
        n = Node(data)
        n.next = self.head
        self.head = n
        if self.tail is None:
            self.tail = n
        self.size += 1

    def insert_last(self, data):                # O(1) berkat tail
        n = Node(data)
        if self.tail is None:
            self.head = self.tail = n
        else:
            self.tail.next = n
            self.tail = n
        self.size += 1

    def search(self, predicate):                # O(n)
        cur = self.head
        while cur:
            if predicate(cur.data):
                return cur.data
            cur = cur.next
        return None

    def delete(self, predicate):                # O(n)
        prev, cur = None, self.head
        while cur:
            if predicate(cur.data):
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                if cur is self.tail:
                    self.tail = prev
                self.size -= 1
                return cur.data
            prev, cur = cur, cur.next
        return None

    def display(self, limit=None):
        for i, item in enumerate(self):
            if limit is not None and i >= limit:
                print("...")
                break
            print(f"{i + 1}. {item}")


class Stack:
    """Stack (LIFO) berbasis node."""

    def __init__(self):
        self._top = None
        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._top is None

    def push(self, data):                       # O(1)
        n = Node(data)
        n.next = self._top
        self._top = n
        self._size += 1

    def pop(self):                              # O(1)
        if self._top is None:
            return None
        n = self._top
        self._top = n.next
        self._size -= 1
        return n.data

    def peek(self):
        return None if self._top is None else self._top.data

    def __iter__(self):
        cur = self._top
        while cur:
            yield cur.data
            cur = cur.next

    def display(self):
        cur, i = self._top, 0
        if cur is None:
            print("(stack kosong)")
        while cur:
            print(f"{'TOP -> ' if i == 0 else '        '}{cur.data}")
            cur, i = cur.next, i + 1


class Queue:
    """Queue (FIFO) berbasis node dengan pointer front dan rear."""

    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def __len__(self):
        return self._size

    def __iter__(self):
        cur = self._front
        while cur:
            yield cur.data
            cur = cur.next

    def is_empty(self):
        return self._front is None

    def enqueue(self, data):                    # O(1)
        n = Node(data)
        if self._rear is None:
            self._front = self._rear = n
        else:
            self._rear.next = n
            self._rear = n
        self._size += 1

    def dequeue(self):                          # O(1)
        if self._front is None:
            return None
        n = self._front
        self._front = n.next
        if self._front is None:
            self._rear = None
        self._size -= 1
        return n.data

    def front(self):
        return None if self._front is None else self._front.data

    def display(self, limit=None):
        if self._front is None:
            print("(antrean kosong)")
        for i, item in enumerate(self):
            if limit is not None and i >= limit:
                print(f"... ({self._size - limit} antrean lainnya)")
                break
            print(f"{'FRONT -> ' if i == 0 else '          '}{item}")
