# implementasi awal pembayaran
import random
import pandas as pd
from datetime import datetime
from konfigurasi import FILE_TARIF_DENDA, FILE_KENDARAAN_TERPARKIR

def tampil_form(plat, jenis, waktu_masuk, waktu_keluar, biaya, token):
    print("\n--- Input Kendaraan ---")
    print("Plat nomor      :", plat)
    print("Jenis kendaraan :", jenis)
    print("Waktu masuk     :", waktu_masuk)
    print("Token           :", token)
    print("-----------------------")
    print("Waktu keluar    :", waktu_keluar)
    print("BIAYA           :", biaya)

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

def cek_bayar_parkir(plat, durasi, simulasi_denda):
    data = pd.read_csv(FILE_KENDARAAN_TERPARKIR)
    data_tarif_denda = pd.read_csv(FILE_TARIF_DENDA, header=None, names=["jenis", "tarif", "batas", "denda"])

    cari_plat = data.loc[(data["plat"] == plat) & (data["status"] == "belum_bayar")]
    tarif_denda_kendaraan = data_tarif_denda.loc[data_tarif_denda["jenis"] == cari_plat["jenis"].iloc[0], ["tarif", "batas", "denda"]]

    tarif, batas, denda = tarif_denda_kendaraan.iloc[0]

    biaya_asli = int(durasi / 3600) * tarif
    biaya = min(biaya_asli, batas)

    if simulasi_denda == "y":
        biaya += denda

    return biaya

def otomatis():
    gagal_baca = random.random() < 0.7
    while True:
        if gagal_baca:
            print("\nMendeteksi plat")
            kendaraan = "D 1234 ABC"

            #tampil_form(kendaraan["plat"], kendaraan["jenis"], kendaraan["waktu_masuk"], kendaraan["token"])
            print("\n------------------\n")
            pembayaran(kendaraan)
            break
        else:
            print("\nPlat tidak terdeteksi.")
            print("Mengarahkan untuk input manual...")
            manual()
            break

def manual():
    plat = input("Silahkan masukan plat nomor: ").upper()

    if plat == "":
        print("Plat tidak boleh kosong.")
    else:
        konfirmasi = input("Apakah sudah benar? (y/n): ")
        if konfirmasi == "y":
            pembayaran(plat)
        else:
            print("Pembayaran dibatalkan.")

def pembayaran(plat):
    data = pd.read_csv(FILE_KENDARAAN_TERPARKIR)
    cari_plat = data.loc[(data["plat"] == plat) & (data["status"] == "belum_bayar")]
    waktu_keluar_internal = datetime.now()
    waktu_keluar = waktu_keluar_internal.strftime("%Y/%m/%d %H:%M") # ada pembeda karena waktu_keluar_internal akan dipakai untuk perhitungan
    jenis, waktu_masuk, token = cari_plat[["jenis", "waktu_masuk", "token"]].iloc[0]
    waktu_masuk_internal = datetime.strptime(waktu_masuk, "%Y/%m/%d %H:%M") # dikonversi kembali untuk perhitungan

    durasi = waktu_keluar_internal.timestamp() - waktu_masuk_internal.timestamp() # dijadikan detik agar mudah penghitungannya

    simulasi_denda = input("Simulasikan denda? (y/n)").lower()

    biaya = cek_bayar_parkir(plat, durasi, simulasi_denda)

    tampil_form(plat, jenis, waktu_masuk, waktu_keluar, biaya, token)

def menu():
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

menu()