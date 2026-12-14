import pandas as pd
from datetime import datetime
from konfigurasi import FILE_TARIF_DENDA, FILE_TRANSAKSI

def tampil_form(plat, jenis, waktu_masuk, waktu_keluar, biaya, token):
    print("\n--- Input Kendaraan ---")
    print("Plat nomor      :", plat)
    print("Jenis kendaraan :", jenis)
    print("Waktu masuk     :", waktu_masuk)
    print("Token           :", token)
    print("-----------------------")
    print("Waktu keluar    :", waktu_keluar)
    print("BIAYA           :", biaya)

def simpan(token, waktu_keluar, biaya):
    data = pd.read_csv(FILE_TRANSAKSI)
    kendaraan_terbayar = (data["token"] == token) & (data["status"] == "belum_bayar")

    data.loc[kendaraan_terbayar, "waktu_keluar"] = waktu_keluar
    data.loc[kendaraan_terbayar, "biaya"] = biaya
    data.loc[kendaraan_terbayar, "status"] = "terbayar"
    
    data.to_csv(FILE_TRANSAKSI, mode="w", header=True, index=False)
    print("Data tersimpan!")

def cek_bayar_parkir(token, durasi, denda):
    data = pd.read_csv(FILE_TRANSAKSI)
    data_tarif_denda = pd.read_csv(FILE_TARIF_DENDA, header=None, names=["jenis", "tarif", "batas", "denda"])

    cari_token = data.loc[(data["token"] == token) & (data["status"] == "belum_bayar")]
    tarif_denda_kendaraan = data_tarif_denda.loc[data_tarif_denda["jenis"] == cari_token["jenis"].iloc[0], ["tarif", "batas", "denda"]]

    tarif, batas, harga_denda = tarif_denda_kendaraan.iloc[0]

    tambah_per_jam = max(0, int(durasi // 3600))
    biaya_asli = tarif + (tambah_per_jam * tarif)
    biaya = min(biaya_asli, batas)

    if denda:
        biaya += harga_denda

    return biaya

def input_token(denda):
    if not denda:
        token = input("Silahkan masukan token: ").upper()

        if token == "":
            print("Token tidak boleh kosong.")
        else:
            pembayaran(token, None, denda)
    else:
        plat = input("Silahkan masukan plat nomor: ").upper()

        if plat == "":
            print("Plat tidak boleh kosong.")
        else:
            pembayaran(None, plat, denda)

def pembayaran(token, plat, denda):
    data = pd.read_csv(FILE_TRANSAKSI)
    if not denda:
        cari_token = data.loc[(data["token"] == token) & (data["status"] == "belum_bayar")]

        if cari_token.empty:
            print("Token yang anda masukkan tidak ditemukan")
            return
        
        plat, jenis, waktu_masuk = cari_token[["plat", "jenis", "waktu_masuk"]].iloc[0]
    else:
        cari_plat = data.loc[(data["plat"] == plat) & (data["status"] == "belum_bayar")]
        
        if cari_plat.empty:
            print("Plat yang anda masukkan tidak ditemukan")
            return
        
        jenis, waktu_masuk, token = cari_plat[["jenis", "waktu_masuk", "token"]].iloc[0]

    waktu_keluar_internal = datetime.now()
    waktu_keluar = waktu_keluar_internal.strftime("%Y/%m/%d %H:%M") # ada pembeda karena waktu_keluar_internal akan dipakai untuk perhitungan
    waktu_masuk_internal = datetime.strptime(waktu_masuk, "%Y/%m/%d %H:%M") # dikonversi kembali untuk perhitungan

    durasi = waktu_keluar_internal.timestamp() - waktu_masuk_internal.timestamp() # dijadikan detik agar mudah penghitungannya

    biaya = cek_bayar_parkir(token, durasi, denda)

    tampil_form(plat, jenis, waktu_masuk, waktu_keluar, biaya, token)
    simpan(token, waktu_keluar, biaya)

def menu():
    while True:
        print("\n -- Pembayaran --")
        print("1. Mulai")
        print("0. Kembali")
        pilih = input("Silahkan pilih: ")

        if pilih == "1":
            tanya_token = input("Apakah pengendara memiliki token? y/n: ").lower().strip()
            if tanya_token == "y":
                input_token(False)
            elif tanya_token == "n":
                input_token(True)
            else:
                print("Input tidak valid")
        elif pilih == "0":
            break
        else:
            print("Input tidak valid")