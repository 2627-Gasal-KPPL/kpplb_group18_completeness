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
| UC-01 — Menambahkan Tugas | FR1, FR9 | Menambahkan tugas sekaligus menetapkan waktu pembuatan secara otomatis. |
| UC-02 — Melihat Daftar Tugas | FR2 | Menampilkan seluruh informasi tugas. |
| UC-03 — Mengedit Tugas | FR3 | Mengubah informasi tugas yang telah tersimpan. |
| UC-04 — Menandai Tugas Selesai | FR4 | Mengubah status penyelesaian tugas. |
| UC-05 — Menghapus Tugas | FR5 | Menghapus tugas berdasarkan nomor tugas. |
| UC-06 — Mencari Tugas | FR6 | Mencari tugas berdasarkan kata kunci judul. |
| UC-07 — Memfilter Tugas | FR7 | Menyaring tugas berdasarkan status dan prioritas. |

## 4. Identifikasi Proses Pendukung Sistem

Selain interaksi langsung dengan pengguna, terdapat kebutuhan fungsional yang mendukung operasional aplikasi.

| ID | Proses | Kebutuhan Fungsional | Keterangan |
|---|---|---|---|
| SP-01 | Penyimpanan dan Pemuatan Data | FR8 | Sistem menyimpan perubahan data tugas ke file JSON lokal dan memuat data tersebut ketika aplikasi dijalankan. |

Proses penyimpanan dan pemuatan data merupakan proses internal sistem yang mendukung seluruh use case pengelolaan tugas, bukan interaksi mandiri yang dimulai oleh pengguna.

## 5. Hasil Identifikasi

Berdasarkan hasil identifikasi, aplikasi MyList.CLI memiliki:

- **1 aktor utama:** Pengguna (*User*).
- **7 use case utama:** Menambahkan tugas, melihat daftar tugas, mengedit tugas, menandai tugas selesai, menghapus tugas, mencari tugas, dan memfilter tugas.
- **1 proses pendukung sistem:** Penyimpanan dan pemuatan data menggunakan JSON.
- **9 kebutuhan fungsional:** FR1–FR9 telah dipertimbangkan dalam identifikasi use case dan proses pendukung.

Hasil identifikasi ini akan digunakan sebagai dasar pembuatan Use Case Diagram dan penyusunan deskripsi setiap use case pada tahap berikutnya.