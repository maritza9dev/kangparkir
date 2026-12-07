# import pengguna
import random
dbPlat = "plat_kendaraan.csv"

def deteksi_awal():
    while True:
        print("\n Deteksi Kendaraan")
        print("1. Otomatis")
        print("2. Manual")
        print("3. Log Out")
        pilih = int(input("Masukan metode mana yang ingin digunakan: "))

        if pilih == "1":
            print("Deteksi") #bentar
        elif pilih == "2":
            Manual = input("Silahkan masukan plat nomor: ")
        elif pilih == "3":
            break
        else:
            print("Input tidak valid")

def otomatis():
    gagalBaca = 0
    while True:
        if gagalBaca < 3:
            print("\nMendeteksi plat")