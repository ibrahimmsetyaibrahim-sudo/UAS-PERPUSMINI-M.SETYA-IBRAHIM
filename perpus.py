judul_buku = []
penulis_buku = []
status_buku = []
jumlah_buku = 0


def tambah_buku():
    global judul_buku, penulis_buku, status_buku, jumlah_buku
    print("")
    print("--- tambah buku ---")
    if jumlah_buku >= 10:
        print("maaf, kapasitas buku sudah penuh (maksimal 10).")
        return

    judul = input("judul buku   : ")
    penulis = input("nama penulis : ")

    judul_buku = judul_buku + [judul]
    penulis_buku = penulis_buku + [penulis]
    status_buku = status_buku + ["tersedia"]
    jumlah_buku = jumlah_buku + 1
    print("buku berhasil ditambahkan!")


def tampilkan_buku():
    print("")
    print("--- daftar buku ---")
    if jumlah_buku == 0:
        print("belum ada data buku.")
        return

    for i in range(jumlah_buku):
        print(i + 1, ".", judul_buku[i], "-", penulis_buku[i], "- status:", status_buku[i])


def ubah_buku():
    print("")
    print("--- ubah data buku ---")
    tampilkan_buku()
    if jumlah_buku == 0:
        return

    cari = input("masukkan nomor atau judul buku yang mau diubah: ")
    ketemu = "tidak"

    for i in range(jumlah_buku):
        nomor = str(i + 1)
        if cari == nomor or cari == judul_buku[i]:
            ketemu = "ya"
            judul_baru = input("masukkan judul baru   : ")
            penulis_baru = input("masukkan penulis baru : ")
            judul_buku[i] = judul_baru
            penulis_buku[i] = penulis_baru
            print("data buku berhasil diubah!")
            return

    if ketemu == "tidak":
        print("buku tidak ditemukan!")


def hapus_buku():
    global jumlah_buku
    print("")
    print("--- hapus buku ---")
    tampilkan_buku()
    if jumlah_buku == 0:
        return

    cari = input("masukkan nomor atau judul buku yang mau dihapus: ")
    ketemu = "tidak"

    for i in range(jumlah_buku):
        nomor = str(i + 1)
        if cari == nomor or cari == judul_buku[i]:
            ketemu = "ya"
            if status_buku[i] == "dipinjam":
                print("buku sedang dipinjam, tidak boleh dihapus!")
                return
            judul_buku.pop(i)
            penulis_buku.pop(i)
            status_buku.pop(i)
            jumlah_buku = jumlah_buku - 1
            print("buku berhasil dihapus!")
            return

    if ketemu == "tidak":
        print("buku tidak ditemukan!")


def pinjam_buku():
    print("")
    print("--- pinjam buku ---")
    tampilkan_buku()
    if jumlah_buku == 0:
        return

    cari = input("masukkan nomor atau judul buku yang mau dipinjam: ")
    ketemu = "tidak"

    for i in range(jumlah_buku):
        nomor = str(i + 1)
        if cari == nomor or cari == judul_buku[i]:
            ketemu = "ya"
            if status_buku[i] == "dipinjam":
                print("maaf, buku ini sedang dipinjam!")
                return
            if status_buku[i] == "tersedia":
                status_buku[i] = "dipinjam"
                print("berhasil meminjam buku!")
                return

    if ketemu == "tidak":
        print("buku tidak ditemukan!")


def kembalikan_buku():
    print("")
    print("--- kembalikan buku ---")
    tampilkan_buku()
    if jumlah_buku == 0:
        return

    cari = input("masukkan nomor atau judul buku yang mau dikembalikan: ")
    ketemu = "tidak"

    for i in range(jumlah_buku):
        nomor = str(i + 1)
        if cari == nomor or cari == judul_buku[i]:
            ketemu = "ya"
            if status_buku[i] == "tersedia":
                print("buku ini tidak sedang dipinjam!")
                return
            if status_buku[i] == "dipinjam":
                status_buku[i] = "tersedia"
                print("buku berhasil dikembalikan!")
                return

    if ketemu == "tidak":
        print("buku tidak ditemukan!")


jalan = "ya"
while jalan == "ya":
    print("")
    print("=== menu perpustakaan mini ===")
    print("1. tambah data buku")
    print("2. tampilkan data buku")
    print("3. ubah data buku")
    print("4. hapus data buku")
    print("5. peminjaman buku")
    print("6. pengembalian buku")
    print("0. keluar")

    pilih = input("pilih menu (0-6): ")

    if pilih == "1":
        tambah_buku()
    if pilih == "2":
        tampilkan_buku()
    if pilih == "3":
        ubah_buku()
    if pilih == "4":
        hapus_buku()
    if pilih == "5":
        pinjam_buku()
    if pilih == "6":
        kembalikan_buku()
    if pilih == "0":
        print("terima kasih, program selesai.")
        jalan = "tidak"
    if pilih != "0" and pilih != "1" and pilih != "2" and pilih != "3" and pilih != "4" and pilih != "5" and pilih != "6":
        print("pilihan salah, silakan coba lagi.")