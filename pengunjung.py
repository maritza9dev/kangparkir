def kendaraan_masuk():
    # Placeholder: nanti diisi oleh sistem
    plat = "-"          # TODO: data dummy (input manual operator jika gagal)
    jenis = "-"         # TODO: mobil/motor
    waktu_masuk = "-"   # TODO: waktu saat kendaraan masuk
    slot_parkir = "-"   # TODO: cari slot kosong sesuai jenis
    lokasi = "-"        # TODO: deskripsi slot dari slot.txt
    token = "----"      # TODO: 4 karakter acak dan unik

    print("\n=== KENDARAAN TERDETEKSI ===")
    print(f"Plat Nomor   : {plat}")
    print(f"Jenis        : {jenis}")
    print(f"Waktu Masuk  : {waktu_masuk}")
    print(f"Slot Parkir  : {slot_parkir}")
    print(f"Lokasi       : {lokasi}")
    print(f"Token        : {token}")
    print("\nSilakan parkir di slot yang ditentukan.")
    print("Simpan token untuk keluar.")


def kendaraan_keluar():
    print("\n=== KENDARAAN KELUAR ===")
    token = input("Masukkan token: ").strip().upper()
    if token == "":
        print("Token tidak boleh kosong.")
        return

    # TODO: cek token. Jika tidak cocok, operator cek kepemilikan manual
    plat = "-"
    durasi = "-"
    biaya = "-"
    denda = "-"
    total = "-"

    print(f"\nPlat Nomor : {plat}")
    print(f"Durasi     : {durasi}")
    print(f"Biaya      : {biaya}")
    print(f"Denda      : {denda}")
    print(f"Total      : {total}")

    # TODO: simulasi tap KUE, catat transaksi, kosongkan slot
    print("\n(Pembayaran belum tersedia)")


def menu():
    while True:
        print("\n== PENGUNJUNG ==")
        print("1. Kendaraan masuk")
        print("2. Kendaraan keluar")
        print("0. Kembali")
        pilih = input("Pilih: ")
        if pilih == "1":
            kendaraan_masuk()
        elif pilih == "2":
            kendaraan_keluar()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")