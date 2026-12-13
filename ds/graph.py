"""Graph dengan adjacency list (mendukung berarah/tidak, berbobot/tidak)."""
from ds.linear import DynamicArray, LinkedList, Queue
from ds.hashtable import HashTable


class Graph:
    def __init__(self, directed=False, weighted=False):
        self.directed = directed
        self.weighted = weighted
        self.ids = DynamicArray()      # indeks -> id simpul
        self.labels = DynamicArray()   # indeks -> label/nama simpul
        self.adj = DynamicArray()      # indeks -> LinkedList of (indeks_tujuan, bobot)
        self.index_of = HashTable()    # id simpul -> indeks

    def __len__(self):
        return len(self.ids)

    def add_vertex(self, vid, label=""):
        if self.index_of.search(vid) is not None:
            return False
        self.index_of.insert(vid, len(self.ids))
        self.ids.append(vid)
        self.labels.append(label or vid)
        self.adj.append(LinkedList())
        return True

    def add_edge(self, a, b, weight=1):
        ia, ib = self.index_of.search(a), self.index_of.search(b)
        if ia is None or ib is None:
            return False
        w = weight if self.weighted else 1
        self._link(ia, ib, w)
        if not self.directed:
            self._link(ib, ia, w)
        return True

    def _link(self, i, j, w):
        if self.adj.get(i).search(lambda e: e[0] == j) is None:
            self.adj.get(i).insert_last((j, w))

    def neighbors(self, vid):
        i = self.index_of.search(vid)
        if i is None:
            return []
        return [(self.ids.get(j), w) for j, w in self.adj.get(i)]

    def display(self):
        jenis = ("Berarah" if self.directed else "Tidak berarah") + " / " + \
                ("Berbobot" if self.weighted else "Tidak berbobot")
        print(f"Jenis graph: {jenis}")
        for i in range(len(self.ids)):
            tetangga = []
            for j, w in self.adj.get(i):
                tetangga.append(f"{self.ids.get(j)}({w})" if self.weighted else self.ids.get(j))
            print(f"  {self.ids.get(i)} [{self.labels.get(i)}] -> {', '.join(tetangga) or '-'}")

    def edge_count(self):
        total = 0
        for i in range(len(self.ids)):
            total += len(self.adj.get(i))
        return total if self.directed else total // 2

    # ---------- BFS: pakai Queue ----------
    def bfs(self, start):
        s = self.index_of.search(start)
        if s is None:
            return []
        visited = [False] * len(self.ids)
        q, order = Queue(), []
        visited[s] = True
        q.enqueue(s)
        while not q.is_empty():
            u = q.dequeue()
            order.append(self.ids.get(u))
            for v, _ in self.adj.get(u):
                if not visited[v]:
                    visited[v] = True
                    q.enqueue(v)
        return order

    # ---------- DFS: rekursif ----------
    def dfs(self, start):
        s = self.index_of.search(start)
        if s is None:
            return []
        visited = [False] * len(self.ids)
        order = []
        self._dfs(s, visited, order)
        return order

    def _dfs(self, u, visited, order):
        visited[u] = True
        order.append(self.ids.get(u))
        for v, _ in self.adj.get(u):
            if not visited[v]:
                self._dfs(v, visited, order)

    # ---------- jalur terpendek (jumlah sisi) memakai BFS ----------
    def shortest_path(self, start, goal):
        s, g = self.index_of.search(start), self.index_of.search(goal)
        if s is None or g is None:
            return None
        parent = [-2] * len(self.ids)
        parent[s] = -1
        q = Queue()
        q.enqueue(s)
        while not q.is_empty():
            u = q.dequeue()
            if u == g:
                break
            for v, _ in self.adj.get(u):
                if parent[v] == -2:
                    parent[v] = u
                    q.enqueue(v)
        if parent[g] == -2:
            return None
        path, cur = [], g
        while cur != -1:
            path.append(self.ids.get(cur))
            cur = parent[cur]
        path.reverse()
        return path
