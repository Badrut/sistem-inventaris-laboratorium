from barang import Barang
 
 
class DataInventaris:
    def __init__(self, db):
        self.db = db
        self.data = {}
        for kode, nama, kategori, jumlah, kondisi in self.db.semua_barang():
            self.data[kode] = Barang(kode, nama, kategori, jumlah, kondisi)
 
    def tambah(self, barang):
        if barang.kode in self.data:
            return False
        self.data[barang.kode] = barang
        self.simpan(barang)
        return True
 
    def semua(self):
        return list(self.data.values())
 
    def cari(self, kata):
        kata = kata.lower()
        hasil = []
        for barang in self.data.values():
            if kata == barang.kode.lower() or kata in barang.nama.lower():
                hasil.append(barang)
        return hasil
 
    def ambil(self, kode):
        return self.data.get(kode)
 
    def hapus(self, kode):
        if kode in self.data:
            del self.data[kode]
            self.db.hapus_barang(kode)
            return True
        return False
 
    def simpan(self, barang, jenis=None, jumlah=0):
        self.db.simpan_barang(barang.kode, barang.nama, barang.kategori,
                              barang.jumlah, barang.kondisi)
        if jenis:
            self.db.catat_riwayat(barang.kode, jenis, jumlah)


if __name__ == "__main__":
    from database import Database
 
    data = DataInventaris(Database(":memory:"))
    pc = Barang("PC-001", "PC Dell", "Komputer", 20, "Baik")
    print("Tambah:", data.tambah(pc))
    print("Tambah lagi:", data.tambah(pc))
    print("Cari dell:", len(data.cari("dell")))
    print("Cari kode:", data.cari("pc-001")[0].nama)
    pc.kurangi_stok(5)
    data.simpan(pc, "keluar", 5)
    print("Stok:", data.ambil("PC-001").jumlah)
    print("Di database:", len(data.db.semua_barang()))
    print("Hapus:", data.hapus("PC-001"))
    print("Di database:", len(data.db.semua_barang()))
    print("Jumlah data:", len(data.semua()))

