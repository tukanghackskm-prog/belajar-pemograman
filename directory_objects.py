class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"ID: {self.id_pelanggan} | Nama: {self.nama} | Email: {self.email}"


# b. Dictionary yang menyimpan objek Pelanggan dengan id sebagai key
daftar_pelanggan = {
    "P001": Pelanggan("P001", "Dimas Pratama", "dimas@email.com"),
    "P002": Pelanggan("P002", "Siti Aminah", "siti@email.com"),
    "P003": Pelanggan("P003", "Budi Santoso", "budi@email.com")
}


# c. Fungsi menambah, menghapus, dan mencari pelanggan
def tambah_pelanggan(data, id_pelanggan, nama, email):
    if id_pelanggan in data:
        print(f"Gagal menambah: ID {id_pelanggan} sudah terdaftar.")
    else:
        data[id_pelanggan] = Pelanggan(id_pelanggan, nama, email)
        print(f"Pelanggan {nama} (ID: {id_pelanggan}) berhasil ditambahkan.")


def hapus_pelanggan(data, id_pelanggan):
    if id_pelanggan in data:
        pelanggan_dihapus = data.pop(id_pelanggan)
        print(f"Pelanggan {pelanggan_dihapus.nama} (ID: {id_pelanggan}) berhasil dihapus.")
    else:
        print(f"Gagal menghapus: ID {id_pelanggan} tidak ditemukan.")


def cari_pelanggan(data, id_pelanggan):
    if id_pelanggan in data:
        print("Data ditemukan ->", data[id_pelanggan].info())
    else:
        print(f"Pelanggan dengan ID {id_pelanggan} tidak ditemukan.")


# d. Fungsi untuk menampilkan seluruh data pelanggan
def tampilkan_semua_pelanggan(data):
    print("=== Seluruh Data Pelanggan ===")
    if not data:
        print("Belum ada data pelanggan.")
    else:
        for pelanggan in data.values():
            print(pelanggan.info())


# Contoh pemanggilan fungsi
tambah_pelanggan(daftar_pelanggan, "P004", "Rina Kartika", "rina@email.com")
cari_pelanggan(daftar_pelanggan, "P001")
hapus_pelanggan(daftar_pelanggan, "P002")

print()
tampilkan_semua_pelanggan(daftar_pelanggan)
