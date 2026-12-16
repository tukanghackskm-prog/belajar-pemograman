# Belajar Pemrograman 🚀

Kumpulan hasil latihan pemrograman (Python, C++, algoritma, struktur data, dan GUI) sebagai bagian dari perjalanan belajar **Teknik Informatika** di **Sekolah Tinggi Teknologi Bontang**[cite: 8].

---

## 📂 Daftar File & Materi Praktikum

Repositori ini berisi implementasi konsep **Pemrograman Berorientasi Objek (OOP)**, pengelolaan koleksi data (*Collections*), penanganan *exception*, hingga aplikasi antarmuka grafis (*GUI*) berbasis **Python Tkinter**:

### 1. Dasar Pemrograman Berorientasi Objek (OOP)
| Nama File | Konsep Utama | Deskripsi Singkat |
| :--- | :--- | :--- |
| `OOP.py` | Class & Method Dasar | Implementasi kelas `Persegi` untuk menghitung luas dan keliling bangun datar[cite: 7]. |
| `class_object.py` | Class & Instansiasi Object | Pembuatan kelas `Dosen` dengan atribut `nama` dan `nidn` beserta method `perkenalan()`[cite: 12]. |
| `class_attribute.py` | Class vs Instance Attribute | Penerapan atribut kelas (`bahan_bakar`) dan atribut objek pada kelas `Kendaraan`[cite: 11]. |
| `access_modifier.py` | Encapsulation & Access Modifier | Penggunaan hak akses *public* (`nim`, `nama`), *protected* (`_semester`), dan *private* (`__ipk`) lengkap dengan *getter* & *setter* validasi pada kelas `Mahasiswa`[cite: 9]. |

### 2. Collections of Objects & Custom Exception
| Nama File | Konsep Utama | Deskripsi Singkat |
| :--- | :--- | :--- |
| `collections_objects.py` | List of Objects | Menyimpan kumpulan objek `Buku` ke dalam `list` dan fitur pencarian buku berdasarkan nama penulis[cite: 13]. |
| `directory_objects.py` | Dictionary of Objects | Menyimpan objek `Pelanggan` menggunakan `dictionary` dengan ID pelanggan sebagai *key* (CRUD sederhana)[cite: 15]. |
| `costum_expection.py` | Custom Exception Handling | Pembuatan kelas *exception* kustom (`UmurTidakValidError`, `UmurTerlaluMudaError`, `UmurTerlaluTuaError`, `AkunTidakDiizinkanError`) untuk validasi pendaftaran akun[cite: 14]. |

### 3. Aplikasi GUI (Python Tkinter)
| Nama File | Konsep Utama | Deskripsi Singkat |
| :--- | :--- | :--- |
| `celcius_farenheit.py` | GUI OOP Dasar | Aplikasi konversi suhu dari Celsius ke Fahrenheit menggunakan `tkinter` dan `messagebox` dengan struktur kelas `KonversiSuhuGUI`[cite: 10]. |
| `Management_tugas.py` | GUI + Collections (`ttk.Treeview`) | Aplikasi manajemen tugas kuliah menggunakan *list of objects* (`Tugas`) dan tabel interaktif `ttk.Treeview` dengan fitur **Tambah**, **Edit**, **Tandai Selesai**, dan **Hapus**[cite: 6]. |

---

## 🛠️ Teknologi yang Digunakan
* **Bahasa Pemrograman:** Python 3
* **Library GUI:** Tkinter (`tkinter`, `ttk`, `messagebox`)[cite: 6, 10]

---

## ▶️ Cara Menjalankan Program
1. Pastikan Python 3 sudah terinstal di perangkat Anda.
2. Clone repositori ini:
   ```bash
   git clone [https://github.com/Tukanghackskm/belajar-pemograman.git](https://github.com/Tukanghackskm/belajar-pemograman.git)
