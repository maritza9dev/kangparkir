import menu.dataKendaraan as dk

def menu():
    data = dk.baca()
    parkir = data[data["status"] == "belum_bayar"]
    print("\n--- Rekap Data Kendaraan (sedang parkir) ---")
    if parkir.empty:
        print("Tidak ada kendaraan yang sedang parkir.")
    else:
        print(parkir[["plat", "jenis", "waktu_masuk", "area", "slot", "token"]].to_string(index=False))
        print("Jumlah kendaraan:", len(parkir))