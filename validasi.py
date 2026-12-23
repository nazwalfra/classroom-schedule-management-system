DAFTAR_HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
DAFTAR_RUANG = [
    "Land-Sentani",
    "Land-Ayamaru",
    "Land-Limboto",
    "Land-Kerinci",
    "Land-Paniai",
]
JAM_BUKA = "08:00"
JAM_TUTUP = "18:30"
 
# Nama prodi PERSIS seperti yang tertulis di data jadwal
DAFTAR_PRODI = [
    "Data Science",
    "Ilmu Komputer",
    "Bisnis Digital",
    "DKV",
    "Psikologi",
    "Teknik Elektro",
    "AI",
    "STI",
    "EkoKeu",
    "Akn",
    "Teknik Industri",
    "Ilmu Komunikasi",
]
 
# Kamus: "nama lain" (huruf kecil) -> nama prodi di data
NAMA_LAIN = {
    "data science": "Data Science",
    "science data": "Data Science",
    "sains data": "Data Science",
    "ilmu komputer": "Ilmu Komputer",
    "ilkom": "Ilmu Komputer",
    "bisnis digital": "Bisnis Digital",
    "bisdig": "Bisnis Digital",
    "dkv": "DKV",
    "desain komunikasi visual": "DKV",
    "psikologi": "Psikologi",
    "psiko": "Psikologi",
    "teknik elektro": "Teknik Elektro",
    "ai": "AI",
    "artificial intelligence": "AI",
    "sti": "STI",
    "sistem dan teknologi informasi": "STI",
    "ekokeu": "EkoKeu",
    "ekonomi keuangan": "EkoKeu",
    "akn": "Akn",
    "akuntansi": "Akn",
    "akutansi": "Akn",          # salah ketik yang sering terjadi
    "teknik industri": "Teknik Industri",
    "ilmu komunikasi": "Ilmu Komunikasi",
    "il komun": "Ilmu Komunikasi",
}
 
 
# ---------- Fungsi cek (hasilnya True / False) ----------
def jam_valid(teks):
    """True kalau format jam benar: HH:MM (00:00 - 23:59)."""
    if len(teks) != 5 or teks[2] != ":":
        return False
    jam = teks[:2]
    menit = teks[3:]
    if not (jam.isdigit() and menit.isdigit()):
        return False
    return int(jam) <= 23 and int(menit) <= 59
 
 
def ke_menit(jam):
    """Ubah "HH:MM" jadi menit. Contoh: "08:30" -> 510."""
    bagian = jam.split(":")
    return int(bagian[0]) * 60 + int(bagian[1])
 
 
def cari_ruang(teks):
    """Cocokkan input dengan daftar ruang. Boleh nomor (1-5), nama lengkap,
    atau sebagian nama (misal 'ayamaru'). Hasilnya nama resmi, atau None."""
    teks = teks.strip().lower()
    if teks == "":
        return None
 
    if teks.isdigit():
        nomor = int(teks)
        if 1 <= nomor <= len(DAFTAR_RUANG):
            return DAFTAR_RUANG[nomor - 1]
        return None
 
    cocok = []
    for ruang in DAFTAR_RUANG:
        if teks == ruang.lower():
            return ruang
        if teks in ruang.lower():
            cocok.append(ruang)
 
    if len(cocok) == 1:
        return cocok[0]
    return None
 
 
def cari_prodi(teks):
    """Mencari prodi dari ketikan user (nama lengkap, singkatan, atau sebagian).
    Hasilnya LIST nama prodi di data. Kosong = tidak ketemu,
    lebih dari satu = ketikannya terlalu umum."""
    teks = teks.strip().lower()
    if teks == "":
        return []
 
    # 1) Cocok persis dengan kamus (ini yang dipakai untuk singkatan pendek seperti "ai")
    if teks in NAMA_LAIN:
        return [NAMA_LAIN[teks]]
 
    # 2) Cocok sebagian (minimal 3 huruf), misal "industri" -> Teknik Industri
    hasil = []
    if len(teks) >= 3:
        for nama_lain in NAMA_LAIN:
            if teks in nama_lain and NAMA_LAIN[nama_lain] not in hasil:
                hasil.append(NAMA_LAIN[nama_lain])
    return hasil
 
 
def pilih_prodi(teks):
    """Seperti cari_prodi, tapi boleh juga mengetik nomor dari daftar."""
    teks = teks.strip()
    if teks.isdigit():
        nomor = int(teks)
        if 1 <= nomor <= len(DAFTAR_PRODI):
            return [DAFTAR_PRODI[nomor - 1]]
        return []
    return cari_prodi(teks)
 
 
