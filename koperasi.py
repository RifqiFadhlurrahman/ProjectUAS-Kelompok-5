"""Kelas layanan Koperasi: mengintegrasikan semua struktur data ke dalam fitur."""
from datetime import date

from models import Anggota, Simpanan, Pinjaman, Transaksi, Unit
from ds.linear import DynamicArray, LinkedList, Stack, Queue
from ds.bst import BST
from ds.hashtable import HashTable
from ds.graph import Graph

RASIO_PINJAMAN = 3   # pinjaman maksimal = 3 x total simpanan anggota


def bangun_graph_unit():
    """Graph UTAMA: keterhubungan unit pelayanan (tidak berarah, tidak berbobot)."""
    g = Graph(directed=False, weighted=False)
    unit = [Unit("U01", "Resepsionis"), Unit("U02", "Loket Simpanan"),
            Unit("U03", "Loket Pinjaman"), Unit("U04", "Kasir"),
            Unit("U05", "Analis Kredit"), Unit("U06", "Pembukuan"),
            Unit("U07", "Pimpinan")]
    for u in unit:
        g.add_vertex(u.id_unit, u.nama)
    for a, b in [("U01", "U02"), ("U01", "U03"), ("U02", "U04"), ("U03", "U05"),
                 ("U04", "U06"), ("U05", "U07"), ("U06", "U07"), ("U03", "U04")]:
        g.add_edge(a, b)
    return g


class Koperasi:
    def __init__(self):
        self.anggota_arr = DynamicArray()    # Array: data anggota
        self.anggota_bst = BST()             # BST  : cari anggota by ID (terurut)
        self.simpanan = DynamicArray()       # Array: data simpanan
        self.pinjaman_ht = HashTable()       # Hash : cari pinjaman by ID Pinjaman
        self.riwayat = LinkedList()          # Linked List: riwayat transaksi
        self.undo_stack = Stack()            # Stack: koreksi/pembatalan transaksi
        self.antrean = Queue()               # Queue: antrean pengajuan pinjaman
        self.graph = bangun_graph_unit()     # Graph: unit pelayanan
        self._n_anggota = self._n_simpanan = self._n_pinjaman = self._n_trx = 0

    # ---------- util ----------
    @staticmethod
    def _today():
        return date.today().isoformat()

    def _catat(self, jenis, nominal, ket, id_anggota, tanggal=None):
        self._n_trx += 1
        t = Transaksi(f"T{self._n_trx:05d}", tanggal or self._today(), jenis, nominal, ket, id_anggota)
        self.riwayat.insert_last(t)
        return t

    # ---------- anggota ----------
    def tambah_anggota(self, nama, alamat, kontak):
        self._n_anggota += 1
        a = Anggota(f"A{self._n_anggota:04d}", nama, alamat, kontak)
        self.anggota_arr.append(a)
        self.anggota_bst.insert(a.id_anggota, a)
        return a

    def cari_anggota(self, id_anggota):
        return self.anggota_bst.search(id_anggota)

    def hapus_anggota(self, id_anggota):
        if not self.anggota_bst.delete(id_anggota):
            return False
        self.anggota_arr.remove_if(lambda a: a.id_anggota == id_anggota)
        return True

    # ---------- simpanan ----------
    def total_simpanan(self, id_anggota):
        total = 0
        for s in self.simpanan:
            if s.id_anggota == id_anggota:
                total += s.nominal
        return total

    def setor_simpanan(self, id_anggota, jenis, nominal, tanggal=None):
        if self.cari_anggota(id_anggota) is None:
            return None
        self._n_simpanan += 1
        s = Simpanan(f"S{self._n_simpanan:05d}", id_anggota, jenis, nominal, tanggal or self._today())
        self.simpanan.append(s)
        t = self._catat("SETORAN", nominal, f"Setoran simpanan {jenis} ({s.id_simpanan})",
                        id_anggota, s.tanggal)
        self.undo_stack.push(("SETORAN", t, s))
        return s

    # ---------- pinjaman ----------
    def ajukan_pinjaman(self, id_anggota, nominal):
        if self.cari_anggota(id_anggota) is None:
            return None
        self._n_pinjaman += 1
        p = Pinjaman(f"P{self._n_pinjaman:05d}", id_anggota, nominal, "Menunggu")
        self.pinjaman_ht.insert(p.id_pinjaman, p)
        self.antrean.enqueue(p)
        return p

    def cari_pinjaman(self, id_pinjaman):
        return self.pinjaman_ht.search(id_pinjaman)

    def proses_antrean(self, tanggal=None):
        """Proses pengajuan terdepan (FIFO). Disetujui jika nominal <= 3x total simpanan."""
        p = self.antrean.dequeue()
        if p is None:
            return None
        batas = RASIO_PINJAMAN * self.total_simpanan(p.id_anggota)
        if p.nominal <= batas:
            p.status = "Disetujui"
            t = self._catat("PENCAIRAN", p.nominal, f"Pencairan pinjaman {p.id_pinjaman}",
                            p.id_anggota, tanggal)
            self.undo_stack.push(("PENCAIRAN", t, p))
        else:
            p.status = "Ditolak"
        return p, batas

    # ---------- koreksi (undo) ----------
    def batalkan_transaksi_terakhir(self):
        aksi = self.undo_stack.pop()
        if aksi is None:
            return None
        jenis, trx, obj = aksi
        if jenis == "SETORAN":
            self.simpanan.remove_if(lambda s: s.id_simpanan == obj.id_simpanan)
        elif jenis == "PENCAIRAN":
            obj.status = "Dibatalkan"
        self._catat("KOREKSI", trx.nominal, f"Pembatalan {trx.id_transaksi} ({jenis})", trx.id_anggota)
        return trx

    def riwayat_anggota(self, id_anggota):
        hasil = DynamicArray()
        for t in self.riwayat:
            if t.id_anggota == id_anggota:
                hasil.append(t)
        return hasil
