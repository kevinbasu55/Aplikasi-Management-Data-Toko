from getpass import getpass

# ============================================================
# APLIKASI PENGELOLAAN DATA TOKO
# ============================================================

daftar_TOKO = [
    {
        "id_TOKO": "M001",
        "nama_toko": "Kopi Nusantara",
        "kategori": "Minuman",
        "kota": "Jakarta",
        "tanggal_bergabung": "2025-01-10",
        "status": "Aktif"
    },
    {
        "id_TOKO": "M002",
        "nama_toko": "Ayam Bakar Jaya",
        "kategori": "Makanan",
        "kota": "Bandung",
        "tanggal_bergabung": "2025-02-15",
        "status": "Aktif"
    },
    {
        "id_TOKO": "M003",
        "nama_toko": "Burger Lokal",
        "kategori": "Makanan Cepat Saji",
        "kota": "Surabaya",
        "tanggal_bergabung": "2025-03-20",
        "status": "Aktif"
    },
    {
        "id_TOKO": "M004",
        "nama_toko": "Roti Enak",
        "kategori": "Toko Roti",
        "kota": "Jakarta",
        "tanggal_bergabung": "2025-04-05",
        "status": "Aktif"
    },
    {
        "id_TOKO": "M005",
        "nama_toko": "Mie Pedas Mantap",
        "kategori": "Mi",
        "kota": "Bandung",
        "tanggal_bergabung": "2025-05-12",
        "status": "Tidak Aktif"
    },
    {
        "id_TOKO": "M006",
        "nama_toko": "Es Teh Nusantara",
        "kategori": "Minuman",
        "kota": "Lampung",
        "tanggal_bergabung": "2025-06-01",
        "status": "Aktif"
    }
]


def tampilkan_data_TOKO(data_TOKO=None):
    """Menampilkan seluruh data TOKO."""
    if data_TOKO is None:
        data_TOKO = daftar_TOKO

    if not data_TOKO:
        print("Data TOKO tidak ditemukan.")
        return

    print("=" * 105)
    print(
        f"{'ID TOKO':<12} "
        f"{'Nama Toko':<22} "
        f"{'Kategori':<22} "
        f"{'Kota':<12} "
        f"{'Tanggal Bergabung':<20} "
        f"{'Status':<15}"
    )
    print("=" * 105)

    for TOKO in data_TOKO:
        print(
            f"{TOKO['id_TOKO']:<12} "
            f"{TOKO['nama_toko']:<22} "
            f"{TOKO['kategori']:<22} "
            f"{TOKO['kota']:<12} "
            f"{TOKO['tanggal_bergabung']:<20} "
            f"{TOKO['status']:<15}"
        )

def baca_data_TOKO():
    """Menu untuk melihat dan mencari data TOKO."""
    while True:
        print("\n" + "=" * 40)
        print("MENU BACA DATA TOKO".center(40))
        print("=" * 40)
        print("1. Tampilkan seluruh data")
        print("2. Cari data TOKO berdasarkan ID atau nama")
        print("3. Filter data berdasarkan kategori, kota, atau status")
        print("4. Kembali ke menu utama")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            if daftar_TOKO:
                tampilkan_data_TOKO()
            else:
                print("Belum ada data TOKO.")

        elif pilihan == "2":
            if daftar_TOKO:
                cari_data_TOKO()
            else:
                print("Belum ada data TOKO.")

        elif pilihan == "3":
            filter_data_TOKO()

        elif pilihan == "4":
            break

        else:
            print("Pilihan tidak valid. Silakan coba kembali.")

def cari_data_TOKO():
    """Mencari TOKO berdasarkan ID atau Nama Toko."""
    kata_kunci = input("Masukkan ID atau Nama Toko: ").lower().strip()
    ditemukan = False

    for TOKO in daftar_TOKO:
        if (
            kata_kunci in TOKO["id_TOKO"].lower()
            or kata_kunci in TOKO["nama_toko"].lower()
        ):
            print("\n" + "-" * 40)
            print("DATA TOKO".center(40))
            print("-" * 40)
            for kunci, nilai in TOKO.items():
                print(f"{kunci:<22}: {nilai}")
            ditemukan = True

    if not ditemukan:
        print("Data TOKO tidak ditemukan.")


