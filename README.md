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
*(Akan diisi dengan minimal 10 langkah logis dan sistematis aplikasi)*[cite: 5, 7]

### B. Pseudocode
*(Akan diisi dengan rancangan pseudocode lengkap menggunakan struktur INPUT, OUTPUT, percabangan IF-ELSE, dan perulangan)*[cite: 7]

### C. Flowchart Sistem
Berikut adalah alur kerja sistem perpustakaan digital dari mulai hingga selesai[cite: 10]:

![Flowchart Sistem Perpustakaan Digital](use.case.perpus.mini.drawio.png)

## Use Case Diagram

Diagram berikut menggambarkan interaksi antara aktor (**Anggota** dan **Staf Perpustakaan**) dengan seluruh fitur utama di dalam **Sistem Perpustakaan Sederhana**:

![Use Case Diagram Sistem Perpustakaan](Diagram%20Tanpa%20Judul-Salinan%20dari%20Halaman-1.drawio_2.jpg)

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
