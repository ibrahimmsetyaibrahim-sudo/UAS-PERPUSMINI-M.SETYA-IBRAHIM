# UAS-PERPUSMINI-M.SETYA-IBRAHIM
# Aplikasi Perpustakaan Mini (CarisBook)
---
## 👤 Identitas Siswa
* **Nama:** M. Setya Ibrahim
* **Nomor Absen:** 20
* **Kelas:** X-PPLG
* **Bahasa Pemrograman:** Python

---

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

## Source Code Program (`perpus.py`)

Berikut adalah kode lengkap aplikasi **Perpustakaan Mini** yang dibuat menggunakan bahasa pemrograman **Python**:

## Cara Menggunakan Fitur & Screenshot Aplikasi Berjalan

Berikut adalah panduan penggunaan setiap fitur beserta tangkapan layar saat program dijalankan di terminal/console:

1. **Menu Utama**  
   Saat aplikasi dijalankan, sistem akan menampilkan pilihan menu utama dari `1` hingga `6`, serta `0` untuk keluar dari program.  
   ![Output Menu Utama](OUTPUT-MENU-UTAMA.jpg.png)

2. **Tambah Data Buku (Menu 1)**  
   Pilih menu `1`, lalu masukkan **Judul Buku** dan **Nama Penulis**. Sistem akan otomatis menambahkan buku ke dalam daftar dengan status awal `tersedia`.  
   ![Output Tambah Buku](OUTPUT-TAMBAH-BUKU.jpg.png)

3. **Tampilkan Data Buku (Menu 2)**  
   Pilih menu `2` untuk melihat seluruh daftar buku yang sudah tersimpan lengkap beserta nomor urut, judul, penulis, dan status terkininya.  
   ![Output Tampilkan Data Buku](OUTPUT-DATA-DATA-BUKU.jpg.png)

4. **Ubah Data Buku (Menu 3)**  
   Pilih menu `3`, masukkan nomor atau judul buku yang ingin diperbarui, lalu ketik **Judul Baru** dan **Penulis Baru** (status buku tetap dipertahankan).  
   ![Output Ubah Data Buku](OUTPUT-UBAH-DATA-BUKU.jpg.png)

5. **Hapus Data Buku (Menu 4)**  
   Pilih menu `4`, lalu masukkan nomor atau judul buku yang ingin dihapus. Buku hanya dapat dihapus jika berstatus `tersedia`.  
   ![Output Hapus Data Buku](OUTPUT-HAPUS-DATA-BUKU.png)

6. **Peminjaman Buku (Menu 5)**  
   Pilih menu `5` dan masukkan nomor atau judul buku yang berstatus `tersedia`. Status buku akan otomatis berubah menjadi `dipinjam`.  
   ![Output Peminjaman Buku](OUTPUT-PEMINJAMAN-BUKU.jpg.png)

7. **Pengembalian Buku (Menu 6)**  
   Pilih menu `6` dan masukkan nomor atau judul buku yang sedang berstatus `dipinjam`. Status buku akan kembali berubah menjadi `tersedia`.  
   ![Output Pengembalian Buku](OUTPUT-PEMNGEMBALIAN-BUKU.jpg.png)
