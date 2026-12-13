from barang import Barang


class Menu:
    def __init__(self, data_inventaris):
        self.data = data_inventaris

    def tambah(self):
        kode = input("Kode barang: ").upper()
        nama = input("Nama barang: ")
        kategori = input("Kategori: ")
        jumlah = self.angka("Jumlah: ")
        kondisi = input("Kondisi (Baik/Rusak Ringan/Rusak Berat): ")
        barang = Barang(kode, nama, kategori, jumlah, kondisi)

        if self.data.tambah(barang):
            print("Barang berhasil ditambahkan")
        else:
            print("Kode barang sudah terdaftar")

    def tampilkan(self):
        daftar = self.data.semua()
        if not daftar:
            print("Inventaris masih kosong")
        for barang in daftar:
            print(barang.tampilkan_info())

    def cari(self):
        hasil = self.data.cari(input("Kode atau nama: "))
        if not hasil:
            print("Barang tidak ditemukan")
        for barang in hasil:
            print(barang.tampilkan_info())

    def angka(self, teks):
        try:
            return int(input(teks))
        except ValueError:
            raise ValueError("Input harus berupa angka")

    def ubah(self):
        barang = self.data.ambil(input("Kode barang: ").upper())
        if barang is None:
            print("Barang tidak ditemukan")
            return
        
        jumlah = self.angka("Jumlah baru: ")
        kondisi = input("Kondisi baru: ")
        barang.ubah_data(jumlah, kondisi)
        self.data.simpan(barang, "penyesuaian", jumlah)
        print("Data berhasil diubah")

    def hapus(self):
        kode = input("Kode barang: ").upper()
        if input("Yakin hapus? (y/n): ").lower() != "y":
            print("Penghapusan dibatalkan")
        elif self.data.hapus(kode):
            print("Barang berhasil dihapus")
        else:
            print("Barang tidak ditemukan")

    def ubah_stok(self, masuk):
        barang = self.data.ambil(input("Kode barang: ").upper())
        if barang is None:
            print("Barang tidak ditemukan")
            return
        jumlah = self.angka("Jumlah: ")

        if masuk:
            barang.tambah_stok(jumlah)
            self.data.simpan(barang, "masuk", jumlah)
        else:
            barang.kurangi_stok(jumlah)
            self.data.simpan(barang, "keluar", jumlah)
        print("Stok sekarang:", barang.jumlah)

    def jalankan(self):
        while True:
            print("=== INVENTARIS LAB KOMPUTER ===")
            print("1. Tambah Barang")
            print("2. Tampilkan Inventaris")
            print("3. Cari Barang")
            print("4. Ubah Jumlah / Kondisi")
            print("5. Hapus Barang")
            print("6. Barang Masuk")
            print("7. Barang Keluar")
            print("0. Keluar")
            pilihan = input("Pilih menu: ")
            if pilihan == "0":
                print("Program selesai")
                break

            try:
                if pilihan == "1":
                    self.tambah()
                elif pilihan == "2":
                    self.tampilkan()
                elif pilihan == "3":
                    self.cari()
                elif pilihan == "4":
                    self.ubah()
                elif pilihan == "5":
                    self.hapus()
                elif pilihan == "6":
                    self.ubah_stok(True)
                elif pilihan == "7":
                    self.ubah_stok(False)
                else:
                    print("Pilihan tidak valid")
            except ValueError as e:
                print("Gagal:", e)

if __name__ == "__main__":
    from database import Database
    from data_inventaris import DataInventaris

    Menu(DataInventaris(Database(":memory:"))).jalankan()
