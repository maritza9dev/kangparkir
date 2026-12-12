import os
import pandas as pd
import random
import string
from datetime import datetime
from konfigurasi import FILE_KENDARAAN_TERPARKIR


def tampil_form(plat, jenis, waktu, token):
    print("\n--- Input Kendaraan ---")
    print("Plat nomor      :", plat)
    print("Jenis kendaraan :", jenis)
    print("Waktu masuk     :", waktu)
    print("Token           :", token)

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

def simpan(plat, jenis, waktu, token):
    baru = pd.DataFrame([{"plat": plat, "jenis": jenis, "waktu_masuk": waktu, "token": token, "status": "belum_bayar"}])
    baru.to_csv(FILE_KENDARAAN_TERPARKIR, mode="a", header=False, index=False)
    print("Data tersimpan!")

def cek_bayar_parkir(plat):
    data = pd.read_csv(FILE_KENDARAAN_TERPARKIR)
    pencocokan = data[(data["plat"] == plat) & (data["status"] == "belum_bayar")]
    return not pencocokan.empty

def generasi_token():
    calon_karakter = string.digits + string.ascii_uppercase
    token = ''.join(random.choices(calon_karakter, k=4))
    return token

def generasi_plat():
    wilayah = ''.join(random.choices(["A", "B", "D", "E", "F", "T", "Z", "AB", "AD"]))
    nomor = ''.join(str(random.randrange(1000,6999,1)))
    belakang = ''.join(random.choices(string.ascii_uppercase, k = 3))
    plat = f"{wilayah} {nomor} {belakang}"
    jenis = ''.join(random.choices(["Mobil", "Motor"]))
    waktu = datetime.now().strftime("%Y/%m/%d %H:%M")

    return {"plat": plat, "jenis": jenis, "waktu_masuk": waktu, "token": generasi_token()}

def otomatis():
    gagal_baca = random.random() < 0.7
    while True:
        if gagal_baca:
            print("\nMendeteksi plat")
            kendaraan = generasi_plat()

            tampil_form(kendaraan["plat"], kendaraan["jenis"], kendaraan["waktu_masuk"], kendaraan["token"])

            if cek_bayar_parkir(kendaraan["plat"]):
                print("Plat ini berstatus belum bayar di sistem. Silahkan ubah statusnya di menu Pembayaran.")
                break
            else:
                simpan(kendaraan["plat"], kendaraan["jenis"], kendaraan["waktu_masuk"], kendaraan["token"])

            gagal_baca = random.random() < 0.7 # ulangi gacha gagal baca
            
            lanjut = input("\nEnter = kendaraan berikutnya, 0 = Berhenti: ")
            if lanjut == "0":
                break
        else:
            print("\nPlat tidak terdeteksi.")
            print("Mengarahkan untuk input manual...")
            manual()
            break

def manual():
    data = pd.read_csv(FILE_KENDARAAN_TERPARKIR)
    plat = input("Silahkan masukan plat nomor: ").upper()
    jenis = input("Jenis kendaraan (Motor/Mobil): ").capitalize()

    token = generasi_token()

    if plat == "":
        print("Plat tidak boleh kosong.")
    elif jenis != "Motor" and jenis != "Mobil":
        print("Jenis tidak valid.")
    elif cek_bayar_parkir(plat):
        print("Plat ini berstatus belum bayar di sistem. Silahkan ubah statusnya di menu Pembayaran.")
    else:
        waktu = datetime.now().strftime("%Y/%m/%d %H:%M")
        tampil_form(plat, jenis, waktu, token)
        konfirmasi_simpan = input("Simpan? (y/n): ")
        if konfirmasi_simpan == "y":
            simpan(plat, jenis, waktu, token)
        else:
            print("Data tidak disimpan.")