def menu():
    while True:
        lihat()
        print("\n1. Buat pengguna baru")
        print("2. Edit data pengguna")
        print("3. Hapus data pengguna")
        print("0. Keluar")
        pilih = input("Pilih: ")
        if pilih == "1":
            print("buat")
        elif pilih == "2":
            print("edit")
        elif pilih == "3":
            print("hapus")
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")