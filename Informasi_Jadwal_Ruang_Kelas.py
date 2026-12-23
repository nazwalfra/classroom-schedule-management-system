from jadwal_kelas import data_jadwal, cari_jadwal
from kelas_kosong import cari_kelas_kosong
from tambah_pengguna_kelas import tambah_pengguna_kelas
from ubah_hapus_jadwal import ubah_jadwal, hapus_jadwal
from validasi import DAFTAR_RUANG, input_hari, input_tidak_kosong, ke_menit
 
jadwal = data_jadwal()
 
 
while True:
    print("\n=== Informasi Jadwal Ruang Kelas Blok A ===")
    print("Ruang yang tersedia: Sentani, Ayamaru, Limboto, Kerinci, Paniai")
    print("1. Cari Jadwal Kelas")
    print("2. Cari Kelas Kosong")
    print("3. Tambah Penggunaan Kelas")
    print("4. Ubah Jadwal")
    print("5. Hapus Jadwal")
    print("0. Keluar")
 
    pilihan = input("Masukkan Pilihan Anda (0-5): ").strip()
 
    if pilihan == "1":
        print("\n=== Cari Jadwal Kelas ===")
        hari = input_hari("Masukkan Hari: ")
        nm_jurusan = input_tidak_kosong("Masukkan Prodi: ")
 
        hasil = cari_jadwal(jadwal, hari, nm_jurusan)
        hasil.sort(key=lambda d: ke_menit(d["jam_mulai"]))   # urut dari jam paling pagi
 
        if hasil:
            for data in hasil:
                print(f"Ruang       : {data['ruang']}")
                print(f"Jurusan     : {data['jurusan']}")
                print(f"Jam         : {data['jam_mulai']} - {data['jam_selesai']}")
                print(f"Dosen       : {data.get('dosen', '-')}")
                print("-" * 30)
        else:
            print("Jadwal tidak ditemukan.")
 
    elif pilihan == "2":
        print("\n=== Pencarian Kelas Kosong ===")
        hari = input_hari("Masukkan hari: ")
 
        hasil = cari_kelas_kosong(jadwal, hari)
 
        print("\n=== Hasil Pencarian Kelas Kosong ===")
        if hasil:
            for data in hasil:
                print(f"{data['ruang']:<14}: {data['jam_mulai']} - {data['jam_selesai']}")
        else:
            print("Tidak ada waktu kosong yang ditemukan.")
 
    elif pilihan == "3":
        tambah_pengguna_kelas(jadwal)
 
    elif pilihan == "4":
        ubah_jadwal(jadwal)
 
    elif pilihan == "5":
        hapus_jadwal(jadwal)
 
    elif pilihan == "0":
        print("Terima kasih telah menggunakan sistem!")
        break
 
    else:
        print("Pilihan tidak valid. Silakan pilih 0-5.")
 
    input("\nTekan Enter untuk kembali ke menu utama...")