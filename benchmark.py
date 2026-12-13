"""Pengukuran waktu insert / search / delete untuk beberapa ukuran data."""
import random
import time

from ds.linear import DynamicArray, LinkedList
from ds.bst import BST
from ds.hashtable import HashTable

UKURAN = [100, 1000, 10000]
OPS = 100   # jumlah operasi search/delete per pengukuran


def _timer(fn):
    t0 = time.perf_counter()
    fn()
    return time.perf_counter() - t0


def ukur(n, seed=1):
    rnd = random.Random(seed)
    keys = [f"A{i:06d}" for i in range(n)]
    rnd.shuffle(keys)
    sampel = rnd.sample(keys, min(OPS, n))
    hasil = {}

    arr, ll, bst, ht = DynamicArray(), LinkedList(), BST(), HashTable()

    hasil[("Insert", "Array")] = _timer(lambda: [arr.append(k) for k in keys])
    hasil[("Insert", "Linked List")] = _timer(lambda: [ll.insert_last(k) for k in keys])
    hasil[("Insert", "BST")] = _timer(lambda: [bst.insert(k, k) for k in keys])
    hasil[("Insert", "Hash Table")] = _timer(lambda: [ht.insert(k, k) for k in keys])

    hasil[("Search", "Array")] = _timer(lambda: [arr.search(lambda x, k=k: x == k) for k in sampel])
    hasil[("Search", "Linked List")] = _timer(lambda: [ll.search(lambda x, k=k: x == k) for k in sampel])
    hasil[("Search", "BST")] = _timer(lambda: [bst.search(k) for k in sampel])
    hasil[("Search", "Hash Table")] = _timer(lambda: [ht.search(k) for k in sampel])

    hasil[("Delete", "Array")] = _timer(lambda: [arr.remove_if(lambda x, k=k: x == k) for k in sampel])
    hasil[("Delete", "Linked List")] = _timer(lambda: [ll.delete(lambda x, k=k: x == k) for k in sampel])
    hasil[("Delete", "BST")] = _timer(lambda: [bst.delete(k) for k in sampel])
    hasil[("Delete", "Hash Table")] = _timer(lambda: [ht.delete(k) for k in sampel])
    return hasil


def jalankan(simpan_grafik=True):
    semua = {n: ukur(n) for n in UKURAN}
    print(f"\nWaktu eksekusi (detik). Insert = {{n}} data; Search/Delete = {OPS} operasi.")
    print(f"{'Operasi':<8}{'Struktur':<14}" + "".join(f"{n:>14,}" for n in UKURAN))
    print("-" * (22 + 14 * len(UKURAN)))
    baris = []
    for op in ("Insert", "Search", "Delete"):
        for st in ("Array", "Linked List", "BST", "Hash Table"):
            nilai = [semua[n][(op, st)] for n in UKURAN]
            baris.append((op, st, nilai))
            print(f"{op:<8}{st:<14}" + "".join(f"{v:>14.6f}" for v in nilai))
    with open("hasil_benchmark.csv", "w", encoding="utf-8") as f:
        f.write("operasi,struktur," + ",".join(str(n) for n in UKURAN) + "\n")
        for op, st, nilai in baris:
            f.write(f"{op},{st}," + ",".join(f"{v:.6f}" for v in nilai) + "\n")
    print("\nTersimpan: hasil_benchmark.csv")
    if simpan_grafik:
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            fig, axes = plt.subplots(1, 3, figsize=(15, 4))
            for ax, op in zip(axes, ("Insert", "Search", "Delete")):
                for o, st, nilai in baris:
                    if o == op:
                        ax.plot(UKURAN, nilai, marker="o", label=st)
                ax.set_xscale("log"); ax.set_yscale("log")
                ax.set_title(op); ax.set_xlabel("jumlah data"); ax.set_ylabel("detik")
                ax.legend()
            plt.tight_layout()
            plt.savefig("grafik_benchmark.png", dpi=150)
            print("Tersimpan: grafik_benchmark.png")
        except ImportError:
            print("matplotlib belum terpasang -> grafik dilewati (pip install matplotlib)")


if __name__ == "__main__":
    jalankan()
