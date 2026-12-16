import tkinter as tk
from tkinter import messagebox


# b. Fungsi untuk menampilkan isi Entry di messagebox
def tampilkan_pesan():
    teks = entry_input.get()
    messagebox.showinfo("Info Input", f"Isi Entry: {teks}")


# c. Fungsi untuk menghapus isi Entry
def hapus_isi():
    entry_input.delete(0, tk.END)


# Membuat window utama
root = tk.Tk()
root.title("Aplikasi GUI Sederhana")
root.geometry("300x190")

# 1. Komponen Label
label_judul = tk.Label(root, text="Masukkan Teks:")
label_judul.pack(pady=(15, 5))

# 2. Komponen Entry
entry_input = tk.Entry(root, width=25)
entry_input.pack(pady=5)

# 3. Komponen Button Tampilkan
btn_tampil = tk.Button(root, text="Tampilkan", command=tampilkan_pesan)
btn_tampil.pack(pady=5)

# 4. Komponen Button Hapus
btn_hapus = tk.Button(root, text="Hapus", command=hapus_isi)
btn_hapus.pack(pady=5)

root.mainloop()
