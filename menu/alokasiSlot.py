import menu.area as area
import menu.slot as slot


def cari_slot_kosong(jenis):
    for kode_area, jenis_area, kapasitas in area.baca():
        if jenis_area == jenis:
            for s in slot.slot_area(slot.baca(), kode_area):
                if s[2]:
                    return s
    return None


def ubah_status(kode_area, kode_slot, kosong):
    data = slot.baca()
    for s in data:
        if s[0] == kode_area and s[1] == kode_slot:
            s[2] = kosong
    slot.tulis(data)