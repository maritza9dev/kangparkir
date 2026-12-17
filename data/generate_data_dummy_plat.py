from datetime import datetime, timedelta
import os
import random
import string
import pandas as pd

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_AREA = os.path.join(DATA_DIR, "area.txt")
FILE_SLOT = os.path.join(DATA_DIR, "slot.txt")
FILE_TARIF_DENDA = os.path.join(DATA_DIR, "tarif_denda.txt")
FILE_OUTPUT = os.path.join(DATA_DIR, "dummy_transaksi.csv")

JUMLAH_DATA = 200
PELUANG_DENDA = 0.05

sekarang = datetime.now().astimezone()
enam_bulan_lalu = sekarang - timedelta(days=182)
detik_enam_bulan = int((sekarang - enam_bulan_lalu).total_seconds())
calon_karakter_token = string.digits + string.ascii_uppercase
wilayah = ["A", "B", "D", "E", "F", "T", "Z", "AB", "AD"]


def muat_tarif_denda():
    df_tarif = pd.read_csv(
        FILE_TARIF_DENDA, header=None, names=["jenis", "tarif", "batas", "denda"]
    )
    return {
        row["jenis"]: (int(row["tarif"]), int(row["batas"]), int(row["denda"]))
        for _, row in df_tarif.iterrows()
    }


def muat_slot_per_jenis():
    df_area = pd.read_csv(
        FILE_AREA, header=None, names=["kode_area", "jenis", "kapasitas"]
    )
    df_slot = pd.read_csv(
        FILE_SLOT, header=None, names=["kode_area", "kode_slot", "kosong", "lokasi"]
    )
    gabung = df_slot.merge(df_area[["kode_area", "jenis"]], on="kode_area", how="inner")

    slot_per_jenis = {}
    for jenis, grup in gabung.groupby("jenis"):
        slot_per_jenis[jenis] = list(zip(grup["kode_area"], grup["kode_slot"]))
    return slot_per_jenis


def hitung_biaya(tarif_info, durasi, denda):
    tarif, batas, harga_denda = tarif_info
    tambah_per_jam = max(0, int(durasi // 3600))
    biaya_asli = tarif + (tambah_per_jam * tarif)
    biaya = min(biaya_asli, batas)
    if denda:
        biaya += harga_denda
    return biaya


tarif_denda = muat_tarif_denda()
slot_per_jenis = muat_slot_per_jenis()
daftar_jenis = list(slot_per_jenis.keys())

rows = []
for _ in range(JUMLAH_DATA):
    plat = (
        f"{random.choice(wilayah)} "
        f"{random.randrange(1000, 6999, 1)} "
        f"{''.join(random.choices(string.ascii_uppercase, k=3))}"
    )
    jenis = random.choice(daftar_jenis)

    waktu_masuk_dt = sekarang - timedelta(
        seconds=random.randrange(detik_enam_bulan + 1)
    )
    # Durasi parkir antara 1 menit hingga 12 jam
    durasi_detik = random.randint(60, 12 * 3600)
    waktu_keluar_dt = waktu_masuk_dt + timedelta(seconds=durasi_detik)

    waktu_masuk = waktu_masuk_dt.strftime("%Y/%m/%d %H:%M")
    waktu_keluar = waktu_keluar_dt.strftime("%Y/%m/%d %H:%M")

    durasi = (
        datetime.strptime(waktu_keluar, "%Y/%m/%d %H:%M").timestamp()
        - datetime.strptime(waktu_masuk, "%Y/%m/%d %H:%M").timestamp()
    )
    denda = random.random() < PELUANG_DENDA
    biaya = hitung_biaya(tarif_denda[jenis], durasi, denda)

    token = "".join(random.choices(calon_karakter_token, k=4))
    area, slot = random.choice(slot_per_jenis[jenis])

    rows.append(
        {
            "plat": plat,
            "jenis": jenis,
            "waktu_masuk": waktu_masuk,
            "waktu_keluar": waktu_keluar,
            "biaya": biaya,
            "token": token,
            "status": "terbayar",
            "area": area,
            "slot": slot,
        }
    )

df = pd.DataFrame(rows)
df_sorted = df.sort_values(by=["waktu_masuk"], ascending=True)

print(df_sorted)

df_sorted.to_csv(FILE_OUTPUT, index=False)