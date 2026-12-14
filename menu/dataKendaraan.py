import os
import random
import string
import pandas as pd
from konfigurasi import FILE_KENDARAAN_TERPARKIR

KOLOM = ["plat", "jenis", "waktu_masuk", "waktu_keluar", "biaya", "token", "status", "area", "slot"]
FORMAT_WAKTU = "%Y/%m/%d %H:%M"


def baca():
    # semua kolom dibaca sebagai teks, kolom kosong jadi "" (bukan NaN/float)
    if not os.path.exists(FILE_KENDARAAN_TERPARKIR):
        return pd.DataFrame(columns=KOLOM)
    data = pd.read_csv(FILE_KENDARAAN_TERPARKIR, dtype=str, keep_default_na=False)
    for kolom in KOLOM:  # file lama belum punya kolom area/slot -> tambahkan kosong
        if kolom not in data.columns:
            data[kolom] = ""
    return data


def simpan_semua(data):
    data.to_csv(FILE_KENDARAAN_TERPARKIR, index=False)


def tambah(plat, jenis, waktu, token, area, slot):
    baru = pd.DataFrame([[plat, jenis, waktu, "", "", token, "belum_bayar", area, slot]], columns=KOLOM)
    data = pd.concat([baca(), baru], ignore_index=True)
    simpan_semua(data)


def masih_parkir(plat):
    data = baca()
    cocok = data[(data["plat"] == plat) & (data["status"] == "belum_bayar")]
    return not cocok.empty


def token_unik():
    terpakai = set(baca()["token"])  # set: cek "sudah ada?" cepat dan tanpa duplikat
    karakter = string.digits + string.ascii_uppercase
    while True:
        token = "".join(random.choices(karakter, k=4))
        if token not in terpakai:
            return token