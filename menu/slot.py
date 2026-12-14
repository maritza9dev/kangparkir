import os
from konfigurasi import FILE_SLOT

def baca():
    if not os.path.exists(FILE_SLOT):
        return []
    data = []
    with open(FILE_SLOT) as f:
        for baris in f:
            bagian = baris.strip().split(",", 3)  
            if len(bagian) == 4:
                bagian[2] = bagian[2] == "True"  
                data.append(bagian)
    return data

def tulis(data):
    with open(FILE_SLOT, "w") as f:
        for kode_area, kode, kosong, desk in data:
            f.write(f"{kode_area},{kode},{kosong},{desk}\n")

def slot_area(data, kode_area):
    hasil = []
    for s in data:
        if s[0] == kode_area:
            hasil.append(s)
    return hasil

def hitung(kode_area):
    return len(slot_area(baca(), kode_area))

def hapus_area(kode_area):
    sisa = []
    for s in baca():
        if s[0] != kode_area:
            sisa.append(s)
    tulis(sisa)

def lihat(kode_area):
    print(f"\n=== Slot Parkir Area {kode_area} ===")
    milik = slot_area(baca(), kode_area)
    if not milik:
        print("Belum ada slot parkir.")
    else:
        print(f"{'No':<4}{'Kode Slot':<12}{'Status':<10}{'Deskripsi'}")
        print("-" * 50)
        for no, s in enumerate(milik, 1):
            status = "kosong" if s[2] else "terisi"
            print(f"{no:<4}{s[1]:<12}{status:<10}{s[3]}")

def pilih_data(milik, aksi):
    if not milik:
        print("Belum ada slot parkir.")
        return None
    no = input(f"Nomor slot yang akan {aksi}: ")
    if not no.isdigit() or not 1 <= int(no) <= len(milik):
        print("Nomor tidak valid.")
        return None
    return int(no) - 1

def buat(kode_area, kapasitas):
    data = baca()
    milik = slot_area(data, kode_area)
    if len(milik) >= kapasitas:
        print("Kapasitas area sudah penuh, tidak bisa menambah slot.")
        return
    kode = input("Kode slot (contoh A1): ").strip().upper()
    desk = input("Deskripsi / petunjuk lokasi (boleh kosong): ").strip() or "-"

    kembar = False
    for s in milik:
        if s[1] == kode:
            kembar = True

    if kode == "" or "," in kode:
        print("Kode slot tidak valid.")
    elif kembar:
        print("Kode slot sudah dipakai di area ini.")
    else:
        data.append([kode_area, kode, True, desk])  
        tulis(data)
        print(f"Slot '{kode}' dibuat.")

def edit(kode_area):
    data = baca()
    milik = slot_area(data, kode_area)
    i = pilih_data(milik, "diedit")
    if i is None:
        return
    kode, desk = milik[i][1], milik[i][3]
    status = "kosong" if milik[i][2] else "terisi"
    print("Kosongkan jika tidak ingin diubah.")
    kode_baru = input(f"Kode slot [{kode}]: ").strip().upper() or kode
    status_baru = input(f"Status kosong/terisi [{status}]: ").strip().lower() or status
    desk_baru = input(f"Deskripsi [{desk}]: ").strip() or desk

    kembar = False
    for k in range(len(milik)):
        if k != i and milik[k][1] == kode_baru:
            kembar = True

    if "," in kode_baru:
        print("Kode slot tidak boleh mengandung koma.")
    elif kembar:
        print("Kode slot sudah dipakai di area ini.")
    elif status_baru not in ("kosong", "terisi"):
        print("Status tidak valid.")
    else:
        milik[i][1] = kode_baru
        milik[i][2] = status_baru == "kosong"  
        milik[i][3] = desk_baru
        tulis(data)
        print("Data slot diperbarui.")

def hapus(kode_area):
    data = baca()
    milik = slot_area(data, kode_area)
    i = pilih_data(milik, "dihapus")
    if i is None:
        return
    if not milik[i][2]:
        print(f"Slot '{milik[i][1]}' masih terisi. Kosongkan dulu lewat Edit.")
        return
    yakin = input(f"Hapus slot '{milik[i][1]}'? (y/n): ").strip().lower()
    if yakin == "y":
        data.remove(milik[i])
        tulis(data)
        print("Slot dihapus.")
    else:
        print("Dibatalkan.")

def menu(kode_area, kapasitas):
    while True:
        lihat(kode_area)
        print(f"Terpakai: {hitung(kode_area)}/{kapasitas} slot")
        print("\n1. Tambah slot")
        print("2. Edit slot")
        print("3. Hapus slot")
        print("0. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            buat(kode_area, kapasitas)
        elif pilih == "2":
            edit(kode_area)
        elif pilih == "3":
            hapus(kode_area)
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")