import pandas as pd
from datetime import datetime, timedelta
#from konfigurasi import FILE_KENDARAAN_TERPARKIR

def rekap_minggu_ini():
    pass

def laporan_perminggu():
    pass

def menu():
    while True:
        print("\n == PENYELIA ==")
        rekap_minggu_ini()
        print("1. Laporan Perminggu")
        print("0. Logout")
        pilih = input("Masukkan angka yang dipilih: ")
        if pilih == "1":
            laporan_perminggu()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")