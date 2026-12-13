import os
import pandas as pd
from konfigurasi import FILE_KENDARAAN_TERPARKIR

def menu():
    data = pd.read_csv(FILE_KENDARAAN_TERPARKIR)
    print("\n--- Rekap Data Kendaraan ---")
    print(data.to_string(index=False))
    print("Jumlah kendaraan:", len(data))
