from validasi import cari_prodi
 
 
def data_jadwal():
    # =========================
    # LAND - SENTANI
    # =========================
    sentani = [
        {
            "ruang": "Land-Sentani",
            "hari": "Senin",
            "jurusan": "Data Science Reg 1",
            "jam_mulai": "08:00",
            "jam_selesai": "10:30",
            "dosen": "Hedy P"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Senin",
            "jurusan": "Data Science Reg 1",
            "jam_mulai": "10:30",
            "jam_selesai": "13:00",
            "dosen": "Hedy P"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Senin",
            "jurusan": "Ilmu Komputer Reg A 1",
            "jam_mulai": "13:00",
            "jam_selesai": "15:30",
            "dosen": "Hedy P"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Selasa",
            "jurusan": "Ilmu Komputer Reg 5",
            "jam_mulai": "09:30",
            "jam_selesai": "11:00",
            "dosen": "Ihsan"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Selasa",
            "jurusan": "Ilmu Komputer Reg 5",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Fikri Hanif"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Selasa",
            "jurusan": "Bisnis Digital D Reg 1",
            "jam_mulai": "15:00",
            "jam_selesai": "18:00",
            "dosen": "Ninien"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Rabu",
            "jurusan": "Bisnis Digital Reg DM 5",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Mega Mariesta"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Rabu",
            "jurusan": "Bisnis Digital Reg DM 5",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Lina"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Rabu",
            "jurusan": "Bisnis Digital D Reg DM 5",
            "jam_mulai": "15:00",
            "jam_selesai": "18:00",
            "dosen": "Ninien"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Kamis",
            "jurusan": "DKV Reg B 1",
            "jam_mulai": "08:00",
            "jam_selesai": "10:30",
            "dosen": "Melinda"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Kamis",
            "jurusan": "Psikologi Reg A 1",
            "jam_mulai": "12:00",
            "jam_selesai": "15:30",
            "dosen": "Dharma Novri"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Kamis",
            "jurusan": "Ilmu Komputer Reg A 1",
            "jam_mulai": "15:30",
            "jam_selesai": "18:00",
            "dosen": "Herwinto"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Jumat",
            "jurusan": "DKV Reg A 1",
            "jam_mulai": "09:00",
            "jam_selesai": "11:30",
            "dosen": "Erika S"
        },
        {
            "ruang": "Land-Sentani",
            "hari": "Jumat",
            "jurusan": "DKV Reg A 1",
            "jam_mulai": "14:00",
            "jam_selesai": "16:30",
            "dosen": "Kriswanto"
        }
    ]
 
    # =========================
    # LAND - AYAMARU
    # =========================
    ayamaru = [
        {
            "ruang": "Land-Ayamaru",
            "hari": "Senin",
            "jurusan": "Teknik Elektro Reg 1",
            "jam_mulai": "08:00",
            "jam_selesai": "09:30",
            "dosen": "Imadudin Zanky"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Senin",
            "jurusan": "Bisnis Digital Reg DA 5",
            "jam_mulai": "11:30",
            "jam_selesai": "14:00",
            "dosen": "Deriqqa M"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Senin",
            "jurusan": "Bisnis Digital Reg DA 5",
            "jam_mulai": "15:00",
            "jam_selesai": "18:00",
            "dosen": "Hanna"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Selasa",
            "jurusan": "AI Reg 1",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Fikri Hanif"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Selasa",
            "jurusan": "Data Science Reg 1",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Ridwan"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Rabu",
            "jurusan": "AI Reg 1",
            "jam_mulai": "08:30",
            "jam_selesai": "10:00",
            "dosen": "Madya Prayogie"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Rabu",
            "jurusan": "AI Reg 1",
            "jam_mulai": "10:00",
            "jam_selesai": "11:30",
            "dosen": "Madya Prayogie"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Rabu",
            "jurusan": "STI Reg 5",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Nabila Syukri"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Rabu",
            "jurusan": "Teknik Elektro Reg 1",
            "jam_mulai": "14:30",
            "jam_selesai": "17:00",
            "dosen": "Charis Revo"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Kamis",
            "jurusan": "EkoKeu Reg B 1",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Dwi Irawan"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Kamis",
            "jurusan": "STI Reg 5",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Nabila Syukri"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Kamis",
            "jurusan": "STI Reg 5",
            "jam_mulai": "15:30",
            "jam_selesai": "18:00",
            "dosen": "Ferdian"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Jumat",
            "jurusan": "EkoKeu Reg 5",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Dwi Irawan"
        },
        {
            "ruang": "Land-Ayamaru",
            "hari": "Jumat",
            "jurusan": "EkoKeu Reg 5",
            "jam_mulai": "14:00",
            "jam_selesai": "17:00",
            "dosen": "Hanna"
        }
    ]
 
    # =========================
    # LAND - LIMBOTO
    # =========================
    limboto = [
        {
            "ruang": "Land-Limboto",
            "hari": "Senin",
            "jurusan": "EkoKeu Reg 1",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Irham"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Senin",
            "jurusan": "EkoKeu Reg 1",
            "jam_mulai": "12:00",
            "jam_selesai": "15:00",
            "dosen": "Desiree"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Selasa",
            "jurusan": "Data Science Reg 5",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Anung Grahito"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Selasa",
            "jurusan": "Data Science Reg 5",
            "jam_mulai": "12:00",
            "jam_selesai": "13:30",
            "dosen": "Ninien"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Selasa",
            "jurusan": "Ilmu Komputer Reg A 1",
            "jam_mulai": "14:00",
            "jam_selesai": "17:00",
            "dosen": "Dyasputro"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Rabu",
            "jurusan": "EkoKeu Reg A 1",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Dwi Irawan"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Rabu",
            "jurusan": "EkoKeu Reg A 1",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Agistya"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Kamis",
            "jurusan": "AI Reg 1",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Fikri Hanif"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Kamis",
            "jurusan": "AI Reg 1",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Fikri Hanif"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Jumat",
            "jurusan": "Data Science Reg 1",
            "jam_mulai": "09:00",
            "jam_selesai": "11:30",
            "dosen": "Uli"
        },
        {
            "ruang": "Land-Limboto",
            "hari": "Jumat",
            "jurusan": "Akn Reg 1",
            "jam_mulai": "13:30",
            "jam_selesai": "16:30",
            "dosen": "Putri Novelia"
        }
    ]
 
    # =========================
    # LAND - KERINCI
    # =========================
    kerinci = [
        {
            "ruang": "Land-Kerinci",
            "hari": "Senin",
            "jurusan": "Bisnis Digital B 1",
            "jam_mulai": "08:30",
            "jam_selesai": "11:30",
            "dosen": "Dinar"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Senin",
            "jurusan": "Psikologi Reg C 1",
            "jam_mulai": "12:00",
            "jam_selesai": "13:30",
            "dosen": "Jonathan L.S"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Senin",
            "jurusan": "Psikologi Reg C 1",
            "jam_mulai": "13:30",
            "jam_selesai": "15:00",
            "dosen": "Jonathan L.S"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Senin",
            "jurusan": "Psikologi Reg C 1",
            "jam_mulai": "16:30",
            "jam_selesai": "18:00",
            "dosen": "Imadudin Zanky"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Selasa",
            "jurusan": "Psikologi Reg A 1",
            "jam_mulai": "09:00",
            "jam_selesai": "10:30",
            "dosen": "Jonathan L.S"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Selasa",
            "jurusan": "Psikologi Reg A 1",
            "jam_mulai": "10:30",
            "jam_selesai": "13:00",
            "dosen": "Jonathan L.S"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Selasa",
            "jurusan": "Psikologi Reg A 1",
            "jam_mulai": "14:30",
            "jam_selesai": "17:00",
            "dosen": "Dharma Novri"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Rabu",
            "jurusan": "Data Science Reg 1",
            "jam_mulai": "09:30",
            "jam_selesai": "12:00",
            "dosen": "Uli"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Rabu",
            "jurusan": "STI Reg A 1",
            "jam_mulai": "12:30",
            "jam_selesai": "14:00",
            "dosen": "Rozan"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Rabu",
            "jurusan": "STI Reg A 1",
            "jam_mulai": "14:00",
            "jam_selesai": "15:30",
            "dosen": "Rozan"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Rabu",
            "jurusan": "AI Reg 1",
            "jam_mulai": "15:30",
            "jam_selesai": "18:00",
            "dosen": "Fikri Hanif"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Kamis",
            "jurusan": "Teknik Industri Reg 1",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Fella Amalia"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Jumat",
            "jurusan": "Ilmu Komunikasi Reg B 1",
            "jam_mulai": "09:00",
            "jam_selesai": "11:30",
            "dosen": "Yudha Ikhsan"
        },
        {
            "ruang": "Land-Kerinci",
            "hari": "Jumat",
            "jurusan": "Ilmu Komunikasi Reg B 1",
            "jam_mulai": "14:00",
            "jam_selesai": "16:30",
            "dosen": "Calvin Tauhid"
        }
    ]
 
    # =========================
    # LAND - PANIAI
    # =========================
    paniai = [
        {
            "ruang": "Land-Paniai",
            "hari": "Senin",
            "jurusan": "EkoKeu Reg 5",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Anita Fauziah"
        },
        {
            "ruang": "Land-Paniai",
            "hari": "Selasa",
            "jurusan": "EkoKeu Reg B 1",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "Dwi Irawan"
        },
        {
            "ruang": "Land-Paniai",
            "hari": "Selasa",
            "jurusan": "EkoKeu Reg B 1",
            "jam_mulai": "13:00",
            "jam_selesai": "15:30",
            "dosen": "Hendi"
        },
        {
            "ruang": "Land-Paniai",
            "hari": "Rabu",
            "jurusan": "Akn Reg 1",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Wahyu Mulyadi"
        },
        {
            "ruang": "Land-Paniai",
            "hari": "Rabu",
            "jurusan": "Akn Reg 1",
            "jam_mulai": "15:30",
            "jam_selesai": "18:00",
            "dosen": "Agistya"
        },
        {
            "ruang": "Land-Paniai",
            "hari": "Kamis",
            "jurusan": "Data Science Reg 5",
            "jam_mulai": "08:30",
            "jam_selesai": "11:00",
            "dosen": "M. Zillullah M"
        },
        {
            "ruang": "Land-Paniai",
            "hari": "Kamis",
            "jurusan": "EkoKeu Reg B 1",
            "jam_mulai": "12:00",
            "jam_selesai": "14:30",
            "dosen": "Hendi"
        },
        {
            "ruang": "Land-Paniai",
            "hari": "Jumat",
            "jurusan": "Data Science Reg 1",
            "jam_mulai": "14:00",
            "jam_selesai": "16:30",
            "dosen": "Ridwan"
        }
    ]
 
    # =========================
    # GABUNGKAN SEMUA JADWAL
    # =========================
    jadwal = sentani + ayamaru + limboto + kerinci + paniai
 
    return jadwal
 
 
# Fungsi pencarian jadwal
def cari_jadwal(jadwal, hari, nama_jurusan):
    kata = nama_jurusan.strip().lower()
 
    # Terjemahkan ketikan user ke nama prodi di data
    # Contoh: "akuntansi" -> ["Akn"], "industri" -> ["Teknik Industri"]
    prodi_cocok = cari_prodi(kata)
 
    hasil = []
 
    for data in jadwal:
        if data["hari"].lower() == hari.lower():
            jurusan = data["jurusan"].lower()
            cocok = False
 
            # Cara 1: jurusan di data diawali nama prodi hasil terjemahan
            for prodi in prodi_cocok:
                if jurusan.startswith(prodi.lower()):
                    cocok = True
 
            # Cara 2: ketikan user langsung ada di nama jurusan (misal "reg 5", "dm")
            if len(kata) >= 3 and kata in jurusan:
                cocok = True
 
            if cocok:
                hasil.append(data)
 
    return hasil