import os
import pandas as pd
from konfigurasi import FILE_TRANSAKSI

def menu():
    print("\n--- Rekap Data Transaksi ---")
    if not os.path.exists(FILE_TRANSAKSI):
        print("Belum ada data transaksi.")
        return

    data = pd.read_csv(FILE_TRANSAKSI)
    if len(data) == 0:
        print("Belum ada data transaksi.")
    else:
        print(data.to_string(index=False))
        print("Jumlah transaksi:", len(data))
