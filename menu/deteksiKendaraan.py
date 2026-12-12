import os
import pandas as pd
from datetime import datetime
from konfigurasi import BASE

dbPlat = os.path.join(BASE, "data", "dummyPlat_kendaraan.csv")


def tampilForm(plat, jenis, waktu):
    print("\n--- Input Kendaraan ---")
    print("Plat nomor      :", plat)
    print("Jenis kendaraan :", jenis)
    print("Waktu masuk     :", waktu)

def deteksi_awal():
    while True:
        print("\n Deteksi Kendaraan")
        print("1. Otomatis")
        print("2. Manual")
        print("3. Kembali")
        pilih = input("Masukan metode mana yang ingin digunakan: ")

        if pilih == "1":
            otomatis()
        elif pilih == "2":
            manual()
        elif pilih == "3":
            break
        else:
            print("Input tidak valid")

def otomatis():
    gagalBaca = 0
    while True:
        if gagalBaca < 3:
            print("\nMendeteksi plat")
            data = pd.read_csv(dbPlat)
            kendaraan = data.sample(1).iloc[0]  # ambil 1 baris acak
            tampilForm(kendaraan["plat"], kendaraan["jenis"], kendaraan["waktu_masuk"])
            gagalBaca += 1
            lanjut = input("\nEnter = kendaraan berikutnya, 0 = Berhenti: ")
            if lanjut == "0":
                break
        else:
            print("\nMaaf plat tidak terdeteksi")
            print("Mengarahkan admin untuk input manual")
            manual()
            break

def manual():
    data = pd.read_csv(dbPlat)
    plat = input("Silahkan masukan plat nomor: ").upper()
    jenis = input("Jenis kendaraan (Motor/Mobil): ").capitalize()

    if plat == "":
        print("Plat tidak boleh kosong")
    elif jenis != "Motor" and jenis != "Mobil":
        print("Jenis tidak valid")
    elif plat in data["plat"].values:
        print("Plat sudah ada di data")
    else:
        waktu = datetime.now().strftime("%d/%m/%Y %H:%M")
        tampilForm(plat, jenis, waktu)
        simpan = input("Simpan? (y/n): ")
        if simpan == "y":
            baru = pd.DataFrame([{"plat": plat, "jenis": jenis, "waktu_masuk": waktu}])
            baru.to_csv(dbPlat, mode="a", header=False, index=False)
            print("Data berhasil ditambahkan ke CSV!")
        else:
            print("Data tidak disimpan.")
