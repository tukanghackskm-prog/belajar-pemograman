import tkinter as tk
from tkinter import ttk, messagebox


class Tugas:
    def __init__(self, judul, mata_kuliah, status="Belum Selesai"):
        self.judul = judul
        self.mata_kuliah = mata_kuliah
        self.status = status


class ManajemenTugasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Manajemen Tugas (Treeview)")
        self.root.geometry("560x440")

        # List of objects untuk menyimpan kumpulan objek Tugas
        self.list_tugas = [
            Tugas("Laporan Praktikum GUI", "Pemrograman Berorientasi Objek"),
            Tugas("Latihan Query JOIN", "Basis Data")
        ]

        self.buat_widget()
        self.tampilkan_ke_treeview()

    def buat_widget(self):
        # Input Judul Tugas
        self.label_judul = tk.Label(self.root, text="Judul Tugas:")
        self.label_judul.pack(pady=(12, 2))
        self.entry_judul = tk.Entry(self.root, width=48)
        self.entry_judul.pack(pady=2)

        # Input Mata Kuliah
        self.label_matkul = tk.Label(self.root, text="Mata Kuliah:")
        self.label_matkul.pack(pady=(8, 2))
        self.entry_matkul = tk.Entry(self.root, width=48)
        self.entry_matkul.pack(pady=2)

        # Frame Tombol Aksi
        frame_btn = tk.Frame(self.root)
        frame_btn.pack(pady=10)

        self.btn_tambah = tk.Button(frame_btn, text="Tambah", command=self.tambah_tugas)
        self.btn_tambah.grid(row=0, column=0, padx=5)

        self.btn_edit = tk.Button(frame_btn, text="Edit", command=self.edit_tugas)
        self.btn_edit.grid(row=0, column=1, padx=5)

        self.btn_selesai = tk.Button(frame_btn, text="Tandai Selesai", command=self.tandai_selesai)
        self.btn_selesai.grid(row=0, column=2, padx=5)

        self.btn_hapus = tk.Button(frame_btn, text="Hapus", command=self.hapus_tugas)
        self.btn_hapus.grid(row=0, column=3, padx=5)

        # d. Komponen ttk.Treeview untuk menampilkan daftar tugas dalam bentuk tabel
        self.label_daftar = tk.Label(self.root, text="Daftar Tugas (Klik baris untuk edit/aksi):")
        self.label_daftar.pack(pady=(5, 4))

        kolom = ("no", "judul", "matkul", "status")
        self.tree_tugas = ttk.Treeview(self.root, columns=kolom, show="headings", height=10)

        self.tree_tugas.heading("no", text="No")
        self.tree_tugas.heading("judul", text="Judul Tugas")
        self.tree_tugas.heading("matkul", text="Mata Kuliah")
        self.tree_tugas.heading("status", text="Status")

        self.tree_tugas.column("no", width=40, anchor="center")
        self.tree_tugas.column("judul", width=200)
        self.tree_tugas.column("matkul", width=180)
        self.tree_tugas.column("status", width=110, anchor="center")

        self.tree_tugas.pack(pady=5)
        self.tree_tugas.bind("<<TreeviewSelect>>", self.isi_entry_dari_pilihan)

    def ambil_indeks_terpilih(self):
        pilihan = self.tree_tugas.selection()
        if not pilihan:
            return None
        # Mengambil nilai indeks dari iid baris Treeview
        return int(pilihan[0])

    def isi_entry_dari_pilihan(self, event):
        indeks = self.ambil_indeks_terpilih()
        if indeks is not None:
            tugas_terpilih = self.list_tugas[indeks]
            self.entry_judul.delete(0, tk.END)
            self.entry_judul.insert(0, tugas_terpilih.judul)
            self.entry_matkul.delete(0, tk.END)
            self.entry_matkul.insert(0, tugas_terpilih.mata_kuliah)

    def tambah_tugas(self):
        judul = self.entry_judul.get().strip()
        matkul = self.entry_matkul.get().strip()

        if judul == "" or matkul == "":
            messagebox.showwarning("Peringatan", "Judul tugas dan mata kuliah wajib diisi!")
            return

        self.list_tugas.append(Tugas(judul, matkul))
        self.bersihkan_entry()
        self.tampilkan_ke_treeview()

    def edit_tugas(self):
        indeks = self.ambil_indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas di tabel yang ingin diedit!")
            return

        judul_baru = self.entry_judul.get().strip()
        matkul_baru = self.entry_matkul.get().strip()

        if judul_baru == "" or matkul_baru == "":
            messagebox.showwarning("Peringatan", "Judul dan mata kuliah baru tidak boleh kosong!")
            return

        self.list_tugas[indeks].judul = judul_baru
        self.list_tugas[indeks].mata_kuliah = matkul_baru
        self.bersihkan_entry()
        self.tampilkan_ke_treeview()

    def tandai_selesai(self):
        indeks = self.ambil_indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas terlebih dahulu!")
            return

        self.list_tugas[indeks].status = "Selesai"
        self.bersihkan_entry()
        self.tampilkan_ke_treeview()

    def hapus_tugas(self):
        indeks = self.ambil_indeks_terpilih()
        if indeks is None:
            messagebox.showwarning("Peringatan", "Pilih tugas yang akan dihapus!")
            return

        self.list_tugas.pop(indeks)
        self.bersihkan_entry()
        self.tampilkan_ke_treeview()

    def bersihkan_entry(self):
        self.entry_judul.delete(0, tk.END)
        self.entry_matkul.delete(0, tk.END)

    # Menampilkan seluruh objek Tugas dari list_tugas ke dalam Treeview
    def tampilkan_ke_treeview(self):
        for item in self.tree_tugas.get_children():
            self.tree_tugas.delete(item)

        for idx, tugas in enumerate(self.list_tugas):
            self.tree_tugas.insert(
                "", tk.END, iid=str(idx),
                values=(idx + 1, tugas.judul, tugas.mata_kuliah, tugas.status)
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = ManajemenTugasApp(root)
    root.mainloop()
