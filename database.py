import sqlite3
from datetime import datetime
 
NAMA_DB = "inventaris.db"
 
 
class Database:
    def __init__(self, path=NAMA_DB):
        self.conn = sqlite3.connect(path)
        self.buat_tabel()
 
    def buat_tabel(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS barang (
                kode TEXT PRIMARY KEY,
                nama TEXT NOT NULL,
                kategori TEXT,
                jumlah INTEGER NOT NULL CHECK (jumlah >= 0),
                kondisi TEXT
            )""")
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS riwayat_stok (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                kode TEXT NOT NULL,
                jenis TEXT NOT NULL,
                jumlah INTEGER NOT NULL,
                waktu TEXT NOT NULL,
                catatan TEXT
            )""")
        self.conn.commit()
 
    def semua_barang(self):
        return self.conn.execute(
            "SELECT kode, nama, kategori, jumlah, kondisi "
            "FROM barang ORDER BY kode").fetchall()
 
    def simpan_barang(self, kode, nama, kategori, jumlah, kondisi):
        self.conn.execute(
            "INSERT OR REPLACE INTO barang VALUES (?, ?, ?, ?, ?)",
            (kode, nama, kategori, jumlah, kondisi))
        self.conn.commit()
 
    def hapus_barang(self, kode):
        self.conn.execute("DELETE FROM barang WHERE kode = ?", (kode,))
        self.conn.commit()
 
    def catat_riwayat(self, kode, jenis, jumlah, catatan=""):
        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.conn.execute(
            "INSERT INTO riwayat_stok (kode, jenis, jumlah, waktu, catatan) "
            "VALUES (?, ?, ?, ?, ?)", (kode, jenis, jumlah, waktu, catatan))
        self.conn.commit()
 
    def riwayat_barang(self, kode):
        return self.conn.execute(
            "SELECT jenis, jumlah, waktu FROM riwayat_stok "
            "WHERE kode = ? ORDER BY id", (kode,)).fetchall()

if __name__ == "__main__":
    db = Database(":memory:")
    db.simpan_barang("PC-001", "PC Dell", "Komputer", 20, "Baik")
    print("Jumlah barang:", len(db.semua_barang()))
    db.catat_riwayat("PC-001", "masuk", 5)
    print("Riwayat:", [r[:2] for r in db.riwayat_barang("PC-001")])
    try:
        db.simpan_barang("PC-002", "Monitor", "Komputer", -1, "Baik")
    except Exception as e:
        print("Ditolak database:", type(e).__name__)
    db.hapus_barang("PC-001")
    print("Jumlah barang:", len(db.semua_barang()))
