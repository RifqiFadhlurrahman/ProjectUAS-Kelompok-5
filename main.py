"""Aplikasi CLI Sistem Manajemen Koperasi Simpan Pinjam (UAS Struktur Data - Kasus 5)."""
from koperasi import Koperasi
from data_generator import isi_data
from ds.graph import Graph
import benchmark


# ---------- helper input + validasi ----------
def input_teks(label):
    while True:
        s = input(f"{label}: ").strip()
        if s:
            return s
        print("  ! Input tidak boleh kosong.")


def input_angka(label, minimum=1):
    while True:
        s = input(f"{label}: ").strip().replace(".", "")
        if s.isdigit() and int(s) >= minimum:
            return int(s)
        print(f"  ! Masukkan angka bulat >= {minimum}.")


def jeda():
    input("\n[Enter] untuk kembali...")


# ---------- menu anggota ----------
def menu_anggota(k: Koperasi):
    while True:
        print("\n=== KELOLA ANGGOTA (Array + BST) ===")
        print("1. Tambah anggota\n2. Cari anggota by ID (BST)\n3. Hapus anggota")
        print("4. Tampilkan data anggota (Array, 15 pertama)\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            a = k.tambah_anggota(input_teks("Nama"), input_teks("Alamat"), input_teks("Kontak (simulasi)"))
            print("Berhasil ditambah:", a)
        elif p == "2":
            ida = input_teks("ID Anggota (contoh A0001)").upper()
            a = k.cari_anggota(ida)
            print(a if a else "  ! Anggota tidak ditemukan.")
            if a:
                print(f"  Total simpanan: Rp{k.total_simpanan(ida):,}")
        elif p == "3":
            ida = input_teks("ID Anggota").upper()
            print("Anggota dihapus." if k.hapus_anggota(ida) else "  ! Anggota tidak ditemukan.")
        elif p == "4":
            print(f"Total anggota: {len(k.anggota_arr)} (kapasitas array: {k.anggota_arr.capacity()})")
            k.anggota_arr.display(limit=15)
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------- menu simpanan ----------
def menu_simpanan(k: Koperasi):
    while True:
        print("\n=== SIMPANAN ===")
        print("1. Setor simpanan\n2. Lihat total simpanan anggota\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            ida = input_teks("ID Anggota").upper()
            print("Jenis: 1.Pokok 2.Wajib 3.Sukarela")
            jenis = {"1": "Pokok", "2": "Wajib", "3": "Sukarela"}.get(input("Pilih jenis: ").strip())
            if not jenis:
                print("  ! Jenis tidak valid.")
                continue
            s = k.setor_simpanan(ida, jenis, input_angka("Nominal (Rp)"))
            print(s if s else "  ! Anggota tidak ditemukan.")
        elif p == "2":
            ida = input_teks("ID Anggota").upper()
            if k.cari_anggota(ida):
                print(f"Total simpanan {ida}: Rp{k.total_simpanan(ida):,}")
            else:
                print("  ! Anggota tidak ditemukan.")
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------- menu pinjaman ----------
def menu_pinjaman(k: Koperasi):
    while True:
        print("\n=== PINJAMAN (Queue + Hash Table) ===")
        print("1. Ajukan pinjaman (enqueue)\n2. Proses pengajuan terdepan (dequeue)")
        print("3. Lihat antrean (10 pertama)\n4. Cari pinjaman by ID (Hash Table)\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            ida = input_teks("ID Anggota").upper()
            pj = k.ajukan_pinjaman(ida, input_angka("Nominal pinjaman (Rp)"))
            print(f"Diajukan & masuk antrean: {pj}" if pj else "  ! Anggota tidak ditemukan.")
        elif p == "2":
            r = k.proses_antrean()
            if r is None:
                print("  ! Antrean kosong.")
            else:
                pj, batas = r
                print(f"{pj}\n  (batas pinjaman = {3}x simpanan = Rp{batas:,})")
        elif p == "3":
            print(f"Panjang antrean: {len(k.antrean)}")
            k.antrean.display(limit=10)
        elif p == "4":
            pj = k.cari_pinjaman(input_teks("ID Pinjaman (contoh P00001)").upper())
            print(pj if pj else "  ! Pinjaman tidak ditemukan.")
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------- menu transaksi ----------
def menu_transaksi(k: Koperasi):
    while True:
        print("\n=== TRANSAKSI (Linked List + Stack) ===")
        print("1. Riwayat transaksi terakhir (10)\n2. Riwayat per anggota")
        print("3. Batalkan transaksi terakhir (pop stack)\n4. Lihat stack koreksi\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            semua = list(k.riwayat)
            print(f"Total transaksi: {len(k.riwayat)}")
            for t in semua[-10:]:
                print(" ", t)
        elif p == "2":
            ida = input_teks("ID Anggota").upper()
            h = k.riwayat_anggota(ida)
            print(f"{len(h)} transaksi ditemukan")
            for t in h:
                print(" ", t)
        elif p == "3":
            t = k.batalkan_transaksi_terakhir()
            print(f"Dibatalkan: {t}" if t else "  ! Tidak ada transaksi yang bisa dibatalkan.")
        elif p == "4":
            print(f"Isi stack: {len(k.undo_stack)} aksi")
            if k.undo_stack.is_empty():
                print("(stack kosong)")
            for i, (jenis, trx, _) in enumerate(k.undo_stack):
                print(f"{'TOP -> ' if i == 0 else '        '}{jenis}: {trx}")
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


# ---------- demo struktur data ----------
def demo_bst(k: Koperasi):
    print("\n--- BST Data Anggota (key = ID Anggota) ---")
    print(f"Jumlah node: {len(k.anggota_bst)} | tinggi tree: {k.anggota_bst.height()}")
    print("Bentuk tree (kedalaman dibatasi 4):")
    print(k.anggota_bst.render(max_depth=4))
    for nama, fn in (("Preorder", k.anggota_bst.preorder), ("Inorder", k.anggota_bst.inorder),
                     ("Postorder", k.anggota_bst.postorder)):
        hasil = list(fn())
        print(f"\n{nama} (10 pertama dari {len(hasil)}): {hasil[:10]}")
    print("\n--- Demo BST kecil (7 data uji) ---")
    from ds.bst import BST
    kecil = BST()
    for key in ["A0050", "A0030", "A0070", "A0020", "A0040", "A0060", "A0080"]:
        kecil.insert(key, key)
    print(kecil.render())
    print("Preorder :", list(kecil.preorder()))
    print("Inorder  :", list(kecil.inorder()), "(terurut menaik)")
    print("Postorder:", list(kecil.postorder()))
    print("\n--- Demo BST miring (skewed): insert terurut ---")
    miring = BST()
    for key in ["A0010", "A0020", "A0030", "A0040", "A0050"]:
        miring.insert(key, key)
    print(miring.render())
    print(f"Tinggi = {miring.height()} -> pencarian jadi O(n)")


def demo_hash(k: Koperasi):
    from ds.hashtable import HashTable
    print("\n--- Hash Table Pinjaman (key = ID Pinjaman) ---")
    for kk, v in k.pinjaman_ht.stats().items():
        print(f"  {kk}: {v}")
    print("  Fungsi hash:", k.pinjaman_ht.explain_index("P00001"))
    if k.pinjaman_ht.last_collision:
        baru, lama, idx = k.pinjaman_ht.last_collision
        print(f"  Contoh collision terakhir: '{baru}' dan '{lama}' sama-sama ke bucket {idx} (ditangani chaining)")
    print("  Riwayat resize (kapasitas lama -> baru, n saat itu):", k.pinjaman_ht.resize_log)
    print("\n--- Demo kecil: collision, load factor, resizing (kapasitas awal 5) ---")
    h = HashTable(capacity=5)
    for i in range(1, 11):
        kunci = f"P{i:05d}"
        h.insert(kunci, i)
        print(f"  insert {kunci}: n={h.size}, m={h.capacity}, load factor={h.load_factor():.2f}, "
              f"collision={h.collisions}" + ("  <-- COLLISION: " + h.last_collision[0] + " bentrok dengan " + h.last_collision[1] + " di bucket " + str(h.last_collision[2]) if h.last_collision and h.collisions and h.last_collision[0] == kunci else ""))
    h.display()
    print("  Resize log:", h.resize_log)


def demo_graph(k: Koperasi):
    g = k.graph
    print("\n--- Graph Unit Pelayanan (adjacency list) ---")
    g.display()
    print(f"Simpul: {len(g)}, Sisi: {g.edge_count()}")
    print("Graf UTAMA: TIDAK BERARAH & TIDAK BERBOBOT (hubungan antar-unit berlaku dua arah, tanpa biaya).")
    print("BFS dari U01:", " -> ".join(g.bfs("U01")))
    print("DFS dari U01:", " -> ".join(g.dfs("U01")))
    jalur = g.shortest_path("U01", "U07")
    print("Jalur tercepat U01 -> U07 (BFS):", " -> ".join(jalur) if jalur else "tidak ada")
    mulai = input("Mulai BFS/DFS dari unit lain? (mis. U03, kosong = lewati): ").strip().upper()
    if mulai:
        if g.index_of.search(mulai) is None:
            print("  ! Unit tidak ditemukan.")
        else:
            print("BFS:", " -> ".join(g.bfs(mulai)))
            print("DFS:", " -> ".join(g.dfs(mulai)))
    print("\n--- Ilustrasi 4 variasi graph (sisi yang sama) ---")
    sisi = [("U03", "U05", 2), ("U05", "U07", 1), ("U03", "U04", 3)]
    for directed in (False, True):
        for weighted in (False, True):
            v = Graph(directed=directed, weighted=weighted)
            for uid, nama in (("U03", "Loket Pinjaman"), ("U04", "Kasir"),
                              ("U05", "Analis Kredit"), ("U07", "Pimpinan")):
                v.add_vertex(uid, nama)
            for a, b, w in sisi:
                v.add_edge(a, b, w)
            print()
            v.display()
            print("  BFS dari U03:", v.bfs("U03"))
    print("\nCatatan: tidak berarah -> sisi disimpan 2x (a->b dan b->a); berarah -> 1x.")
    print("         berbobot -> setiap sisi menyimpan (tujuan, bobot); tidak berbobot -> bobot diabaikan.")


def menu_struktur(k: Koperasi):
    while True:
        print("\n=== STRUKTUR DATA ===")
        print("1. BST + traversal\n2. Hash Table (collision, load factor, resize)\n3. Graph + BFS/DFS\n0. Kembali")
        p = input("Pilih: ").strip()
        if p == "1":
            demo_bst(k); jeda()
        elif p == "2":
            demo_hash(k); jeda()
        elif p == "3":
            demo_graph(k); jeda()
        elif p == "0":
            return
        else:
            print("  ! Pilihan tidak valid.")


def main():
    k = isi_data(Koperasi())
    print("Data simulasi dimuat:",
          f"{len(k.anggota_arr)} anggota, {len(k.simpanan)} simpanan, "
          f"{k.pinjaman_ht.size} pinjaman, {len(k.riwayat)} transaksi, {len(k.antrean)} antrean.")
    while True:
        print("\n==== KOPERASI SIMPAN PINJAM ====")
        print("1. Kelola Anggota\n2. Simpanan\n3. Pinjaman\n4. Transaksi")
        print("5. Struktur Data (BST, Hash, Graph)\n6. Benchmark Kinerja\n0. Keluar")
        p = input("Pilih menu: ").strip()
        if p == "1":
            menu_anggota(k)
        elif p == "2":
            menu_simpanan(k)
        elif p == "3":
            menu_pinjaman(k)
        elif p == "4":
            menu_transaksi(k)
        elif p == "5":
            menu_struktur(k)
        elif p == "6":
            benchmark.jalankan(); jeda()
        elif p == "0":
            print("Terima kasih.")
            break
        else:
            print("  ! Pilihan tidak valid.")


if __name__ == "__main__":
    main()
