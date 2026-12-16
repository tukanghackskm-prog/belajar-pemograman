import tkinter as tk
from tkinter import messagebox


class KonversiSuhuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu (Celsius ke Fahrenheit)")
        self.root.geometry("350x230")
        self.buat_widget()

    # Method khusus untuk mengorganisir seluruh komponen GUI
    def buat_widget(self):
        self.label_celsius = tk.Label(self.root, text="Masukkan Suhu (Celsius):")
        self.label_celsius.pack(pady=(15, 5))

        self.entry_celsius = tk.Entry(self.root, width=25)
        self.entry_celsius.pack(pady=5)

        self.btn_konversi = tk.Button(self.root, text="Konversi", command=self.konversi_suhu)
        self.btn_konversi.pack(pady=5)

        self.btn_hapus = tk.Button(self.root, text="Hapus", command=self.hapus_input)
        self.btn_hapus.pack(pady=5)

        self.label_hasil = tk.Label(self.root, text="Hasil: -", font=("Arial", 11, "bold"))
        self.label_hasil.pack(pady=10)

    def konversi_suhu(self):
        try:
            celsius = float(self.entry_celsius.get())
            fahrenheit = (celsius * 9 / 5) + 32
            self.label_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")
        except ValueError:
            messagebox.showerror("Error", "Masukkan angka suhu yang valid!")

    def hapus_input(self):
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: -")


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhuGUI(root)
    root.mainloop()
