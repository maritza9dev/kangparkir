import os
import pandas as pd
from konfigurasi import FILE_PLAT_KENDARAAN

def menu():
    print("\n--- Rekap Data Transaksi ---")
    if not os.path.exists(FILE_PLAT_KENDARAAN):
        print("Belum ada data transaksi.")
        return

    data = pd.read_csv(FILE_PLAT_KENDARAAN)
    if len(data) == 0:
        print("Belum ada data transaksi.")
    else:
        print(data.to_string(index=False))
        print("Jumlah transaksi:", len(data))
