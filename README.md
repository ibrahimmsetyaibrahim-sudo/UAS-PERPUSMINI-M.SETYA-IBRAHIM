# UAS-PERPUSMINI-M.SETYA-IBRAHIM
# Aplikasi Perpustakaan Mini (CarisBook)

Projek Asesmen Sumatif Akhir Semester (ASAS) Ganjil  
**Konsentrasi Keahlian:** Rekayasa Perangkat Lunak (Fase E PPLG)  
**Mata Pelajaran:** Koding dan Kecerdasan Artifisial (KKA), Pemrograman Berorientasi Objek (PBO), Pengembangan Perangkat Lunak (PPL), dan Pemrograman Dasar[cite: 1, 2].

---

## 1. Deskripsi Aplikasi
**CarisBook (Aplikasi Perpustakaan Mini)** adalah aplikasi berbasis console/terminal yang dirancang untuk membantu pengelolaan data buku serta proses peminjaman dan pengembalian buku di perpustakaan secara sistematis[cite: 3, 17].

### Fitur Utama:
1. **Tambah Data Buku:** Menambahkan judul buku dan nama penulis baru dengan status awal otomatis **Tersedia**[cite: 3].
2. **Tampilkan Data Buku:** Menampilkan seluruh daftar buku beserta penulis dan status ketersediaannya (*Tersedia* atau *Dipinjam*)[cite: 3, 4].
3. **Ubah Data Buku:** Memperbarui judul atau nama penulis buku yang sudah terdaftar tanpa mengubah status peminjaman secara langsung[cite: 3].
4. **Hapus Data Buku:** Menghapus data buku dari daftar (hanya berlaku untuk buku yang berstatus *Tersedia*)[cite: 3, 4].
5. **Peminjaman Buku:** Mengubah status buku dari *Tersedia* menjadi *Dipinjam*[cite: 3].
6. **Pengembalian Buku:** Mengubah status buku dari *Dipinjam* kembali menjadi *Tersedia*[cite: 3].

---

## 2. Perancangan Sistem (Algoritma, Pseudocode, Flowchart & Use Case)

### A. Algoritma

![Ringkasan Algoritma Aplikasi Perpustakaan Mini](Code_Generated_Image%20(1).jfif)


### B. Pseudocode

#### Dokumentasi Gambar Pseudocode
| Halaman 1 | Halaman 2 | Halaman 3 |
| :---: | :---: | :---: |
| ![Pseudocode Halaman 1](Code_Generated_Image%20(2).jfif) | ![Pseudocode Halaman 2](Code_Generated_Image%20(3).jfif) | ![Pseudocode Halaman 3](Code_Generated_Image%20(4).jfif) |

