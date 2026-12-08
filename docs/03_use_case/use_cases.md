# Identifikasi Use Case MyList.CLI

Berdasarkan spesifikasi kebutuhan fungsional MyList.CLI, identifikasi use case dilakukan untuk menentukan interaksi antara pengguna dan aplikasi dalam mengelola tugas melalui terminal.

## 1. Identifikasi Aktor

| Aktor | Deskripsi |
|---|---|
| Pengguna (*User*) | Mahasiswa yang berinteraksi langsung dengan aplikasi MyList.CLI untuk mengelola tugas, mulai dari menambahkan, melihat, mengubah, menandai selesai, menghapus, mencari, hingga memfilter tugas. |

MyList.CLI memiliki satu aktor utama, yaitu pengguna. Seluruh interaksi dilakukan melalui Command Line Interface (CLI).

## 2. Identifikasi Use Case

Berdasarkan kebutuhan fungsional FR1–FR9, terdapat tujuh use case utama yang melibatkan interaksi langsung dengan pengguna.

| ID | Use Case | Deskripsi |
|---|---|---|
| UC-01 | Menambahkan Tugas | Pengguna menambahkan tugas baru dengan mengisi judul, prioritas, dan tenggat waktu. Sistem menetapkan status awal dan mencatat waktu pembuatan tugas secara otomatis. |
| UC-02 | Melihat Daftar Tugas | Pengguna melihat seluruh tugas beserta nomor tugas, judul, status, prioritas, dan tenggat waktu. |
| UC-03 | Mengedit Tugas | Pengguna mengubah judul, prioritas, atau tenggat waktu tugas berdasarkan nomor tugas. |
| UC-04 | Menandai Tugas Selesai | Pengguna mengubah status tugas menjadi selesai berdasarkan nomor tugas. |
| UC-05 | Menghapus Tugas | Pengguna menghapus tugas berdasarkan nomor tugas. |
| UC-06 | Mencari Tugas | Pengguna mencari tugas berdasarkan kata kunci pada judul. |
| UC-07 | Memfilter Tugas | Pengguna menyaring daftar tugas berdasarkan status, prioritas, atau kombinasi keduanya. |

## 3. Pemetaan Use Case terhadap Kebutuhan Fungsional

Setiap use case dipetakan dengan kebutuhan fungsional yang menjadi dasar pelaksanaannya.

| Use Case | Kebutuhan Fungsional | Keterangan |
|---|---|---|
| UC-01 — Menambahkan Tugas | FR1, FR8, FR9 | Menambahkan tugas sekaligus menetapkan waktu pembuatan secara otomatis. |
| UC-02 — Melihat Daftar Tugas | FR2 | Menampilkan seluruh informasi tugas. |
| UC-03 — Mengedit Tugas | FR3, FR8 | Mengubah informasi tugas yang telah tersimpan. |
| UC-04 — Menandai Tugas Selesai | FR4, FR8 | Mengubah status penyelesaian tugas. |
| UC-05 — Menghapus Tugas | FR5, FR8 | Menghapus tugas berdasarkan nomor tugas. |
| UC-06 — Mencari Tugas | FR6 | Mencari tugas berdasarkan kata kunci judul. |
| UC-07 — Memfilter Tugas | FR7 | Menyaring tugas berdasarkan status dan prioritas. |

## 4. Identifikasi Proses Pendukung Sistem

Selain interaksi langsung dengan pengguna, terdapat kebutuhan fungsional yang mendukung operasional aplikasi.

| ID | Proses | Kebutuhan Fungsional | Keterangan |
|---|---|---|---|
| SP-01 | Penyimpanan dan Pemuatan Data | FR8 | Sistem menyimpan perubahan data tugas ke file JSON lokal dan memuat data tersebut ketika aplikasi dijalankan. |

Proses penyimpanan dan pemuatan data merupakan proses internal sistem yang mendukung seluruh use case pengelolaan tugas, bukan interaksi mandiri yang dimulai oleh pengguna.

### Alur SP-01 — Penyimpanan dan Pemuatan Data

**Main Flow:**
1. Saat aplikasi dijalankan, sistem memuat data tugas dari file JSON.
2. Setiap kali tugas ditambah, diedit, ditandai selesai, atau dihapus, sistem menyimpan perubahan ke file JSON secara otomatis.

