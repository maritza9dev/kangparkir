# Generate data plat dummy dengan range setahun
# Kodenya memang acak-acakan (60% abdul 40% ai) tapi tujuannya hanya mempermudah pembuatan data dummy
# TODO: tambah waktu_keluar sama biaya kalau pembayaran udah beres

from datetime import datetime, timedelta
import random
import string
import pandas as pd

sekarang = datetime.now().astimezone()
awal_tahun = sekarang.replace(year=sekarang.year - 1)
detik_setahun = int((sekarang - awal_tahun).total_seconds())
calon_karakter_token = string.digits + string.ascii_uppercase
wilayah = ["A", "B", "D", "E", "F", "T", "Z", "AB", "AD"] # disini aku cuma pake kode wilayah Banten, Jabodetabek, Jawa Barat, Yogyakarta, Solo


df = pd.DataFrame({
    "plat": [f"{random.choice(wilayah)} {random.randrange(1000,6999,1)} {''.join(random.choices(string.ascii_uppercase, k=3))}" for i in range(10000)],
    "jenis": [f"{random.choice(['Motor', 'Mobil'])}" for i in range(10000)],
    "waktu_masuk": [f"{(sekarang - timedelta(seconds = random.randrange(detik_setahun + 1))).strftime("%Y/%m/%d %H:%M")}" for i in range(10000)],
    "token": [f"{''.join(random.choices(calon_karakter_token, k = 4))}" for i in range(10000)],
    "status": "terbayar"
})

df_sorted = df.sort_values(by=["waktu_masuk"], ascending = True)

print(df_sorted)

df_sorted.to_csv("data/dummyPlat_kendaraan.csv",index=False)
