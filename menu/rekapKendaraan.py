import os
import pandas as pd
from konfigurasi import BASE

dbPlat = os.path.join(BASE, "data", "dummyPlat_kendaraan.csv")


def menu():
    data = pd.read_csv(dbPlat)
    print("\n--- Rekap Data Kendaraan ---")
    print(data.to_string(index=False))
    print("Jumlah kendaraan:", len(data))