**Alternative / Exception Flow:**
- A1. Jika file JSON belum ada, sistem membuat file kosong.
- A2. Jika file JSON rusak atau tidak dapat dibaca, sistem menampilkan peringatan, tidak menimpa file lama, dan menolak setiap perubahan data (tambah, edit, tandai selesai, dan hapus) sampai file diperbaiki.

## 5. Hasil Identifikasi

Berdasarkan hasil identifikasi, aplikasi MyList.CLI memiliki:

- **1 aktor utama:** Pengguna (*User*).
- **7 use case utama:** Menambahkan tugas, melihat daftar tugas, mengedit tugas, menandai tugas selesai, menghapus tugas, mencari tugas, dan memfilter tugas.
- **1 proses pendukung sistem:** Penyimpanan dan pemuatan data menggunakan JSON.
- **9 kebutuhan fungsional:** FR1–FR9 telah dipertimbangkan dalam identifikasi use case dan proses pendukung.

Hasil identifikasi ini menjadi dasar pembuatan Use Case Diagram dan penyusunan deskripsi setiap use case pada bagian 6.

## 6. Deskripsi Setiap Use Case

### UC-01 — Menambahkan Tugas

| Informasi | Deskripsi |
|---|---|
| Aktor | Pengguna (*User*) |
| Kebutuhan Fungsional | FR1, FR8, FR9 |
| Tujuan | Menambahkan tugas baru ke dalam daftar tugas. |
| Precondition | Aplikasi telah dijalankan dan siap menerima perintah pengguna. |
| Postcondition | Tugas berhasil ditambahkan dan disimpan ke file JSON dengan status awal `belum selesai` serta atribut `created_at` terisi secara otomatis. |

**Main Flow:**
1. Pengguna memilih perintah untuk menambahkan tugas.
2. Sistem meminta pengguna memasukkan judul tugas.
3. Pengguna memasukkan judul tugas.
4. Sistem meminta pengguna menentukan prioritas tugas.
5. Pengguna memilih prioritas (`rendah`, `sedang`, atau `tinggi`).
6. Sistem meminta pengguna memasukkan tenggat waktu.
7. Pengguna memasukkan tenggat waktu dengan format `YYYY-MM-DD`.
8. Sistem memvalidasi seluruh input.
9. Sistem menetapkan status tugas menjadi `belum selesai` dan mencatat waktu pembuatan pada atribut `created_at` dengan format `YYYY-MM-DD HH:MM:SS`.
10. Sistem menyimpan tugas ke file JSON.
11. Sistem menampilkan pesan bahwa tugas berhasil ditambahkan.

**Alternative / Exception Flow:**
- A1. Jika judul kosong, sistem menampilkan pesan kesalahan dan tugas tidak disimpan.
- A2. Jika prioritas tidak sesuai dengan pilihan yang tersedia, sistem menampilkan pesan kesalahan dan tugas tidak disimpan.
- A3. Jika format atau nilai tanggal tidak valid, sistem menampilkan pesan kesalahan dan tugas tidak disimpan.
- A4. Jika penyimpanan gagal, sistem menampilkan pesan bahwa tugas gagal disimpan dan data sebelumnya tetap dipertahankan.

### UC-02 — Melihat Daftar Tugas

| Informasi | Deskripsi |
|---|---|
| Aktor | Pengguna (*User*) |
| Kebutuhan Fungsional | FR2 |
| Tujuan | Menampilkan seluruh tugas yang tersimpan dalam aplikasi. |
| Precondition | Aplikasi telah dijalankan. |
| Postcondition | Daftar tugas ditampilkan kepada pengguna atau sistem menampilkan informasi bahwa daftar masih kosong. |

**Main Flow:**
1. Pengguna memilih perintah untuk melihat daftar tugas.
2. Sistem mengambil data tugas yang telah dimuat.
3. Sistem menampilkan seluruh tugas dalam bentuk tabel di terminal.
4. Setiap tugas ditampilkan dengan nomor tugas, judul, status, prioritas, dan tenggat waktu.

**Alternative / Exception Flow:**
- A1. Jika belum ada tugas yang tersimpan, sistem menampilkan pesan bahwa daftar tugas masih kosong.

### UC-03 — Mengedit Tugas

