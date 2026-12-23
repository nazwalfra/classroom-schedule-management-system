from validasi import (
    DAFTAR_HARI, input_hari, jam_valid, ke_menit, cari_ruang,
    pilih_prodi, pecah_jurusan, tampilkan_prodi, cek_rentang, ada_bentrok,
)
 
 
# ===== Fungsi kecil (pengganti lambda) =====
def urutan(data):
    return (data["ruang"], ke_menit(data["jam_mulai"]))
 
 
def hari_valid(teks):
    return teks.capitalize() in DAFTAR_HARI
 
 
def ruang_valid(teks):
    return cari_ruang(teks) is not None
 
 
def prodi_valid(teks):
    return len(pilih_prodi(teks)) == 1
# ===========================================
 
 
def _pilih_jadwal(jadwal):
    """Cari jadwal berdasarkan hari & ruang, lalu user memilih salah satu
    dari daftar bernomor. Mengembalikan data yang dipilih (atau None)."""
    hari = input_hari("Masukkan hari: ")
    ruang = input("Masukkan nama ruang (boleh sebagian, Enter = semua ruang): ").strip().lower()
 
    kandidat = []
    for data in jadwal:
        if data["hari"] == hari and ruang in data["ruang"].lower():
            kandidat.append(data)
    kandidat.sort(key=urutan)
 
    if not kandidat:
        print("Jadwal tidak ditemukan.")
        return None
 
    print("\nJadwal yang ditemukan:")
    no = 1
    for data in kandidat:
        print(
            f"{no}. {data['ruang']} | {data['jurusan']} | "
            f"{data['jam_mulai']}-{data['jam_selesai']} | "
            f"{data.get('dosen', '-')}"
        )
        no += 1
 
    while True:
        pilihan = input("Pilih nomor jadwal (Enter untuk batal): ").strip()
        if pilihan == "":
            print("Dibatalkan.")
            return None
        if pilihan.isdigit() and 1 <= int(pilihan) <= len(kandidat):
            return kandidat[int(pilihan) - 1]
        print("  Nomor tidak valid.")
 
 
def _tanya_ubah(label, nilai_lama, cek=None, pesan_salah=""):
    """Tanya nilai baru. Enter = tetap pakai nilai lama.
    Kalau ada fungsi cek dan input salah, diulang sampai benar."""
    while True:
        baru = input(f"{label} [{nilai_lama}] (Enter = tetap): ").strip()
        if baru == "":
            return nilai_lama
        if cek is None or cek(baru):
            return baru
        print("  " + pesan_salah)
 
 
def ubah_jadwal(jadwal):
    print("\n=== Ubah Jadwal ===")
    data = _pilih_jadwal(jadwal)
    if data is None:
        return
 
    prodi_lama, kelas_lama = pecah_jurusan(data["jurusan"])
 
    print("\nTekan Enter kalau tidak ingin mengubah bagian itu.")
 
    ruang = _tanya_ubah(
        "Ruang", data["ruang"],
        cek=ruang_valid,
        pesan_salah="Ruang tidak ditemukan! Contoh: Sentani, Ayamaru, Limboto, Kerinci, Paniai.",
    )
    ruang = cari_ruang(ruang)   # samakan dengan nama resmi
 
    tampilkan_prodi()
    prodi = _tanya_ubah(
        "Prodi", prodi_lama,
        cek=prodi_valid,
        pesan_salah="Prodi tidak ditemukan / terlalu umum! Ketik nomor, nama, atau singkatannya.",
    )
    prodi = pilih_prodi(prodi)[0]   # samakan dengan nama prodi di data
 
    kelas = _tanya_ubah("Kelas", kelas_lama)
    dosen = _tanya_ubah("Dosen", data.get("dosen", "-"))
    hari = _tanya_ubah(
        "Hari", data["hari"],
        cek=hari_valid,
        pesan_salah="Hari tidak dikenal! Pilih: " + ", ".join(DAFTAR_HARI) + ".",
    ).capitalize()
 
    while True:
        jam_mulai = _tanya_ubah(
            "Jam mulai", data["jam_mulai"],
            cek=jam_valid, pesan_salah="Format jam salah! Gunakan HH:MM, contoh 08:00.",
        )
        jam_selesai = _tanya_ubah(
            "Jam selesai", data["jam_selesai"],
            cek=jam_valid, pesan_salah="Format jam salah! Gunakan HH:MM, contoh 10:30.",
        )
        pesan = cek_rentang(jam_mulai, jam_selesai)
        if pesan == "":
            break
        print("  " + pesan + " Ulangi ya.")
 
    # Cek bentrok (data yang sedang diubah diabaikan)
    if ada_bentrok(jadwal, ruang, hari, jam_mulai, jam_selesai, abaikan=data):
        print("Perubahan dibatalkan, jadwal tetap seperti semula.")
        return
 
    # Semua valid, baru data diubah
    data["ruang"] = ruang
    data["jurusan"] = (prodi + " " + kelas).strip()
    data["dosen"] = dosen
    data["hari"] = hari
    data["jam_mulai"] = jam_mulai
    data["jam_selesai"] = jam_selesai
 
    print("\nJadwal berhasil diubah!")
 
 
def hapus_jadwal(jadwal):
    print("\n=== Hapus Jadwal ===")
    data = _pilih_jadwal(jadwal)
    if data is None:
        return
 
    while True:
        yakin = input(
            f"Yakin hapus jadwal {data['ruang']} - {data['jurusan']} "
            f"({data['hari']} {data['jam_mulai']}-{data['jam_selesai']})? (y/n): "
        ).strip().lower()
        if yakin == "y":
            jadwal.remove(data)
            print("Jadwal berhasil dihapus!")
            return
        if yakin == "n":
            print("Penghapusan dibatalkan.")
            return
        print("  Ketik y atau n saja.")