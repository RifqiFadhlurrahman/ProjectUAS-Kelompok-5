"""Model data (ADT/kelas entitas) untuk Sistem Koperasi Simpan Pinjam."""


class Anggota:
    def __init__(self, id_anggota, nama, alamat, kontak):
        self.id_anggota = id_anggota
        self.nama = nama
        self.alamat = alamat
        self.kontak = kontak

    def __str__(self):
        return f"{self.id_anggota} | {self.nama:<22} | {self.alamat:<18} | {self.kontak}"


class Simpanan:
    def __init__(self, id_simpanan, id_anggota, jenis, nominal, tanggal):
        self.id_simpanan = id_simpanan
        self.id_anggota = id_anggota
        self.jenis = jenis          # Pokok / Wajib / Sukarela
        self.nominal = nominal
        self.tanggal = tanggal

    def __str__(self):
        return (f"{self.id_simpanan} | {self.id_anggota} | {self.jenis:<9} | "
                f"Rp{self.nominal:>12,} | {self.tanggal}")


class Pinjaman:
    def __init__(self, id_pinjaman, id_anggota, nominal, status="Menunggu"):
        self.id_pinjaman = id_pinjaman
        self.id_anggota = id_anggota
        self.nominal = nominal
        self.status = status        # Menunggu / Disetujui / Ditolak / Dibatalkan

    def __str__(self):
        return (f"{self.id_pinjaman} | {self.id_anggota} | "
                f"Rp{self.nominal:>12,} | {self.status}")


class Transaksi:
    def __init__(self, id_transaksi, tanggal, jenis, nominal, keterangan, id_anggota=""):
        self.id_transaksi = id_transaksi
        self.tanggal = tanggal
        self.jenis = jenis          # SETORAN / PENCAIRAN / KOREKSI
        self.nominal = nominal
        self.keterangan = keterangan
        self.id_anggota = id_anggota  # atribut bantu untuk filter riwayat per anggota

    def __str__(self):
        return (f"{self.id_transaksi} | {self.tanggal} | {self.jenis:<9} | "
                f"Rp{self.nominal:>12,} | {self.keterangan}")


class Unit:
    def __init__(self, id_unit, nama):
        self.id_unit = id_unit
        self.nama = nama

    def __str__(self):
        return f"{self.id_unit} - {self.nama}"