| Informasi | Deskripsi |
|---|---|
| Aktor | Pengguna (*User*) |
| Kebutuhan Fungsional | FR3, FR8 |
| Tujuan | Mengubah informasi tugas yang sudah tersimpan. |
| Precondition | Aplikasi telah dijalankan dan terdapat tugas yang tersimpan. |
| Postcondition | Informasi tugas berhasil diperbarui dan perubahan disimpan ke file JSON. |

**Main Flow:**
1. Pengguna memilih perintah untuk mengedit tugas.
2. Sistem meminta pengguna memasukkan nomor tugas.
3. Pengguna memasukkan nomor tugas yang ingin diubah.
4. Sistem mencari tugas berdasarkan nomor yang dimasukkan.
5. Sistem menampilkan informasi tugas yang dipilih.
6. Sistem meminta pengguna menentukan informasi yang ingin diubah, yaitu judul, prioritas, atau tenggat waktu.
7. Pengguna memasukkan nilai baru.
8. Sistem memvalidasi nilai yang dimasukkan.
9. Sistem memperbarui informasi tugas.
10. Sistem menyimpan perubahan ke file JSON.
11. Sistem menampilkan pesan bahwa tugas berhasil diperbarui.

**Alternative / Exception Flow:**
- A1. Jika nomor tugas tidak valid atau tidak ditemukan, sistem menampilkan pesan kesalahan yang jelas tanpa menghentikan aplikasi.
- A2. Jika tidak ada informasi yang diubah, sistem menampilkan pesan bahwa tidak ada perubahan yang dilakukan.
- A3. Jika judul baru kosong, sistem menampilkan pesan kesalahan dan tidak menerapkan perubahan.
- A4. Jika prioritas baru tidak valid, sistem menampilkan pesan kesalahan dan tidak menerapkan perubahan.
- A5. Jika format atau nilai tenggat waktu baru tidak valid, sistem menampilkan pesan kesalahan dan tidak menerapkan perubahan.
- A6. Jika penyimpanan gagal, sistem menampilkan pesan bahwa perubahan gagal disimpan dan mempertahankan data sebelumnya.

### UC-04 — Menandai Tugas Selesai

| Informasi | Deskripsi |
|---|---|
| Aktor | Pengguna (*User*) |
| Kebutuhan Fungsional | FR4, FR8 |
| Tujuan | Mengubah status tugas menjadi selesai. |
| Precondition | Aplikasi telah dijalankan dan terdapat tugas yang tersimpan. |
| Postcondition | Status tugas berhasil diubah menjadi `selesai` dan perubahan disimpan ke file JSON. |

**Main Flow:**
1. Pengguna memilih perintah untuk menandai tugas selesai.
2. Sistem meminta pengguna memasukkan nomor tugas.
3. Pengguna memasukkan nomor tugas yang ingin ditandai selesai.
4. Sistem mencari tugas berdasarkan nomor tersebut.
5. Sistem mengubah status tugas menjadi `selesai`.
6. Sistem menyimpan perubahan ke file JSON.
7. Sistem menampilkan pesan bahwa tugas berhasil ditandai selesai.

**Alternative / Exception Flow:**
- A1. Jika nomor tugas tidak valid atau tidak ditemukan, sistem menampilkan pesan kesalahan yang jelas tanpa menghentikan aplikasi.
- A2. Jika tugas sudah berstatus `selesai`, sistem menampilkan informasi bahwa tugas tersebut telah selesai.
- A3. Jika penyimpanan gagal, sistem menampilkan pesan bahwa perubahan status gagal disimpan dan mempertahankan data sebelumnya.

### UC-05 — Menghapus Tugas

| Informasi | Deskripsi |
|---|---|
| Aktor | Pengguna (*User*) |
| Kebutuhan Fungsional | FR5, FR8 |
| Tujuan | Menghapus tugas yang sudah tersimpan dari daftar tugas. |
| Precondition | Aplikasi telah dijalankan dan terdapat tugas yang tersimpan. |
| Postcondition | Tugas berhasil dihapus dari daftar dan perubahan disimpan ke file JSON. |

