# Sistem Manajemen Koperasi Simpan Pinjam

Project UAS Struktur Data - Kasus 5. Python OOP, aplikasi CLI.
Seluruh struktur data.

## Pembuat
- anggota kelompok
1.Rafly Septian Ramadhan
2.Rifqi Fadhlurrahman

## Deskripsi
Aplikasi untuk koperasi: mengelola anggota, simpanan, pinjaman, transaksi,
antrean pengajuan, dan keterhubungan antarunit pelayanan. Semua data adalah data simulasi.

## Fitur dan struktur data
| Fitur | Struktur data | File |
|---|---|---|
| Data anggota, simpanan | Array dinamis | ds/linear.py |
| Riwayat transaksi | Linked List | ds/linear.py |
| Pembatalan transaksi | Stack | ds/linear.py |
| Antrean pengajuan pinjaman | Queue | ds/linear.py |
| Cari anggota berdasarkan ID | BST + preorder/inorder/postorder | ds/bst.py |
| Cari pinjaman berdasarkan ID | Hash Table (chaining, load factor, resizing) | ds/hashtable.py |
| Keterhubungan unit pelayanan | Graph adjacency list + BFS/DFS | ds/graph.py |

## Kebutuhan
- Python 3.9 atau lebih baru
- (opsional)`pip install matplotlib` untuk grafik benchmark

## Cara menjalankan
```
python main.py        # aplikasi CLI
python benchmark.py   # hanya pengukuran waktu
```

## Struktur folder
```
main.py            menu CLI dan validasi input
koperasi.py        kelas layanan (menyatukan struktur data dan fitur)
models.py          kelas entitas
data_generator.py  data simulasi (120 anggota, 250 simpanan, 100 pinjaman)
benchmark.py       pengukuran waktu 100 / 1.000 / 10.000 data
ds/                implementasi struktur data
```

## Menu
1 Kelola Anggota | 2 Simpanan | 3 Pinjaman | 4 Transaksi |
5 Demo Struktur Data (BST, Hash Table, Graph) | 6 Benchmark Kinerja | 0 Keluar
