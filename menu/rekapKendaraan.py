import os
import pandas as pd
from konfigurasi import FILE_TRANSAKSI

def menu():
    data = pd.read_csv(FILE_TRANSAKSI)
    print("\n--- Rekap Data Kendaraan ---")
    print(data.to_string(index=False))
    print("Jumlah kendaraan:", len(data))
