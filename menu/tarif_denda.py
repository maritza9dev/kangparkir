import os
from konfigurasi import FILE_TARIF_DENDA

def baca():
    data = {}
    if os.path.exists("FILE_TARIF_DENDA"):
        with open("FILE_TARIF_DENDA") as f:
            for baris in f:
                b = baris.strip().split(",")
                if len(b) == 3 and b[0] in ("mobil", "motor") and b[1].isdigit() and b[2].isdigit():
                    data[b[0]] = [int(b[1]), int(b[2])]
    return data

def tulis(data):
    with open("FILE_TARIF_DENDA", "w") as f:
        for jenis, (tarif, denda) in data.items():
            f.write(f"{jenis},{tarif},{denda}\n")

def ambil(jenis):
    return baca().get(jenis)

def rp(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")

def lihat():
    print("\n=== Tarif dan Denda ===")
    data = baca()
    print(f"{'Jenis':<8}{'Tarif/jam':<14}{'Denda'}")
    print("-" * 46)
    for jenis in ("mobil", "motor"):
        if jenis in data:
            tarif, denda = data[jenis]
            print(f"{jenis.capitalize():<8}{rp(tarif):<14}{rp(denda)}")
        else:
            print(f"{jenis.capitalize():<8}belum diatur")

def minta_angka(pesan, lama):
    teks = input(pesan).strip()
    if teks == "" and lama is not None:
        return lama  
    if teks.isdigit():
        return int(teks)
    return None

def simpan(jenis, tarif, denda):
    if None in (tarif, denda):
        print("Semua isian harus berupa angka.")
    elif tarif < 1 or denda < 1:
        print("Tarif dan denda minimal 1.")
    else:
        data = baca()
        data[jenis] = [tarif, denda]
        tulis(data)
        print(f"Tarif dan denda {jenis.capitalize()} tersimpan.")

def tambah(jenis):
    print(f"\nTambah tarif dan denda {jenis.capitalize()}")
    tarif = minta_angka("Tarif per jam (Rp): ", None)
    denda = minta_angka("Denda (Rp): ", None)
    simpan(jenis, tarif, denda)

def edit(jenis):
    lama = baca()[jenis]
    print(f"\nEdit tarif dan denda {jenis.capitalize()}")
    print("Kosongkan jika tidak ingin diubah.")
    tarif = minta_angka(f"Tarif per jam (Rp) [{lama[0]}]: ", lama[0])
    denda = minta_angka(f"Denda (Rp) [{lama[1]}]: ", lama[1])
    simpan(jenis, tarif, denda)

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