#### Kode Pseudocode Lengkap
```text
PROGRAM Perpustakaan_Mini

DEKLARASI:
    judul_buku   : ARRAY OF STRING
    penulis_buku : ARRAY OF STRING
    status_buku  : ARRAY OF STRING
    pilih        : STRING
    cari         : STRING
    judul        : STRING
    penulis      : STRING
    judul_baru   : STRING
    penulis_baru : STRING
    index, i     : INTEGER

// 1. Fungsi Pencarian
FUNGSI cari_buku(kata_kunci: STRING): INTEGER
    FOR i <- 0 TO panjang(judul_buku) - 1 DO
        IF kata_kunci == STRING(i + 1) OR kata_kunci == judul_buku[i] THEN
            RETURN i
        END IF
    END FOR
    RETURN -1
END FUNGSI

// 2. Prosedur Fitur Data Buku
PROSEDUR tambah_buku()
    IF panjang(judul_buku) >= 10 THEN
        OUTPUT "Maaf, kapasitas buku sudah penuh (maksimal 10)."
        RETURN
    END IF
    INPUT judul
    INPUT penulis
    TAMBAH judul KE judul_buku
    TAMBAH penulis KE penulis_buku
    TAMBAH "Tersedia" KE status_buku
    OUTPUT "Buku berhasil ditambahkan!"
END PROSEDUR

PROSEDUR tampilkan_buku()
    IF panjang(judul_buku) == 0 THEN
        OUTPUT "Belum ada data buku."
        RETURN
    END IF
    FOR i <- 0 TO panjang(judul_buku) - 1 DO
        OUTPUT (i + 1), judul_buku[i], penulis_buku[i], status_buku[i]
    END FOR
END PROSEDUR

PROSEDUR ubah_buku()
    PANGGIL tampilkan_buku()
    IF panjang(judul_buku) == 0 THEN
        RETURN
    END IF
    INPUT cari
    index <- cari_buku(cari)
    IF index == -1 THEN
        OUTPUT "Buku tidak ditemukan!"
        RETURN
    END IF
    INPUT judul_baru
    INPUT penulis_baru
    judul_buku[index] <- judul_baru
    penulis_buku[index] <- penulis_baru
    OUTPUT "Data buku berhasil diubah!"
END PROSEDUR

PROSEDUR hapus_buku()
    PANGGIL tampilkan_buku()
    IF panjang(judul_buku) == 0 THEN
        RETURN
    END IF
    INPUT cari
    index <- cari_buku(cari)
    IF index == -1 THEN
        OUTPUT "Buku tidak ditemukan!"
        RETURN
    END IF
    IF status_buku[index] == "Dipinjam" THEN
        OUTPUT "Buku sedang dipinjam dan tidak dapat dihapus!"
    ELSE
        HAPUS elemen ke-index DARI judul_buku, penulis_buku, status_buku
        OUTPUT "Data buku berhasil dihapus!"
    END IF
END PROSEDUR

// 3. Prosedur Peminjaman, Pengembalian, dan Program Utama
PROSEDUR pinjam_buku()
    PANGGIL tampilkan_buku()
    IF panjang(judul_buku) == 0 THEN
        RETURN
    END IF
    INPUT cari
    index <- cari_buku(cari)
    IF index == -1 THEN
        OUTPUT "Buku tidak ditemukan!"
        RETURN
    END IF
    IF status_buku[index] == "Dipinjam" THEN
        OUTPUT "Maaf, buku ini sedang dipinjam!"
    ELSE
        status_buku[index] <- "Dipinjam"
        OUTPUT "Berhasil meminjam buku!"
    END IF
END PROSEDUR

PROSEDUR kembalikan_buku()
    PANGGIL tampilkan_buku()
    IF panjang(judul_buku) == 0 THEN
        RETURN
    END IF
    INPUT cari
    index <- cari_buku(cari)
    IF index == -1 THEN
        OUTPUT "Buku tidak ditemukan!"
        RETURN
    END IF
    IF status_buku[index] == "Tersedia" THEN
        OUTPUT "Buku ini tidak sedang dipinjam!"
    ELSE
        status_buku[index] <- "Tersedia"
        OUTPUT "Buku berhasil dikembalikan!"
    END IF
END PROSEDUR

ALGORITMA UTAMA:
WHILE TRUE DO
    OUTPUT "=== MENU PERPUSTAKAAN MINI ==="
    OUTPUT "1. Tambah Data Buku"
    OUTPUT "2. Tampilkan Data Buku"
    OUTPUT "3. Ubah Data Buku"
    OUTPUT "4. Hapus Data Buku"
    OUTPUT "5. Peminjaman Buku"
    OUTPUT "6. Pengembalian Buku"
    OUTPUT "0. Keluar"
    INPUT pilih

    IF pilih == "1" THEN
        PANGGIL tambah_buku()
    ELSE IF pilih == "2" THEN
        PANGGIL tampilkan_buku()
    ELSE IF pilih == "3" THEN
        PANGGIL ubah_buku()
    ELSE IF pilih == "4" THEN
        PANGGIL hapus_buku()
    ELSE IF pilih == "5" THEN
        PANGGIL pinjam_buku()
    ELSE IF pilih == "6" THEN
        PANGGIL kembalikan_buku()
    ELSE IF pilih == "0" THEN
        OUTPUT "Terima kasih telah menggunakan aplikasi."
        BREAK
    ELSE
        OUTPUT "Pilihan tidak valid!"
    END IF
END WHILE
### C. Flowchart Sistem
Berikut adalah alur kerja sistem perpustakaan digital dari mulai hingga selesai[cite: 10]:

![Flowchart Sistem Perpustakaan Digital](use.case.perpus.mini.drawio.png)

## Use Case Diagram

Diagram berikut menggambarkan interaksi antara aktor (**Anggota** dan **Staf Perpustakaan**) dengan seluruh fitur utama di dalam **Sistem Perpustakaan Sederhana**:

![Use Case Diagram Sistem Perpustakaan](usecaseperpusmini.png)
### Penjelasan Aktor & Use Case:
1. **Anggota**
   * **Login/Masuk:** Akses masuk ke dalam sistem yang mencakup (`<<include>>`) fitur mencari buku, meminjam buku, dan mengembalikan buku.
   * **Mencari Buku:** Fitur pencarian koleksi buku dengan perluasan (`<<extend>>`) untuk melihat detail buku maupun langsung meminjam buku.
   * **Meminjam Buku & Mengembalikan Buku:** Proses transaksi peminjaman dan pengembalian buku oleh anggota.
2. **Staf Perpustakaan**
   * **Login/Admin:** Akses masuk khusus administrator yang mencakup (`<<include>>`) pengelolaan anggota, pengelolaan data buku, pemrosesan peminjaman, pemrosesan pengembalian, serta pembuatan laporan[cite: 19].
---

## 3. Rancangan UI (Mockup - CarisBook)
Berikut adalah rancangan antarmuka pengguna (UI) untuk setiap menu utama pada aplikasi **CarisBook**[cite: 12, 13, 14, 15, 16, 17]:

1. **Halaman Utama (Menu Dashboard)**  
   Menampilkan ringkasan total buku, buku tersedia, buku dipinjam, serta daftar aktivitas terbaru[cite: 17].  
   ![UI Menu Utama](ui-menu-png.png)

2. **Tambah Data Buku**  
   Formulir untuk menginput judul buku dan nama penulis baru[cite: 16].  
   ![UI Tambah Data Buku](UI-TAMBAH%20DATA%20BKU-PNG.png)

3. **Tampilkan Data Buku**  
   Menampilkan daftar seluruh buku dalam bentuk tabel beserta indikator statusnya[cite: 15].  
   ![UI Tampilkan Data Buku](UI-DATA%20DATA%20BUKU.png)

4. **Ubah Data Buku**  
   Halaman untuk memilih buku dan memperbarui informasi judul maupun penulis[cite: 14].  
   ![UI Ubah Data Buku](UI-UBAH%20DATA%20BUKU-PNG.png)

5. **Hapus Data Buku**  
   Halaman konfirmasi untuk menghapus data buku yang berstatus tersedia[cite: 13].  
   ![UI Hapus Data Buku](UI-HAPUS%20DATA%20BUKU.png)

6. **Peminjaman & Pengembalian Buku**  
   Halaman khusus untuk memproses peminjaman buku (*Tersedia*) dan pengembalian buku (*Dipinjam*)[cite: 12].  
   ![UI Peminjaman dan Pengembalian Buku](UI-PINJAM%20&%20KEMBALIKAN%20BUKU.png)

---

## 4. Cara Menjalankan Aplikasi
*(Akan disesuaikan setelah file source code dikirimkan, contoh untuk Python/Java/C)*[cite: 4]:

1. Pastikan compiler/interpreter sudah terpasang di perangkat Anda.
2. Clone repository ini:
   ```bash
   git clone [URL-REPOSITORY-GITHUB-ANDA]
