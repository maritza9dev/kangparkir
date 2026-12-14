import os
from datetime import datetime
import pandas as pd
from konfigurasi import FILE_TRANSAKSI, FILE_TARIF_DENDA

LEBAR_KOLOM = [12, 14, 13, 13, 9, 13]
JUDUL_KOLOM = ["Kode/Token", "Plat", "Durasi", "Tarif", "Metode", "Status"]
MERAH = "\033[41;30m" 
NORMAL = "\033[0m"

def hitung_detik(waktu_masuk, waktu_keluar):
    masuk = datetime.strptime(waktu_masuk, "%Y/%m/%d %H:%M")
    if waktu_keluar == "":
        keluar = datetime.now()
    else:
        keluar = datetime.strptime(waktu_keluar, "%Y/%m/%d %H:%M")
    return max(0, int((keluar - masuk).total_seconds()))

def format_durasi(detik):
    jam, menit = divmod(detik // 60, 60)
    if jam == 0:
        return f"{menit} mnt"
    if menit == 0:
        return f"{jam}j"
    return f"{jam}j {menit} mnt"

def cari_tarif(k, detik, daftar_tarif):
    if k["biaya"] != "":
        return float(k["biaya"])
    cocok = daftar_tarif[daftar_tarif["jenis"] == k["jenis"]]
    if cocok.empty:
        return None
    tarif, batas = cocok.iloc[0][["tarif", "batas"]]
    return min(tarif + (detik // 3600) * tarif, batas)

def format_rupiah(angka):
    if angka is None:
        return "-"
    return "Rp " + f"{angka:,.0f}".replace(",", ".")

def tampil_tabel(data, daftar_tarif):
    garis = "+" + "+".join("-" * lebar for lebar in LEBAR_KOLOM) + "+"

    def sel(isi):
        return [f"{teks:^{lebar}}" for teks, lebar in zip(isi, LEBAR_KOLOM)]

    print(garis)
    print("|" + "|".join(sel(JUDUL_KOLOM)) + "|")
    print(garis)
    for _, k in data.iterrows():
        detik = hitung_detik(k["waktu_masuk"], k["waktu_keluar"])
        belum_bayar = k["status"] == "belum_bayar"
        isi = sel([k["token"], k["plat"], format_durasi(detik),
                   format_rupiah(cari_tarif(k, detik, daftar_tarif)),
                   k.get("metode", "") or "-",
                   "Belum bayar" if belum_bayar else "Lunas"])
        if belum_bayar:
            isi[-1] = MERAH + isi[-1] + NORMAL
        print("|" + "|".join(isi) + "|")
    print(garis)

def menu():
    print("\n--- Rekap Data Transaksi ---")
    if not os.path.exists(FILE_TRANSAKSI):
        print("Belum ada data transaksi.")
        return

    data = pd.read_csv(FILE_TRANSAKSI, dtype=str, keep_default_na=False)
    if len(data) == 0:
        print("Belum ada data transaksi.")
        return

    data = data.sort_values("waktu_masuk", ascending=False)
    daftar_tarif = pd.read_csv(FILE_TARIF_DENDA, header=None, names=["jenis", "tarif", "batas", "denda"])
    os.system("")
    tampil_tabel(data, daftar_tarif)