def filter_data_TOKO():
    """Menyaring data TOKO berdasarkan kategori, kota, atau status."""
    if not daftar_TOKO:
        print("Belum ada data TOKO.")
        return

    while True:
        print("\n" + "=" * 40)
        print("FILTER DATA TOKO".center(40))
        print("=" * 40)
        print("1. Filter berdasarkan kategori")
        print("2. Filter berdasarkan kota")
        print("3. Filter berdasarkan status")
        print("4. Kembali")

        pilihan_filter = input("Pilih jenis filter: ").strip()

        if pilihan_filter == "1":
            kolom = "kategori"
            label = "kategori"
        elif pilihan_filter == "2":
            kolom = "kota"
            label = "kota"
        elif pilihan_filter == "3":
            kolom = "status"
            label = "status"
        elif pilihan_filter == "4":
            break
        else:
            print("Pilihan filter tidak valid.")
            continue

        nilai_tersedia = sorted({
            TOKO[kolom] for TOKO in daftar_TOKO
        })

        print(f"\nDaftar {label} yang tersedia:")
        for nilai in nilai_tersedia:
            print(f"- {nilai}")

        kata_kunci = input(
            f"Masukkan {label} yang ingin difilter: "
        ).strip().lower()

        hasil_filter = [
            TOKO for TOKO in daftar_TOKO
            if kata_kunci in TOKO[kolom].lower()
        ]

        print(f"\\nDitemukan {len(hasil_filter)} TOKO.")
        tampilkan_data_TOKO(hasil_filter)


def tambah_data_TOKO():
    """Menambahkan data TOKO baru."""
    if daftar_TOKO:
        id_terakhir = daftar_TOKO[-1]["id_TOKO"]
    else:
        id_terakhir = "Belum tersedia"

    id_baru = input(
        f"Masukkan ID TOKO baru (ID terakhir: {id_terakhir}): "
    ).upper().strip()

    if not id_baru:
        print("ID TOKO tidak boleh kosong.")
        return

    for TOKO in daftar_TOKO:
        if id_baru == TOKO["id_TOKO"]:
            print("ID TOKO sudah digunakan.")
            return

    TOKO_baru = {
        "id_TOKO": id_baru,
        "nama_toko": input("Masukkan Nama Toko: ").strip(),
        "kategori": input("Masukkan kategori TOKO: ").strip(),
        "kota": input("Masukkan kota TOKO: ").strip(),
        "tanggal_bergabung": input(
            "Masukkan tanggal bergabung (TTTT-BB-HH): "
        ).strip(),
        "status": "Aktif"
    }

    konfirmasi = input("Simpan data ini? (ya/tidak): ").lower().strip()

    if konfirmasi == "ya":
        daftar_TOKO.append(TOKO_baru)
        print("Data TOKO berhasil ditambahkan.")
    else:
        print("Penambahan data dibatalkan.")


def ubah_data_TOKO():
    """Mengubah salah satu informasi TOKO berdasarkan ID."""
    while True:
        print("\n" + "=" * 40)
        print("MENU UBAH DATA TOKO".center(40))
        print("=" * 40)
        print("1. Ubah data TOKO")
        print("2. Kembali ke menu utama")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            id_dicari = input("Masukkan ID TOKO: ").upper().strip()
            data_terpilih = None

            for TOKO in daftar_TOKO:
                if id_dicari == TOKO["id_TOKO"]:
                    data_terpilih = TOKO
                    break

            if data_terpilih is None:
                print("Data TOKO tidak ditemukan.")
                continue

            print("\nDATA TOKO")
            print("-" * 40)
            for kunci, nilai in data_terpilih.items():
                print(f"{kunci:<22}: {nilai}")

            konfirmasi = input(
                "Apakah Anda ingin melanjutkan perubahan? (ya/tidak): "
            ).lower().strip()

            if konfirmasi != "ya":
                print("Perubahan dibatalkan.")
                continue

            kolom_diizinkan = [
                "nama_toko",
                "kategori",
                "kota",
                "tanggal_bergabung",
                "status"
            ]

            print("\nKolom yang dapat diubah:")
            print(", ".join(kolom_diizinkan))
            nama_kolom = input("Masukkan nama kolom: ").lower().strip()

            if nama_kolom not in kolom_diizinkan:
                print("Nama kolom tidak valid.")
                continue

            nilai_baru = input("Masukkan nilai baru: ").strip()
            konfirmasi_simpan = input(
                "Simpan perubahan? (ya/tidak): "
            ).lower().strip()

            if konfirmasi_simpan == "ya":
                data_terpilih[nama_kolom] = nilai_baru
                print("Data TOKO berhasil diperbarui.")
            else:
                print("Perubahan dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan tidak valid. Silakan coba kembali.")


