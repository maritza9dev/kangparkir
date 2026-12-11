import menu.menu_regulator as menu_regulator
import menu.menu_operator as menu_operator
import menu.menu_penyelia as menu_penyelia
import menu.pengunjung as pengunjung
import os
from konfigurasi import FILE_AKUN

regulator = ("admin", "admin123")  

def cek_login(usn, pw):
    if (usn, pw) == regulator:
        return "regulator"
    if os.path.exists(FILE_AKUN):
        with open(FILE_AKUN) as f:
            for baris in f:
                u, p, role = baris.strip().split(",")
                if u == usn and p == pw:
                    return role
    return None

def login():
    print("=== Login ===")
    usn = input("Masukan username: ")
    pw = input("Masukan Password: ")
    role = cek_login(usn, pw)

    if role == "regulator":
        menu_regulator.menu()
    elif role == "operator":
        menu_operator.menu()
    elif role == "penyelia":
        menu_penyelia.menu()
    else:
        print("Maaf terdapat kesalahan")

while True:
    print("\n=== SISTEM KANGPARKIR ===")
    print("1. Pengunjung")
    print("2. Login Staf")
    print("0. Keluar")
    pilih = input("Pilih: ")
    if pilih == "1":
        pengunjung.menu()
    elif pilih == "2":
        login()
    elif pilih == "0":
        print("Byee!")
        break
    else:
        print("Pilihan tidak valid.")