import os
from konfigurasi import FILE_TARIF_DENDA

def baca():
    data = {}
    if os.path.exists(FILE_TARIF_DENDA):
        with open(FILE_TARIF_DENDA) as f:
            for baris in f:
                b = baris.strip().split(",")
                if len(b) == 4 and b[0] in ("mobil", "motor") and b[1].isdigit() and b[2].isdigit() and b[3].isdigit():
                    data[b[0]] = [int(b[1]), int(b[2]),  int(b[3])]
    return data

def tulis(data):
    with open(FILE_TARIF_DENDA, "w") as f:
        for jenis, (tarif, batas, denda) in data.items():
            f.write(f"{jenis},{tarif},{batas},{denda}\n")

def ambil(jenis):
    return baca().get(jenis)

def rp(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")

def lihat():
    print("\n=== Tarif dan Denda ===")
    data = baca()
    print(f"{'Jenis':<8}{'Tarif':<14}{'Batas':<10}{'Denda'}")
    print("-" * 46)
    for jenis in ("mobil", "motor"):
        if jenis in data:
            tarif, batas, denda = data[jenis]
            print(f"{jenis.capitalize():<8}{rp(tarif):<14}{str(batas) + ' jam':<10}{rp(denda)}")
        else:
            print(f"{jenis.capitalize():<8}belum diatur")

def minta_angka(pesan, lama):
    teks = input(pesan).strip()
    if teks == "" and lama is not None:
        return lama  
    if teks.isdigit():
        return int(teks)
    return None

def simpan(jenis, tarif, batas, denda):
    if None in (tarif, batas, denda):
        print("Semua isian harus berupa angka.")
    elif tarif < 1 or batas < 1 or denda < 1:
        print("Tarif, batas dan denda minimal 1.")
    else:
        data = baca()
        data[jenis] = [tarif, batas, denda]
        tulis(data)
        print(f"Tarif dan denda {jenis.capitalize()} tersimpan.")

def tambah(jenis):
    print(f"\nTambah tarif dan denda {jenis.capitalize()}")
    tarif = minta_angka("Tarif : ", None)
    batas = minta_angka("batas (per jam): ", None)
    denda = minta_angka("Denda : ", None)
    simpan(jenis, tarif, batas, denda)

def edit(jenis):
    lama = baca()[jenis]
    print(f"\nEdit tarif dan denda {jenis.capitalize()}")
    print("Kosongkan jika tidak ingin diubah.")
    tarif = minta_angka(f"Tarif [{lama[0]}]: ", lama[0])
    batas = minta_angka(f"Batas (per jam)[{lama[1]}]: ", lama[1])
    denda = minta_angka(f"Denda [{lama[2]}]: ", lama[2])
    simpan(jenis, tarif, batas, denda)

def kelola(jenis):
    if jenis in baca():
        edit(jenis)
    else:
        tambah(jenis)

def menu():
    while True:
        lihat()
        data = baca()
        aksi_mobil = "Edit" if "mobil" in data else "Tambah"
        aksi_motor = "Edit" if "motor" in data else "Tambah"
        print(f"\n1. {aksi_mobil} tarif dan denda Mobil")
        print(f"2. {aksi_motor} tarif dan denda Motor")
        print("0. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            kelola("mobil")
        elif pilih == "2":
            kelola("motor")
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")