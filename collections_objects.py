class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"{self.judul} - Penulis: {self.penulis} ({self.tahun})"


# b. Membuat list yang berisi 5 objek Buku
daftar_buku = [
    Buku("Pemrograman Python", "Andi Pratama", 2022),
    Buku("Struktur Data & Algoritma", "Rina Kartika", 2020),
    Buku("Basis Data Lanjut", "Dimas Pratama", 2024),
    Buku("Jaringan Komputer Dasar", "Siti Aminah", 2019),
    Buku("Kecerdasan Buatan", "Budi Santoso", 2023)
]


# c. Fungsi untuk mencari buku berdasarkan penulis
def cari_buku_by_penulis(daftar, nama_penulis):
    print(f"=== Hasil Pencarian Penulis: {nama_penulis} ===")
    ditemukan = False
    for buku in daftar:
        if nama_penulis.lower() in buku.penulis.lower():
            print(buku.info())
            ditemukan = True
    if not ditemukan:
        print("Buku tidak ditemukan.")


# Pemanggilan fungsi pencarian
cari_buku_by_penulis(daftar_buku, "Dimas Pratama")
