import menu.deteksiKendaraan as deken

def kendaraan_masuk():
    hasil = deken.deteksi_otomatis()
    if hasil:
        print("\nSilakan parkir di slot yang ditentukan.")
        print("Simpan token untuk keluar.")

def menu():
    while True:
        print("\n== PENGUNJUNG ==")
        print("1. Kendaraan masuk")
        print("0. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            kendaraan_masuk()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")