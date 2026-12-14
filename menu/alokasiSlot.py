import menu.area as area
import menu.slot as slot


def cari_slot_kosong(jenis):
    # linear search: area dengan jenis sama -> slot pertama yang masih kosong
    for kode_area, jenis_area, kapasitas in area.baca():
        if jenis_area == jenis:
            for s in slot.slot_area(slot.baca(), kode_area):
                if s[2]:  # True = kosong
                    return s  # [kode_area, kode_slot, kosong, deskripsi]
    return None


def ubah_status(kode_area, kode_slot, kosong):
    data = slot.baca()
    for s in data:
        if s[0] == kode_area and s[1] == kode_slot:
            s[2] = kosong
    slot.tulis(data)