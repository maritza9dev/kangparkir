import os
import menu.slot as slot
from konfigurasi import FILE_AREA

def lihat():
    print("\n=== Data Area Parkir ===")
    ada = False
    if os.path.exists(FILE_AREA):
        print(f"{'No':<4}{'Kode Area':<12}{'Jenis Area':<14}{'Kapasitas'}")
        print("-" * 42)
        no = 1
        with open(FILE_AREA) as f:
            for baris in f:
                kode, jenis, kapasitas = baris.strip().split(",")
                print(f"{no:<4}{kode:<12}{jenis:<14}{kapasitas}")
                no +=1
                ada = True
    if not ada:
        print("Belum ada data area parkir.")        

def buat():
    data = baca()
    kode = input("Kode area (contoh A): ").strip().upper()
    jenis = input("Jenis area (Mobil/Motor): ").strip().lower()
    kapasitas = input("Kapasitas slot: ").strip()

    kembar = False
    for d in data:
        if d[0] == kode:
            kembar = True

    if kode == "" or "," in kode:
        print("Kode area tidak valid.")
    elif kembar:
        print("Kode area sudah dipakai.")
    elif jenis not in ("motor", "mobil"):
            print("jenis harus motor atau mobil.")
    elif not kapasitas.isdigit() or int(kapasitas) < 1:
        print("Kapasitas harus angka lebih dari 0.")
    else:
        data.append([kode, jenis, int(kapasitas)])
        tulis(data)
        print(f"Area '{kode}' dibuat.")  

def baca():
    if not os.path.exists(FILE_AREA):
        return []
    data = []
    with open(FILE_AREA) as f:
        for baris in f:
            bagian = baris.strip().split(",")
            if len(bagian) == 3 and bagian[2].isdigit():
                data.append([bagian[0], bagian[1], int(bagian[2])])
    return data

def tulis(data):
    with open(FILE_AREA, "w") as f:
        for kode, jenis, kapasitas in data:
            f.write(f"{kode},{jenis},{kapasitas}\n")

def pilih_data(data, aksi):
    if not data:
        print("Belum ada data area parkir.")
        return None
    no = input(f"Nomor area yang akan {aksi}: ")
    if not no.isdigit() or not 1 <= int(no) <= len(data):
        print("Nomor tidak valid.")
        return None
    return int(no) - 1

def edit():
    data = baca()
    i = pilih_data(data, "edit")
    if i is None:
        return
    kode, jenis, kapasitas = data[i]
    print("Kosongkan jika tidak ingin diubah.")

    kode_baru = kode
    if slot.hitung(kode) == 0:
        kode_baru = input(f"Kode area [{kode}]: ").strip().upper() or kode
    else:
        print(f"(Kode area terkunci karena sudah punya {slot.hitung(kode)} slot)")

    jenis_baru = input(f"Jenis area [{jenis}]: ").strip().lower() or jenis
    teks = input(f"Kapasitas [{kapasitas}]: ").strip()
    kapasitas_baru = kapasitas if teks == "" else teks

    kembar = False
    for k in range(len(data)):
        if k != i and data[k][0] == kode_baru:
            kembar = True

    if kode_baru == "" or "," in kode_baru:
        print("Kode area tidak valid.")
    elif kembar:
        print("Kode area sudah dipakai.")
    elif jenis_baru not in ("motor", "mobil"):
        print("jenis harus motor atau mobil.")
    elif not str(kapasitas_baru).isdigit() or int(kapasitas_baru) < 1:
        print("Kapasitas harus angka lebih dari 0.")
    elif int(kapasitas_baru) < slot.hitung(kode):
        print(f"Kapasitas tidak boleh di bawah jumlah slot yang ada ({slot.hitung(kode)}).")
    else:
        data[i] = [kode_baru, jenis_baru, int(kapasitas_baru)]
        tulis(data)
        print("Data area diperbarui.")

def hapus():
    data = baca()
    i = pilih_data(data, "hapus")
    if i is None:
        return
    kode = data[i][0]
    jumlah = slot.hitung(kode)
    if jumlah > 0:
        print(f"Area '{kode}' masih punya {jumlah} slot. Hapus slotnya dulu lewat Detail.")
        return
    yakin = input(f"Hapus area '{kode}'? (y/n): ").strip().lower()
    if yakin == "y":
        data.pop(i)
        tulis(data)
        print("Area dihapus.")
    else:
        print("Dibatalkan.")

def detail():
    data = baca()
    i = pilih_data(data, "dilihat detailnya")
    if i is None:
        return
    slot.menu(data[i][0], data[i][2])

def menu():
    while True:
        lihat()
        print("\n1. Buat area baru")
        print("2. Edit area")
        print("3. Hapus area")
        print("4. Detail slot parkir")
        print("0. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            buat()
        elif pilih == "2":
            edit()
        elif pilih == "3":
            hapus()
        elif pilih == "4":
            detail()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")