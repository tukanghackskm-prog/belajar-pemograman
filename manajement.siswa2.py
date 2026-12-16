import tkinter as tk
from tkinter import ttk, messagebox, filedialog


# ==============================================================================
# 1. CLASS MAHASISWA
#    a. Atribut: nim, nama, jurusan, ipk
#    b. Methods: __init__, info, update_ipk
# ==============================================================================
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = float(ipk)

    def info(self):
        return f"NIM: {self.nim} | Nama: {self.nama} | Jurusan: {self.jurusan} | IPK: {self.ipk:.2f}"

    def update_ipk(self, ipk_baru):
        self.ipk = float(ipk_baru)


# ==============================================================================
# APLIKASI GUI SISTEM MANAJEMEN MAHASISWA (BAGIAN 2, 3, 4, DAN 5)
# ==============================================================================
class SistemManajemenMahasiswaApp:
    DAFTAR_JURUSAN = ["Teknik Informatika", "Sistem Informasi", "Teknik Elektro", "Teknik Mesin"]

    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa - Modul 5")
        self.root.geometry("700x600")

        # 2a. Dictionary menyimpan objek Mahasiswa dengan NIM sebagai key
        self.data_mahasiswa = {
            "202512006": Mahasiswa("202512006", "Dimas Pratama", "Teknik Informatika", 3.85),
            "202512007": Mahasiswa("202512007", "Siti Aminah", "Sistem Informasi", 3.70),
            "202512008": Mahasiswa("202512008", "Budi Santoso", "Teknik Informatika", 3.60),
            "202512009": Mahasiswa("202512009", "Rina Kartika", "Teknik Elektro", 3.92)
        }

        self.buat_widget()
        self.tampilkan_semua()

    def buat_widget(self):
        # ----------------------------------------------------------------------
        # 3a. Frame Input Data Mahasiswa (NIM, Nama, Jurusan, IPK)
        # ----------------------------------------------------------------------
        frame_input = tk.LabelFrame(self.root, text="Input Data Mahasiswa", padx=12, pady=10)
        frame_input.pack(fill="x", padx=15, pady=(12, 6))

        tk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky="w", pady=4)
        self.entry_nim = tk.Entry(frame_input, width=25)
        self.entry_nim.grid(row=0, column=1, padx=8, pady=4)

        tk.Label(frame_input, text="Nama:").grid(row=0, column=2, sticky="w", pady=4)
        self.entry_nama = tk.Entry(frame_input, width=28)
        self.entry_nama.grid(row=0, column=3, padx=8, pady=4)

        tk.Label(frame_input, text="Jurusan:").grid(row=1, column=0, sticky="w", pady=4)
        self.combo_jurusan = ttk.Combobox(
            frame_input,
            values=self.DAFTAR_JURUSAN,
            state="readonly",
            width=22
        )
        self.combo_jurusan.grid(row=1, column=1, padx=8, pady=4)

        tk.Label(frame_input, text="IPK:").grid(row=1, column=2, sticky="w", pady=4)
        self.entry_ipk = tk.Entry(frame_input, width=28)
        self.entry_ipk.grid(row=1, column=3, padx=8, pady=4)

        # ----------------------------------------------------------------------
        # 2b & 3b. Tombol Operasi CRUD (Create, Read, Update, Delete)
        # ----------------------------------------------------------------------
        frame_crud = tk.Frame(self.root)
        frame_crud.pack(pady=6)

        tk.Button(frame_crud, text="Tambah (Create)", width=15, command=self.tambah_mahasiswa).grid(row=0, column=0, padx=5)
        tk.Button(frame_crud, text="Tampilkan Semua (Read)", width=20, command=self.tampilkan_semua).grid(row=0, column=1, padx=5)
        tk.Button(frame_crud, text="Update Data / IPK", width=16, command=self.update_mahasiswa).grid(row=0, column=2, padx=5)
        tk.Button(frame_crud, text="Hapus (Delete)", width=15, command=self.hapus_mahasiswa).grid(row=0, column=3, padx=5)

        # ----------------------------------------------------------------------
        # 3d & 3e. Pencarian (NIM/Nama) & Filter Jurusan
        # ----------------------------------------------------------------------
        frame_filter = tk.LabelFrame(self.root, text="Pencarian & Filter Data", padx=12, pady=8)
        frame_filter.pack(fill="x", padx=15, pady=6)

        tk.Label(frame_filter, text="Cari NIM / Nama:").grid(row=0, column=0, sticky="w")
        self.entry_cari = tk.Entry(frame_filter, width=24)
        self.entry_cari.grid(row=0, column=1, padx=6)
        tk.Button(frame_filter, text="Cari", width=8, command=self.cari_mahasiswa).grid(row=0, column=2, padx=(0, 15))

        tk.Label(frame_filter, text="Filter Jurusan:").grid(row=0, column=3, sticky="w")
        self.combo_filter_jurusan = ttk.Combobox(
            frame_filter,
            values=["Semua Jurusan"] + self.DAFTAR_JURUSAN,
            state="readonly",
            width=20
        )
        self.combo_filter_jurusan.set("Semua Jurusan")
        self.combo_filter_jurusan.grid(row=0, column=4, padx=6)
        self.combo_filter_jurusan.bind("<<ComboboxSelected>>", self.filter_jurusan)

        # ----------------------------------------------------------------------
        # 3c. Treeview untuk Menampilkan Daftar Mahasiswa
        # ----------------------------------------------------------------------
        frame_tabel = tk.Frame(self.root)
        frame_tabel.pack(fill="both", expand=True, padx=15, pady=6)

        kolom = ("nim", "nama", "jurusan", "ipk")
        self.tree = ttk.Treeview(frame_tabel, columns=kolom, show="headings", height=9)

        self.tree.heading("nim", text="NIM")
        self.tree.heading("nama", text="Nama Mahasiswa")
        self.tree.heading("jurusan", text="Jurusan")
        self.tree.heading("ipk", text="IPK")

        self.tree.column("nim", width=110, anchor="center")
        self.tree.column("nama", width=210)
        self.tree.column("jurusan", width=200)
        self.tree.column("ipk", width=80, anchor="center")

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form_dari_tabel)

        # ----------------------------------------------------------------------
        # 4. Frame Fitur Tambahan (4a, 4b, 4c)
        # ----------------------------------------------------------------------
        frame_tambahan = tk.LabelFrame(self.root, text="Fitur Tambahan", padx=12, pady=8)
        frame_tambahan.pack(fill="x", padx=15, pady=(4, 14))

        tk.Button(frame_tambahan, text="4a. Rata-rata IPK", width=18, command=self.hitung_rata_ipk).grid(row=0, column=0, padx=6)
        tk.Button(frame_tambahan, text="4b. IPK Tertinggi", width=18, command=self.tampilkan_ipk_tertinggi).grid(row=0, column=1, padx=6)
        tk.Button(frame_tambahan, text="4c. Eksport ke File (.txt)", width=22, command=self.eksport_ke_txt).grid(row=0, column=2, padx=6)

    # ==========================================================================
    # 5d. VALIDASI INPUT TERPUSAT
    # ==========================================================================
    def validasi_input(self, cek_duplikat_nim=False):
        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.combo_jurusan.get().strip()
        ipk_str = self.entry_ipk.get().strip().replace(",", ".")

        # 1. Validasi field kosong
        if not nim or not nama or not jurusan or not ipk_str:
            messagebox.showwarning("Validasi Gagal", "Semua field (NIM, Nama, Jurusan, IPK) wajib diisi!")
            return None

        # 2. Validasi NIM harus angka dan minimal 5 digit
        if not nim.isdigit() or len(nim) < 5:
            messagebox.showerror("Validasi Gagal", "NIM harus berupa angka minimal 5 digit!")
            return None

        # 3. Validasi duplikasi NIM (khusus saat tambah data baru)
        if cek_duplikat_nim and nim in self.data_mahasiswa:
            messagebox.showerror("Validasi Gagal", f"NIM {nim} sudah terdaftar dalam sistem!")
            return None

        # 4. Validasi Nama tidak boleh berisi angka
        if any(karakter.isdigit() for karakter in nama):
            messagebox.showerror("Validasi Gagal", "Nama mahasiswa tidak boleh mengandung angka!")
            return None

        # 5. Validasi Jurusan harus sesuai daftar pilihan
        if jurusan not in self.DAFTAR_JURUSAN:
            messagebox.showerror("Validasi Gagal", "Pilih jurusan yang tersedia pada daftar!")
            return None

        # 6. Validasi IPK harus berupa angka desimal dalam rentang 0.00 - 4.00
        try:
            ipk = float(ipk_str)
            if not (0.0 <= ipk <= 4.0):
                raise ValueError
        except ValueError:
            messagebox.showerror("Validasi Gagal", "IPK harus berupa angka valid antara 0.00 sampai 4.00!")
            return None

        return nim, nama, jurusan, ipk

    # ==========================================================================
    # FUNGSI BANTU FORM & TABEL
    # ==========================================================================
    def isi_form_dari_tabel(self, event):
        pilihan = self.tree.selection()
        if pilihan:
            nim_terpilih = str(self.tree.item(pilihan[0])["values"][0])
            if nim_terpilih in self.data_mahasiswa:
                mhs = self.data_mahasiswa[nim_terpilih]
                self.bersihkan_form()
                self.entry_nim.insert(0, mhs.nim)
                self.entry_nama.insert(0, mhs.nama)
                self.combo_jurusan.set(mhs.jurusan)
                self.entry_ipk.insert(0, f"{mhs.ipk:.2f}")

    def bersihkan_form(self):
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.combo_jurusan.set("")
        self.entry_ipk.delete(0, tk.END)

    def muat_ke_treeview(self, daftar_objek):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for mhs in daftar_objek:
            self.tree.insert("", tk.END, values=(mhs.nim, mhs.nama, mhs.jurusan, f"{mhs.ipk:.2f}"))

    # ==========================================================================
    # OPERASI CRUD (BAGIAN 2b & 3b)
    # ==========================================================================
    def tambah_mahasiswa(self):
        hasil_validasi = self.validasi_input(cek_duplikat_nim=True)
        if hasil_validasi is None:
            return

        nim, nama, jurusan, ipk = hasil_validasi
        self.data_mahasiswa[nim] = Mahasiswa(nim, nama, jurusan, ipk)
        self.bersihkan_form()
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"Data mahasiswa {nama} berhasil ditambahkan.")

    def tampilkan_semua(self):
        self.combo_filter_jurusan.set("Semua Jurusan")
        self.entry_cari.delete(0, tk.END)
        self.muat_ke_treeview(self.data_mahasiswa.values())

    def update_mahasiswa(self):
        nim_cek = self.entry_nim.get().strip()
        if nim_cek not in self.data_mahasiswa:
            messagebox.showwarning("Validasi Gagal", "Pilih data mahasiswa di tabel atau masukkan NIM yang sudah terdaftar!")
            return

        hasil_validasi = self.validasi_input(cek_duplikat_nim=False)
        if hasil_validasi is None:
            return

        nim, nama, jurusan, ipk = hasil_validasi
        mhs = self.data_mahasiswa[nim]
        mhs.nama = nama
        mhs.jurusan = jurusan
        mhs.update_ipk(ipk)

        self.bersihkan_form()
        self.tampilkan_semua()
        messagebox.showinfo("Sukses", f"Data NIM {nim} berhasil diperbarui.\n{mhs.info()}")

    def hapus_mahasiswa(self):
        nim = self.entry_nim.get().strip()
        if not nim:
            messagebox.showwarning("Validasi Gagal", "Pilih data mahasiswa di tabel atau masukkan NIM yang akan dihapus!")
            return

        if nim not in self.data_mahasiswa:
            messagebox.showerror("Validasi Gagal", f"NIM {nim} tidak ditemukan dalam data!")
            return

        konfirmasi = messagebox.askyesno("Konfirmasi Hapus", f"Yakin ingin menghapus data NIM {nim}?")
        if konfirmasi:
            mhs_dihapus = self.data_mahasiswa.pop(nim)
            self.bersihkan_form()
            self.tampilkan_semua()
            messagebox.showinfo("Sukses", f"Mahasiswa {mhs_dihapus.nama} (NIM: {nim}) berhasil dihapus.")

    # ==========================================================================
    # PENCARIAN & FILTER (BAGIAN 3d & 3e)
    # ==========================================================================
    def cari_mahasiswa(self):
        kata_kunci = self.entry_cari.get().strip().lower()
        if not kata_kunci:
            messagebox.showinfo("Info Pencarian", "Masukkan kata kunci NIM atau Nama terlebih dahulu.")
            self.tampilkan_semua()
            return

        hasil = [
            mhs for mhs in self.data_mahasiswa.values()
            if kata_kunci in mhs.nim.lower() or kata_kunci in mhs.nama.lower()
        ]
        if not hasil:
            messagebox.showinfo("Hasil Pencarian", f"Data dengan kata kunci '{kata_kunci}' tidak ditemukan.")
        self.muat_ke_treeview(hasil)

    def filter_jurusan(self, event=None):
        jurusan_dipilih = self.combo_filter_jurusan.get()
        if jurusan_dipilih == "Semua Jurusan":
            self.muat_ke_treeview(self.data_mahasiswa.values())
        else:
            hasil = [
                mhs for mhs in self.data_mahasiswa.values()
                if mhs.jurusan == jurusan_dipilih
            ]
            self.muat_ke_treeview(hasil)

    # ==========================================================================
    # FITUR TAMBAHAN (BAGIAN 4a, 4b, DAN 4c)
    # ==========================================================================
    def hitung_rata_ipk(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("Rata-rata IPK", "Data mahasiswa masih kosong.")
            return

        total_ipk = sum(mhs.ipk for mhs in self.data_mahasiswa.values())
        rata_rata = total_ipk / len(self.data_mahasiswa)
        messagebox.showinfo(
            "Rata-rata IPK",
            f"Jumlah Mahasiswa: {len(self.data_mahasiswa)}\nRata-rata IPK: {rata_rata:.2f}"
        )

    def tampilkan_ipk_tertinggi(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("IPK Tertinggi", "Data mahasiswa masih kosong.")
            return

        mhs_terbaik = max(self.data_mahasiswa.values(), key=lambda m: m.ipk)
        messagebox.showinfo(
            "Mahasiswa IPK Tertinggi",
            f"Mahasiswa dengan IPK Tertinggi:\n\n{mhs_terbaik.info()}"
        )

    def eksport_ke_txt(self):
        if not self.data_mahasiswa:
            messagebox.showwarning("Peringatan", "Tidak ada data mahasiswa untuk dieksport!")
            return

        lokasi_file = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")],
            initialfile="data_mahasiswa.txt",
            title="Simpan Data Mahasiswa"
        )

        if lokasi_file:
            with open(lokasi_file, "w", encoding="utf-8") as file:
                file.write("=== DAFTAR DATA MAHASISWA ===\n\n")
                for mhs in self.data_mahasiswa.values():
                    file.write(mhs.info() + "\n")

                total_ipk = sum(mhs.ipk for mhs in self.data_mahasiswa.values())
                rata_rata = total_ipk / len(self.data_mahasiswa)
                file.write(f"\nTotal Mahasiswa: {len(self.data_mahasiswa)}\n")
                file.write(f"Rata-rata IPK   : {rata_rata:.2f}\n")

            messagebox.showinfo("Eksport Berhasil", f"Data berhasil dieksport ke:\n{lokasi_file}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemManajemenMahasiswaApp(root)
    root.mainloop()