**Main Flow:**
1. Pengguna memilih perintah untuk menghapus tugas.
2. Sistem meminta pengguna memasukkan nomor tugas.
3. Pengguna memasukkan nomor tugas yang ingin dihapus.
4. Sistem mencari tugas berdasarkan nomor tersebut.
5. Sistem menghapus tugas dari daftar.
6. Sistem menyusun ulang nomor tugas secara berurutan mulai dari 1.
7. Sistem menyimpan perubahan ke file JSON.
8. Sistem menampilkan pesan bahwa tugas berhasil dihapus.

**Alternative / Exception Flow:**
- A1. Jika nomor tugas tidak valid atau tidak ditemukan, sistem menampilkan pesan kesalahan yang jelas tanpa menghentikan aplikasi.
- A2. Jika penyimpanan gagal, sistem menampilkan pesan bahwa penghapusan gagal disimpan dan mempertahankan data sebelumnya.

### UC-06 — Mencari Tugas

| Informasi | Deskripsi |
|---|---|
| Aktor | Pengguna (*User*) |
| Kebutuhan Fungsional | FR6 |
| Tujuan | Menemukan tugas berdasarkan kata kunci yang terdapat pada judul. |
| Precondition | Aplikasi telah dijalankan. |
| Postcondition | Sistem menampilkan tugas yang sesuai dengan kata kunci atau informasi bahwa tugas tidak ditemukan. |

**Main Flow:**
1. Pengguna memilih perintah untuk mencari tugas.
2. Sistem meminta pengguna memasukkan kata kunci pencarian.
3. Pengguna memasukkan kata kunci.
4. Sistem mencari kata kunci pada seluruh judul tugas tanpa membedakan huruf besar dan kecil serta dapat mencocokkan sebagian kata.
5. Sistem menampilkan daftar tugas yang sesuai dengan kata kunci, dengan nomor tugas yang sama seperti pada daftar lengkap.

**Alternative / Exception Flow:**
- A1. Jika belum ada tugas yang tersimpan, sistem menampilkan pesan bahwa daftar tugas masih kosong.
- A2. Jika tidak ada tugas yang cocok dengan kata kunci, sistem menampilkan pesan bahwa tugas tidak ditemukan.

### UC-07 — Memfilter Tugas

| Informasi | Deskripsi |
|---|---|
| Aktor | Pengguna (*User*) |
| Kebutuhan Fungsional | FR7 |
| Tujuan | Menyaring daftar tugas berdasarkan status dan prioritas. |
| Precondition | Aplikasi telah dijalankan. |
| Postcondition | Sistem menampilkan daftar tugas yang sesuai dengan kriteria filter atau informasi bahwa tidak ada tugas yang cocok. |

**Main Flow:**
1. Pengguna memilih perintah untuk memfilter tugas.
2. Sistem meminta pengguna menentukan kriteria filter.
3. Pengguna memilih filter berdasarkan status (`belum selesai` atau `selesai`), prioritas (`rendah`, `sedang`, atau `tinggi`), atau keduanya.
4. Sistem memvalidasi nilai filter yang dimasukkan.
5. Sistem menyaring daftar tugas berdasarkan kriteria yang dipilih. Jika status dan prioritas dipilih bersamaan, tugas harus memenuhi keduanya.
6. Sistem menampilkan daftar tugas yang sesuai dengan kriteria filter, dengan nomor tugas yang sama seperti pada daftar lengkap.

**Alternative / Exception Flow:**
- A1. Jika status yang dimasukkan tidak valid, sistem menolak nilai filter, menampilkan pesan kesalahan, dan proses berakhir.
- A2. Jika prioritas yang dimasukkan tidak valid, sistem menolak nilai filter, menampilkan pesan kesalahan, dan proses berakhir.
- A3. Jika belum ada tugas yang tersimpan, sistem menampilkan pesan bahwa daftar tugas masih kosong.
- A4. Jika tidak ada tugas yang sesuai dengan kriteria filter, sistem menampilkan pesan bahwa tugas tidak ditemukan.

## 7. Kesimpulan

Berdasarkan identifikasi dan deskripsi use case, MyList.CLI memiliki tujuh use case utama yang menggambarkan interaksi antara pengguna dan aplikasi.

Setiap use case dilengkapi dengan aktor, kebutuhan fungsional terkait, kondisi awal, kondisi akhir, alur utama, serta alur alternatif atau kesalahan. Deskripsi ini menjadi acuan dalam proses perancangan, implementasi aplikasi, dan penyusunan test case pada tahap pengujian.