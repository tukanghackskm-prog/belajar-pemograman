class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass


class UmurTerlaluMudaError(Exception):
    """Kesalahan untuk umur yang terlalu muda (< 5)."""
    pass


class UmurTerlaluTuaError(Exception):
    """Kesalahan untuk umur yang terlalu tua (> 100)."""
    pass


class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur kurang dari 18 tahun untuk pendaftaran akun."""
    pass


def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda, minimal harus 5 tahun!")
    if umur > 150:
        raise UmurTidakValidError("Umur terlalu besar, periksa kembali input.")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua, maksimal adalah 100 tahun!")
    return umur


def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Pendaftaran akun ditolak! Minimal umur adalah 18 tahun.")
    print("Akun berhasil didaftarkan!")


if __name__ == "__main__":
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
            daftar_akun(umur)
        except ValueError:
            print("Input harus berupa bilangan bulat!")
        except UmurTidakValidError as e:
            print(e)
        except UmurTerlaluMudaError as e:
            print(e)
        except UmurTerlaluTuaError as e:
            print(e)
        except AkunTidakDiizinkanError as e:
            print(e)
        else:
            print("Umur berhasil disimpan:", umur)
            break