def hapus_data_TOKO():
    """Menghapus data TOKO berdasarkan ID."""
    while True:
        print("\n" + "=" * 40)
        print("MENU HAPUS DATA TOKO".center(40))
        print("=" * 40)
        print("1. Hapus data TOKO")
        print("2. Kembali ke menu utama")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            id_dicari = input("Masukkan ID TOKO: ").upper().strip()
            data_terpilih = None

            for TOKO in daftar_TOKO:
                if id_dicari == TOKO["id_TOKO"]:
                    data_terpilih = TOKO
                    break

            if data_terpilih is None:
                print("Data TOKO tidak ditemukan.")
                continue

            print("\nDATA TOKO")
            print("-" * 40)
            for kunci, nilai in data_terpilih.items():
                print(f"{kunci:<22}: {nilai}")

            konfirmasi = input(
                "Apakah Anda yakin ingin menghapus data ini? (ya/tidak): "
            ).lower().strip()

            if konfirmasi == "ya":
                daftar_TOKO.remove(data_terpilih)
                print("Data TOKO berhasil dihapus.")
            else:
                print("Penghapusan data dibatalkan.")

        elif pilihan == "2":
            break

        else:
            print("Pilihan tidak valid. Silakan coba kembali.")


# ============================================================
# PENGATURAN AKUN ADMINISTRATOR
# ============================================================

# Akun contoh untuk keperluan pembelajaran.
# Silakan ganti nama pengguna dan kata sandi sesuai kebutuhan.
AKUN_ADMIN = {
    "nama_pengguna": "admin",
    "kata_sandi": "admin123"
}


def login_admin():
    """Memeriksa nama pengguna dan kata sandi administrator."""
    print("\n" + "=" * 40)
    print("LOGIN ADMINISTRATOR".center(40))
    print("=" * 40)

    nama_pengguna = input("Nama pengguna: ").strip()
    kata_sandi = getpass("Kata sandi: ")

    if (
        nama_pengguna == AKUN_ADMIN["nama_pengguna"]
        and kata_sandi == AKUN_ADMIN["kata_sandi"]
    ):
        print("\nLogin berhasil. Selamat datang, Administrator.")
        return True

    print("\nNama pengguna atau kata sandi salah.")
    return False


def menu_admin():
    """Menu khusus administrator setelah login berhasil."""
    while True:
        print("\n" + "=" * 48)
        print("MENU ADMINISTRATOR".center(48))
        print("=" * 48)
        print("1. Menampilkan dan mencari data TOKO")
        print("2. Menambahkan data TOKO")
        print("3. Mengubah data TOKO")
        print("4. Menghapus data TOKO")
        print("5. Keluar dari akun administrator")
        print("=" * 48)

        pilihan = input("Masukkan nomor menu: ").strip()

        if pilihan == "1":
            baca_data_TOKO()
        elif pilihan == "2":
            tambah_data_TOKO()
        elif pilihan == "3":
            ubah_data_TOKO()
        elif pilihan == "4":
            hapus_data_TOKO()
        elif pilihan == "5":
            print("Anda telah keluar dari akun administrator.")
            break
        else:
            print("Pilihan tidak valid. Silakan masukkan angka 1 sampai 5.")


# ============================================================
# MENU UTAMA
# ============================================================

while True:
    print("\n" + "=" * 48)
    print("APLIKASI PENGELOLAAN DATA TOKO".center(48))
    print("=" * 48)
    print("1. Menampilkan data TOKO")
    print("2. Login administrator")
    print("3. Keluar dari aplikasi")
    print("=" * 48)

    pilihan = input("Masukkan nomor menu: ").strip()

    if pilihan == "1":
        # Pengguna umum hanya dapat melihat dan mencari data.
        baca_data_TOKO()

    elif pilihan == "2":
        if login_admin():
            menu_admin()

    elif pilihan == "3":
        print("Terima kasih telah menggunakan aplikasi.")
        break

    else:
        print("Pilihan tidak valid. Silakan masukkan angka 1 sampai 3.")
