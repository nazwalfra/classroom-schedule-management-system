from validasi import DAFTAR_RUANG, JAM_BUKA, JAM_TUTUP, ke_menit
 
 
def ke_jam(menit):
    """Ubah menit jadi "HH:MM". Contoh: 510 -> "08:30"."""
    return f"{menit // 60:02d}:{menit % 60:02d}"
 
 
def cari_kelas_kosong(jadwal, hari):
    buka = ke_menit(JAM_BUKA)
    tutup = ke_menit(JAM_TUTUP)
    hasil = []
 
    for ruang in DAFTAR_RUANG:
        # Kumpulkan jam terpakai di ruang & hari ini
        terpakai = []
        for data in jadwal:
            if data["ruang"] == ruang and data["hari"].lower() == hari.lower():
                terpakai.append((ke_menit(data["jam_mulai"]), ke_menit(data["jam_selesai"])))
        terpakai.sort()
 
        # Geser "waktu_sekarang" dari jam buka, catat celah di antara kelas
        waktu_sekarang = buka
        for mulai, selesai in terpakai:
            if mulai > waktu_sekarang:
                hasil.append({
                    "hari": hari.capitalize(),
                    "ruang": ruang,
                    "jam_mulai": ke_jam(waktu_sekarang),
                    "jam_selesai": ke_jam(min(mulai, tutup)),
                })
            waktu_sekarang = max(waktu_sekarang, selesai)
            if waktu_sekarang >= tutup:
                break
 
        # Celah setelah kelas terakhir sampai jam tutup
        if waktu_sekarang < tutup:
            hasil.append({
                "hari": hari.capitalize(),
                "ruang": ruang,
                "jam_mulai": ke_jam(waktu_sekarang),
                "jam_selesai": ke_jam(tutup),
            })
 
    return hasil