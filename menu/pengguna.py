import os
from konfigurasi import FILE_AKUN

def lihat():
    print("\n=== Data Pengguna ===")
    ada = False
    if os.path.exists(FILE_AKUN):
        print(f"{'No':<4}{'Username':<14}{'Password':<14}{'Role'}")
        print("-" * 40)
        no = 1
        with open(FILE_AKUN) as f:
            for baris in f:
                usn, pw, role = baris.strip().split(",")
                print(f"{no:<4}{usn:<14}{pw:<14}{role}")
                no +=1
                ada = True
    if not ada:
        print("Belum ada data pengguna.")

def buat():
    usn = input("Username baru: ").strip()
    pw = input("Password: ")
    role = input("Role (regulator/operator/penyelia): ").strip().lower()

    if os.path.exists(FILE_AKUN):
        with open(FILE_AKUN) as f:
            for baris in f:
                if baris.split(",")[0] == usn:
                    sudah_ada = True
                else:
                    sudah_ada = False

    if usn == "" or pw == "" or "," in usn or "," in pw:
        print("Username/password tidak valid.")
    elif sudah_ada:
        print("Username sudah dipakai.")
    elif role not in ("regulator", "operator", "penyelia"):
        print("Role tidak valid.")
    else:
        awalan = ""
        if os.path.exists(FILE_AKUN) and os.path.getsize(FILE_AKUN) > 0:
            with open(FILE_AKUN) as f:
                if not f.read().endswith("\n"):
                    awalan = "\n"
        with open(FILE_AKUN, "a") as f:
            f.write(f"{awalan}{usn},{pw},{role}\n")
        print(f"Akun {role} '{usn}' dibuat.")

def baca():
    if not os.path.exists(FILE_AKUN):
        return []
    with open(FILE_AKUN) as f:
        return [baris.strip().split(",") for baris in f if baris.strip()]

def tulis(data):
    with open(FILE_AKUN, "w") as f:
        for usn, pw, role in data:
            f.write(f"{usn},{pw},{role}\n")

def pilih_data(data, aksi):
    if not data:
        print("Belum ada data pengguna.")
        return None
    no = input(f"Nomor pengguna yang akan {aksi}: ")
    if not no.isdigit() or not 1 <= int(no) <= len(data):
        print("Nomor tidak valid.")
        return None
    return int(no) - 1

def larang_modifikasi(pengguna):
    data = baca()
    if pengguna[2] == "regulator":
        jumlah_regulator = 0
        for baris in data:
            if len(baris) >= 3 and baris[2] == "regulator":
                jumlah_regulator += 1
        if jumlah_regulator <= 1:
            return True
        else:
            return False

def edit():
    data = baca()
    i = pilih_data(data, "edit")
    if i is None:
        return
    usn, pw, role = data[i]
    print("Kosongkan jika tidak ingin diubah.")
    usn_baru = input(f"Username [{usn}]: ").strip() or usn
    pw_baru = input("Password [tetap]: ") or pw
    role_baru = input(f"Role [{role}]: ").strip().lower() or role

    for k in range(len(data)):
        if k != i and data[k][0] == usn_baru:
            kembar = True
        else:
            kembar = False

    if "," in usn_baru or "," in pw_baru:
        print("Username/password tidak boleh mengandung koma.")
    elif kembar:
        print("Username sudah dipakai.")
    elif role_baru not in ("regulator", "operator", "penyelia"):
        print("Role tidak valid.")
    elif role_baru != "regulator" and larang_modifikasi(data[i]):
        print(f"Pengguna {data[i][0]} adalah regulator satu-satunya. Jika Anda mengganti role pengguna ini maka Anda tidak bisa login kembali sebagai regulator.")
    else:
        data[i] = [usn_baru, pw_baru, role_baru]
        tulis(data)
        print("Data pengguna diperbarui.")

def hapus():
    data = baca()
    i = pilih_data(data, "hapus")
    if i is None:
        return

    if larang_modifikasi(data[i]):
        print(f"Pengguna {data[i][0]} adalah regulator satu-satunya. Jika Anda menghapus pengguna ini maka Anda tidak bisa login kembali sebagai regulator.")
        return
    
    yakin = input(f"Hapus '{data[i][0]}'? (y/n): ").strip().lower()
    if yakin == "y":
        data.pop(i)
        tulis(data)
        print("Data pengguna dihapus.")
    else:
        print("Dibatalkan.")

def menu():
    while True:
        lihat()
        print("\n1. Buat pengguna baru")
        print("2. Edit data pengguna")
        print("3. Hapus data pengguna")
        print("0. Keluar")
        pilih = input("Pilih: ")
        if pilih == "1":
            buat()
        elif pilih == "2":
            edit()
        elif pilih == "3":
            hapus()
        elif pilih == "0":
            break
        else:
            print("Pilihan tidak valid.")