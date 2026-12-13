import menu.deteksiKendaraan as deken
import menu.rekapKendaraan as reken
import menu.rekapTransaksi as retra
import menu.pembayaran as pembayaran #ini msh blm karena aku bingung sama kodingannya

def menu():
    while True:
        print("\n== OPERATOR ==")
        print("1. Deteksi Kendaraan")
        print("2. Rekap Data Kendaraan")
        print("3. Rekap Data Transaksi")
        print("4. Pembayaran")
        print("0. Logout")
        pilih = input("Masukan angka yang di pilih: ")
        if pilih == "1":
            deken.deteksi_awal()
        elif pilih == "2":
            reken.menu()
        elif pilih == "3":
            retra.menu()
        # elif pilih == "4":
            # pembayaran.menu()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")
