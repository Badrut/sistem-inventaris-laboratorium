class Barang:
    def __init__(self, kode, nama, kategori, jumlah, kondisi):
        if jumlah < 0:
            raise ValueError("Jumlah tidak boleh negatif")
        self.kode = kode
        self.nama = nama
        self.kategori = kategori
        self.jumlah = jumlah
        self.kondisi = kondisi
 
    def tambah_stok(self, n):
        if n <= 0:
            raise ValueError("Jumlah masuk harus lebih dari 0")
        self.jumlah += n
 
    def kurangi_stok(self, n):
        if n <= 0:
            raise ValueError("Jumlah keluar harus lebih dari 0")
        if self.jumlah - n < 0:
            raise ValueError("Stok tidak mencukupi")
        self.jumlah -= n
 
    def ubah_data(self, jumlah, kondisi):
        if jumlah < 0:
            raise ValueError("Jumlah tidak boleh negatif")
        self.jumlah = jumlah
        self.kondisi = kondisi
 
    def tampilkan_info(self):
        return (f"{self.kode} | {self.nama} | {self.kategori} | "
                f"Jumlah: {self.jumlah} | Kondisi: {self.kondisi}")

if __name__ == "__main__":
    b = Barang("PC-001", "PC Dell", "Komputer", 20, "Baik")
    print(b.tampilkan_info())
    b.tambah_stok(5)
    print(b.jumlah)
    b.kurangi_stok(10)
    print(b.jumlah)
    try:
        b.kurangi_stok(100)
    except ValueError as e:
        print("Ditolak:", e)
    print(b.jumlah)


