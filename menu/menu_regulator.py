import menu.pengguna as pengguna
import menu.area as area

def menu():
    while True:
        print("\n== REGULATOR ==")
        print("1. Lihat data pengguna")
        print("2. Lihat area parkir")
        print("0. Logout")
        pilih = input("Masukan angka yang di pilih: ")
        if pilih == "1":
            pengguna.menu()
        elif pilih == "2":
            area.menu()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")