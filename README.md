# Aplikasi Inventaris Laboratorium Komputer

## Deskripsi dan tujuan
Aplikasi Inventaris Laboratorium Komputer adalah aplikasi berbasis CLI (*Command Line Interface*) menggunakan Python dan SQLite untuk mencatat, memantau, dan mengelola data perangkat di laboratorium komputer. Aplikasi ini menyelesaikan permasalahan pencatatan inventaris secara manual yang rentan terhadap kesalahan perhitungan stok, duplikasi kode barang, dan tidak tercatatnya riwayat keluar-masuk barang. Tujuannya adalah menyediakan sistem pengelolaan inventaris yang terstruktur, menjaga validitas data agar stok tidak bernilai negatif, serta menyimpan data barang beserta riwayat perubahan stok secara permanen.

## Fitur
- Tambah, tampilkan, cari, ubah, dan hapus barang
- Barang masuk dan barang keluar (stok tidak boleh negatif)
- Data tersimpan permanen di SQLite beserta riwayat stok

## Struktur file
- `main.py` — Titik masuk aplikasi yang menginisialisasi database, data inventaris, dan menu.
- `database.py` — Pengelolaan koneksi SQLite, tabel `barang`, dan tabel `riwayat_stok`.
- `barang.py` — Model `Barang` beserta validasi stok dan perubahan data barang.
- `data_inventaris.py` — Pengelolaan koleksi barang (tambah, tampil, cari, ambil, ubah, hapus) yang tersinkronisasi dengan database.
- `menu.py` — Antarmuka menu interaktif berbasis terminal dan penanganan validasi input pengguna.

## Cara menjalankan
```bash
python main.py
```

## Anggota dan peran
| Nama | NIM | Peran | File |
|------|-----|-------|------|
| Muhammad Badruttamam | 21106232610053 | Developer 1 (Leader) | main.py, database.py |
| Alexander Henrry Kent Abimanyu | 21106232610008 | Developer 2 | barang.py |
| Asti Handayani | 21106232610019 | Developer 3 | data_inventaris.py |
| Vania Puspita Sari | 21106232610084 | Developer 4 | menu.py |

## Ringkasan pengujian
Pengujian dilakukan pada tingkat unit per modul (`database.py`, `barang.py`, `data_inventaris.py`) menggunakan SQLite `:memory:` serta pengujian integrasi antarmuka (`menu.py`) dan persistensi database (`main.py`). Seluruh skenario pengujian berjalan dengan baik tanpa error.

| No | Modul / Fitur | Skenario Pengujian | Hasil yang Diharapkan | Status |
|----|---------------|--------------------|-----------------------|--------|
| 1 | `database.py` | Simpan barang, catat riwayat stok, dan hapus barang | Data tersimpan di tabel `barang` dan `riwayat_stok`, lalu terhapus saat dihapus | Lulus |
| 2 | `database.py` | Simpan barang dengan jumlah negatif (`-1`) | Ditolak oleh constraint SQLite (`IntegrityError`) | Lulus |
| 3 | `barang.py` | Tambah stok, kurangi stok, dan kurangi stok melebihi jumlah tersedia | Stok bertambah/berkurang sesuai nilai; pengurangan berlebih ditolak (`ValueError: Stok tidak mencukupi`) | Lulus |
| 4 | `data_inventaris.py` | Tambah barang baru dan tambah ulang dengan kode yang sama | Penambahan pertama berhasil (`True`), kode duplikat ditolak (`False`) | Lulus |
| 5 | `data_inventaris.py` | Cari barang berdasarkan nama dan kode (tidak sensitif huruf besar/kecil) | Mengembalikan daftar barang yang sesuai | Lulus |
| 6 | `menu.py` | Seluruh menu CRUD, barang masuk/keluar, konfirmasi/batal hapus, serta input tidak valid (non-angka, jumlah `<= 0`/negatif, pilihan salah) | Setiap operasi berjalan sesuai alur dan input tidak valid ditangani dengan pesan kesalahan tanpa menghentikan program | Lulus |
| 7 | `main.py` (Integrasi) | Tambah barang dan ubah stok, tutup aplikasi, lalu jalankan ulang | Data barang dan riwayat stok (`masuk`, `keluar`, `penyesuaian`) tetap tersimpan dan termuat kembali dari `inventaris.db` | Lulus |

