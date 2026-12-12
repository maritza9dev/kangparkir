import os
import pandas as pd
from konfigurasi import BASE

dbTransaksi = os.path.join(BASE, "data", "transaksi.csv")


def menu():
    print("\n--- Rekap Data Transaksi ---")
    if not os.path.exists(dbTransaksi):
        print("Belum ada data transaksi.")
        return

    data = pd.read_csv(dbTransaksi)
    if len(data) == 0:
        print("Belum ada data transaksi.")
    else:
        print(data.to_string(index=False))
        print("Jumlah transaksi:", len(data))
