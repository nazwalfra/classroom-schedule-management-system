from validasi import (
    input_hari, input_ruang, input_prodi, input_rentang_jam,
    input_tidak_kosong, ada_bentrok,
)
 
 
def tambah_pengguna_kelas(jadwal):
    print("\n=== Tambah Pengguna Kelas ===")
 
    dosen = input_tidak_kosong("Masukkan nama dosen/pengguna: ")
    prodi = input_prodi("Pilih prodi (nomor/nama/singkatan): ")
    kelas = input_tidak_kosong("Masukkan kelas (contoh: Reg 1, Reg A 1): ")
    ruang = input_ruang("Pilih ruang kelas (nomor/nama): ")
    hari = input_hari("Masukkan hari: ")
    jam_mulai, jam_selesai = input_rentang_jam()
 
    # Cek dulu: kalau ruang sudah terpakai / bentrok, data TIDAK disimpan
    if ada_bentrok(jadwal, ruang, hari, jam_mulai, jam_selesai):
        print("Penambahan dibatalkan.")
        return
 
    jadwal.append({
        "ruang": ruang,
        "hari": hari,
        "jurusan": prodi + " " + kelas,    # contoh: "Akn Reg 1"
        "jam_mulai": jam_mulai,
        "jam_selesai": jam_selesai,
        "dosen": dosen,
    })
 
    print("\nPengguna kelas berhasil ditambahkan!")