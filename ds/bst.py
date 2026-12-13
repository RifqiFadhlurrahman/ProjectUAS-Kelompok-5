"""Binary Search Tree (key = ID Anggota)."""
from ds.linear import DynamicArray


class BSTNode:
    __slots__ = ("key", "data", "left", "right")

    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def __len__(self):
        return self.size

    # ---------- insert (iteratif) : avg O(log n), worst O(n) ----------
    def insert(self, key, data):
        node = BSTNode(key, data)
        if self.root is None:
            self.root = node
            self.size += 1
            return True
        cur = self.root
        while True:
            if key == cur.key:
                cur.data = data          # key sama -> perbarui data
                return False
            if key < cur.key:
                if cur.left is None:
                    cur.left = node
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node
                    break
                cur = cur.right
        self.size += 1
        return True

    # ---------- search (iteratif) ----------
    def search(self, key):
        cur = self.root
        while cur:
            if key == cur.key:
                return cur.data
            cur = cur.left if key < cur.key else cur.right
        return None

    # ---------- delete ----------
    def delete(self, key):
        self.root, deleted = self._delete(self.root, key)
        if deleted:
            self.size -= 1
        return deleted

    def _delete(self, node, key):
        if node is None:
            return None, False
        if key < node.key:
            node.left, d = self._delete(node.left, key)
            return node, d
        if key > node.key:
            node.right, d = self._delete(node.right, key)
            return node, d
        # node ditemukan
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True
        succ = node.right                # inorder successor
        while succ.left:
            succ = succ.left
        node.key, node.data = succ.key, succ.data
        node.right, _ = self._delete(node.right, succ.key)
        return node, True

    # ---------- traversal ----------
    def preorder(self):
        out = DynamicArray()
        self._pre(self.root, out)
        return out

    def _pre(self, n, out):
        if n:
            out.append(n.key)
            self._pre(n.left, out)
            self._pre(n.right, out)

    def inorder(self):
        out = DynamicArray()
        self._in(self.root, out)
        return out

    def _in(self, n, out):
        if n:
            self._in(n.left, out)
            out.append(n.key)
            self._in(n.right, out)

    def postorder(self):
        out = DynamicArray()
        self._post(self.root, out)
        return out

    def _post(self, n, out):
        if n:
            self._post(n.left, out)
            self._post(n.right, out)
            out.append(n.key)

    # ---------- bantu ----------
    def height(self):
        return self._height(self.root)

    def _height(self, n):
        if n is None:
            return 0
        return 1 + max(self._height(n.left), self._height(n.right))

    def render(self, max_depth=4):
        """Gambar tree sebagai teks (dibatasi kedalamannya)."""
        if self.root is None:
            return "(tree kosong)"
        lines = [f"{self.root.key} (root)"]

        def walk(node, prefix, depth):
            kids = [(s, c) for s, c in (("L", node.left), ("R", node.right)) if c]
            for i, (side, child) in enumerate(kids):
                last = i == len(kids) - 1
                lines.append(prefix + ("└── " if last else "├── ") + f"[{side}] {child.key}")
                if depth < max_depth:
                    walk(child, prefix + ("    " if last else "│   "), depth + 1)
                elif child.left or child.right:
                    lines.append(prefix + ("    " if last else "│   ") + "    ...")

        walk(self.root, "", 1)
        return "\n".join(lines)
