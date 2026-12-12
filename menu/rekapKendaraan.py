import os
import pandas as pd
from konfigurasi import FILE_PLAT_KENDARAAN

def menu():
    data = pd.read_csv(FILE_PLAT_KENDARAAN)
    print("\n--- Rekap Data Kendaraan ---")
    print(data.to_string(index=False))
    print("Jumlah kendaraan:", len(data))