def pecah_jurusan(jurusan):
    """Pisahkan "Bisnis Digital D Reg 1" -> ("Bisnis Digital", "D Reg 1")."""
    for prodi in DAFTAR_PRODI:
        if jurusan.lower().startswith(prodi.lower()):
            return prodi, jurusan[len(prodi):].strip()
    return "", jurusan
 
 
def cek_rentang(jam_mulai, jam_selesai):
    """Mengembalikan pesan error kalau rentang jam salah, "" kalau benar."""
    mulai = ke_menit(jam_mulai)
    selesai = ke_menit(jam_selesai)
 
    if selesai <= mulai:
        return "Jam selesai harus lebih besar dari jam mulai."
    if mulai < ke_menit(JAM_BUKA) or selesai > ke_menit(JAM_TUTUP):
        return f"Jam kelas harus di antara {JAM_BUKA} - {JAM_TUTUP}."
    return ""
 
 
def ada_bentrok(jadwal, ruang, hari, jam_mulai, jam_selesai, abaikan=None):
    """Cek apakah ruang & hari tsb sudah terpakai di jam yang beririsan.
    Kalau ya: tampilkan pesan dan return True. Kalau aman: return False.
    'abaikan' = data yang sedang diubah (supaya tidak bentrok dengan dirinya)."""
    mulai = ke_menit(jam_mulai)
    selesai = ke_menit(jam_selesai)
 
    for data in jadwal:
        if data is abaikan:
            continue
 
        if data["ruang"] == ruang and data["hari"].lower() == hari.lower():
            mulai_lama = ke_menit(data["jam_mulai"])
            selesai_lama = ke_menit(data["jam_selesai"])
 
            # dua rentang jam beririsan kalau: mulai < selesai_lama DAN selesai > mulai_lama
            if mulai < selesai_lama and selesai > mulai_lama:
                if jam_mulai == data["jam_mulai"] and jam_selesai == data["jam_selesai"]:
                    print("\n[!] Data sudah ada! Ruang itu sudah dipakai di jam yang sama:")
                else:
                    print("\n[!] Jadwal bentrok dengan jadwal yang sudah ada:")
                print(f"    {data['ruang']} | {data['hari']} | "
                      f"{data['jam_mulai']}-{data['jam_selesai']} | "
                      f"{data['jurusan']} | {data.get('dosen', '-')}")
                return True
 
    return False
 
 
# ---------- Fungsi tampil ----------
def tampilkan_prodi():
    print("Daftar prodi:")
    nomor = 1
    for prodi in DAFTAR_PRODI:
        print(f"  {nomor}. {prodi}")
        nomor += 1
 
 
# ---------- Fungsi input (diulang terus sampai benar) ----------
def input_jam(pesan):
    while True:
        teks = input(pesan).strip()
        if jam_valid(teks):
            return teks
        print("  Format jam salah! Gunakan HH:MM, contoh 08:00 atau 13:30.")
 
 
def input_rentang_jam():
    """Minta jam mulai & selesai sampai rentangnya benar."""
    while True:
        jam_mulai = input_jam("Masukkan jam mulai (HH:MM): ")
        jam_selesai = input_jam("Masukkan jam selesai (HH:MM): ")
        pesan = cek_rentang(jam_mulai, jam_selesai)
        if pesan == "":
            return jam_mulai, jam_selesai
        print("  " + pesan + " Ulangi ya.")
 
 
def input_hari(pesan):
    while True:
        teks = input(pesan).strip().capitalize()
        if teks in DAFTAR_HARI:
            return teks
        print("  Hari tidak dikenal! Pilih: " + ", ".join(DAFTAR_HARI) + ".")
 
 
def input_ruang(pesan):
    """Tampilkan daftar ruang, user pilih nomor atau ketik namanya."""
    print("Daftar ruang:")
    nomor = 1
    for ruang in DAFTAR_RUANG:
        print(f"  {nomor}. {ruang}")
        nomor += 1
 
    while True:
        ruang = cari_ruang(input(pesan))
        if ruang is not None:
            return ruang
        print("  Ruang tidak ditemukan! Ketik nomor 1-5 atau nama ruangnya.")
 
 
def input_prodi(pesan):
    """Tampilkan daftar prodi, user pilih nomor / ketik nama / singkatan."""
    tampilkan_prodi()
 
    while True:
        cocok = pilih_prodi(input(pesan))
        if len(cocok) == 1:
            return cocok[0]
        if len(cocok) == 0:
            print("  Prodi tidak ditemukan! Ketik nomor, nama, atau singkatannya.")
        else:
            print("  Terlalu umum, cocok dengan: " + ", ".join(cocok) + ". Ketik lebih lengkap.")
 
 
def input_tidak_kosong(pesan):
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("  Isian tidak boleh kosong.")