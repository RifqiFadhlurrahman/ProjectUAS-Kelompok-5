"""Pembuat data simulasi."""
import random

from koperasi import Koperasi
from ds.linear import Stack
from ds.bst import BST

NAMA_DEPAN = ["Budi", "Siti", "Agus", "Dewi", "Rudi", "Ani", "Joko", "Rina", "Hadi", "Lestari",
              "Eko", "Wati", "Fajar", "Nur", "Dimas", "Putri", "Andi", "Maya", "Rizki", "Sari"]
NAMA_BELAKANG = ["Santoso", "Wijaya", "Pratama", "Lubis", "Hasibuan", "Siregar", "Nasution",
                 "Harahap", "Saputra", "Hidayat", "Rahman", "Utami", "Kurniawan", "Putra"]
ALAMAT = ["Pekanbaru", "Kampar", "Siak", "Dumai", "Bangkinang", "Rengat", "Bengkalis", "Pelalawan"]
JENIS = ["Pokok", "Wajib", "Sukarela"]


def isi_data(kop: Koperasi, n_anggota=120, n_simpanan=250, n_pinjaman=100, seed=42):
    rnd = random.Random(seed)
    for _ in range(n_anggota):
        nama = f"{rnd.choice(NAMA_DEPAN)} {rnd.choice(NAMA_BELAKANG)}"
        kop.tambah_anggota(nama, rnd.choice(ALAMAT), f"0812{rnd.randint(10000000, 99999999)}")
    # Bangun ulang BST dengan urutan acak agar tree seimbang (insert ID berurutan -> tree miring)
    urut = [a for a in kop.anggota_arr]
    rnd.shuffle(urut)
    kop.anggota_bst = BST()
    for a in urut:
        kop.anggota_bst.insert(a.id_anggota, a)
    for _ in range(n_simpanan):
        ida = f"A{rnd.randint(1, n_anggota):04d}"
        tgl = f"2026-{rnd.randint(1, 10):02d}-{rnd.randint(1, 28):02d}"
        kop.setor_simpanan(ida, rnd.choice(JENIS), rnd.randint(2, 50) * 50000, tgl)
    for _ in range(n_pinjaman):
        ida = f"A{rnd.randint(1, n_anggota):04d}"
        kop.ajukan_pinjaman(ida, rnd.randint(2, 60) * 500000)
    for _ in range(n_pinjaman // 2):      # separuh pengajuan diproses, sisanya tetap antre
        kop.proses_antrean("2026-11-01")
    kop.undo_stack = Stack()              # stack koreksi dimulai bersih untuk demo
    return kop
