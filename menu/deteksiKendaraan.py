import os
import random
import pandas as pd
from datetime import datetime
from konfigurasi import FILE_DUMMY_PLAT_KENDARAAN
import menu.dataKendaraan as dk
import menu.alokasiSlot as alokasi

def tampil_form(k):
    print("\n=== KENDARAAN TERDETEKSI ===")
    print(f"Plat Nomor   : {k['plat']}")
    print(f"Jenis        : {k['jenis']}")
    print(f"Waktu Masuk  : {k['waktu_masuk']}")
    print(f"Slot Parkir  : {k['slot']} (Area {k['area']})")
    print(f"Lokasi       : {k['lokasi']}")
    print(f"Token        : {k['token']}")

def proses_masuk(plat, jenis):
    # dipakai bersama oleh menu Pengunjung dan Operator
    if dk.masih_parkir(plat):
        print("Plat ini masih tercatat parkir. Silahkan proses di menu Pembayaran.")
        return None
    s = alokasi.cari_slot_kosong(jenis)
    if s is None:
        print(f"Maaf, slot parkir {jenis} penuh atau belum tersedia.")
        return None

    waktu = datetime.now().strftime(dk.FORMAT_WAKTU)
    token = dk.token_unik()
    dk.tambah(plat, jenis, waktu, token, s[0], s[1])
    alokasi.ubah_status(s[0], s[1], False)  # slot jadi terisi
    return {"plat": plat, "jenis": jenis, "waktu_masuk": waktu, "token": token,
            "area": s[0], "slot": s[1], "lokasi": s[3]}

def ambil_dari_dummy():
    # ambil satu kendaraan acak dari data dummy yang belum parkir
    if not os.path.exists(FILE_DUMMY_PLAT_KENDARAAN):
        return None
    dummy = pd.read_csv(FILE_DUMMY_PLAT_KENDARAAN, dtype=str, keep_default_na=False, usecols=["plat", "jenis"])
    data = dk.baca()
    sedang_parkir = set(data[data["status"] == "belum_bayar"]["plat"])
    for _ in range(20):
        baris = dummy.sample(1).iloc[0]
        if baris["plat"] not in sedang_parkir:
            return baris["plat"], baris["jenis"].lower()
    return None

def deteksi_otomatis():
    # simulasi kamera: 70% plat terbaca dari data dummy, sisanya operator input manual
    if random.random() < 0.7:
        kendaraan = ambil_dari_dummy()
        if kendaraan is None:
            print("Data dummy kendaraan tidak tersedia.")
            return None
        print("\nMendeteksi plat...")
        hasil = proses_masuk(kendaraan[0], kendaraan[1])
    else:
        print("\nPlat tidak terdeteksi.")
        print("Mengarahkan operator untuk input manual...")
        hasil = manual()
    if hasil:
        tampil_form(hasil)
    return hasil

def manual():
    plat = input("Silahkan masukan plat nomor: ").strip().upper()
    jenis = input("Jenis kendaraan (Motor/Mobil): ").strip().lower()

    if plat == "":
        print("Plat tidak boleh kosong.")
    elif jenis not in ("mobil", "motor"):
        print("Jenis tidak valid.")
    elif input(f"Plat {plat} ({jenis}) sudah benar? (y/n): ").strip().lower() != "y":
        print("Data tidak disimpan.")
    else:
        return proses_masuk(plat, jenis)
    return None


def otomatis():
    while True:
        if deteksi_otomatis() is None:
            break
        if input("\nEnter = kendaraan berikutnya, 0 = Berhenti: ") == "0":
            break

def manual_operator():
    hasil = manual()
    if hasil:
        tampil_form(hasil)

def deteksi_awal():
    while True:
        print("\n Deteksi Kendaraan")
        print("1. Otomatis")
        print("2. Manual")
        print("0. Kembali")
        pilih = input("Masukan metode mana yang ingin digunakan: ")

        if pilih == "1":
            otomatis()
        elif pilih == "2":
            manual_operator()
        elif pilih == "0":
            break
        else:
            print("Input tidak valid")