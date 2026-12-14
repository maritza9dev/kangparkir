import os
from datetime import datetime
import pandas as pd
from konfigurasi import FILE_TRANSAKSI

LEBAR_KOLOM = [12, 14, 7, 13, 13, 8]
JUDUL_KOLOM = ["Kode/Token", "Plat", "Jenis", "Masuk", "Keluar", "Status"]

def format_waktu(waktu):
    if waktu == "":
        return "-"
    w = datetime.strptime(waktu, "%Y/%m/%d %H:%M")
    if w.date() == datetime.now().date():
        return w.strftime("%H.%M")
    return w.strftime("%d/%m %H.%M")

def tampil_tabel(data):
    garis = "+" + "+".join("-" * lebar for lebar in LEBAR_KOLOM) + "+"

    def baris(isi):
        return "|" + "|".join(f"{teks:^{lebar}}" for teks, lebar in zip(isi, LEBAR_KOLOM)) + "|"

    print(garis)
    print(baris(JUDUL_KOLOM))
    print(garis)
    for _, k in data.iterrows():
        status = "Parkir" if k["status"] == "belum_bayar" else "Keluar"
        print(baris([k["token"], k["plat"], k["jenis"].capitalize(),
                     format_waktu(k["waktu_masuk"]), format_waktu(k["waktu_keluar"]), status]))
    print(garis)

def menu():
    print("\n--- Rekap Data Kendaraan ---")
    if not os.path.exists(FILE_TRANSAKSI):
        print("Belum ada data transaksi.")
        return

    data = pd.read_csv(FILE_TRANSAKSI, dtype=str, keep_default_na=False)
    if len(data) == 0:
        print("Belum ada data transaksi.")
        return

    data = data.sort_values("waktu_masuk", ascending=False)
    tampil_tabel(data)