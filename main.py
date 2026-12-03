import menu_regulator
import menu_operator
import menu_penyelia
import os

akun = "akun.txt" 
regulator = ("admin", "admin123")  

def cek_login(usn, pw):
    if (usn, pw) == regulator:
        return "regulator"
    if os.path.exists(akun):
        with open(akun) as f:
            for baris in f:
                u, p, role = baris.strip().split(",")
                if u == usn and p == pw:
                    return role
    return None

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