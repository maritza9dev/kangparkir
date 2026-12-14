import os
import pandas as pd
from datetime import datetime, timedelta
from konfigurasi import FILE_TRANSAKSI

def konversi_tanggal(tanggal):
    # Konversi input tanggal ke datetime.date
    if tanggal is None:
        return datetime.now().date()
    if isinstance(tanggal, datetime):
        return tanggal.date()
    if isinstance(tanggal, str):
        return pd.to_datetime(tanggal).date()
    return tanggal


def laporan_harian(tanggal=None):
    if not os.path.exists(FILE_TRANSAKSI):
        return 0, 0.0, 0, 0.0, 0.0

    data = pd.read_csv(FILE_TRANSAKSI)
    if data.empty:
        return 0, 0.0, 0, 0.0, 0.0

    target_tanggal = konversi_tanggal(tanggal)
    waktu_keluar = pd.to_datetime(data["waktu_keluar"], errors="coerce") # agar kalau kosong jadi NaT
    status = data["status"]

    tanggal_terpilih = data[(status == "terbayar") & (waktu_keluar.dt.date == target_tanggal)].copy()
    if tanggal_terpilih.empty:
        return 0, 0.0, 0, 0.0, 0.0

    tanggal_terpilih["jenis"] = tanggal_terpilih["jenis"]
    tanggal_terpilih["biaya"] = pd.to_numeric(tanggal_terpilih["biaya"], errors="coerce").fillna(0.0)

    def ringkas_jenis(nama_jenis):
        jenis = tanggal_terpilih[tanggal_terpilih["jenis"] == nama_jenis]
        return int(len(jenis)), float(jenis["biaya"].sum())

    jumlah_mobil, pendapatan_mobil = ringkas_jenis("mobil")
    jumlah_motor, pendapatan_motor = ringkas_jenis("motor")
    total_pendapatan = pendapatan_mobil + pendapatan_motor

    return jumlah_mobil, pendapatan_mobil, jumlah_motor, pendapatan_motor, total_pendapatan

def laporan_perminggu():
    tanggal_awal = pilih_tanggal()
    
    def print_laporan():
        baris = [
            "--- Laporan Perminggu ---",
            "Tanggal    | Motor | Pendapatan motor | Mobil | Pendapatan mobil | Total pendapatan",
            "-" * 85,
        ]

        for i in range(6, -1, -1):
            tanggal = tanggal_awal - timedelta(days=i)
            jumlah_mobil, pendapatan_mobil, jumlah_motor, pendapatan_motor, total_pendapatan = laporan_harian(tanggal)
            baris.append(
                f"{tanggal.strftime('%Y/%m/%d')} | "
                f"{jumlah_motor:<5} | "
                f"{pendapatan_motor:<16.0f} | "
                f"{jumlah_mobil:<5} | "
                f"{pendapatan_mobil:<16.0f} | "
                f"{total_pendapatan:.0f}"
            )
        return "\n".join(baris)

    isi_laporan = print_laporan()
    while True:
        ekspor = input("Apakah ingin diekspor? y/n: ").lower()
        if ekspor == "y":
            with open(f"{tanggal_awal}.txt", "w") as file:
                file.write(isi_laporan)
            print(isi_laporan)
            break
        elif ekspor == "n":
            print(isi_laporan)
            break
        else:
            print("Pilih antara y atau n")


def pilih_tanggal():
    tahun = int(input("Masukkan tahun: "))
    bulan = int(input("Masukkan bulan: "))
    tanggal = int(input("Masukkan tanggal: "))
    return datetime(tahun, bulan, tanggal).date()

def menu():
    while True:
        print("\n == PENYELIA ==")
        print("1. Laporan Perminggu")
        print("0. Logout")
        pilih = input("Masukkan angka yang dipilih: ")
        if pilih == "1":
            laporan_perminggu()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")
