# Spesifikasi Kebutuhan MyList.CLI

## Kebutuhan Fungsional

Berdasarkan konsep, permasalahan, dan ruang lingkup proyek, MyList.CLI membutuhkan beberapa fungsi utama untuk membantu pengguna mengelola tugas melalui terminal.

### Identifikasi Kebutuhan Fungsional

#### Daftar Fitur

| No. | Fitur | Fungsi yang Dibutuhkan |
|---|---|---|
| 1 | Tambah Tugas | Menambahkan tugas baru dengan judul, prioritas (*priority*), dan tenggat waktu (*due date*). |
| 2 | Lihat Tugas | Menampilkan seluruh tugas beserta nomor tugas, judul, status, prioritas, dan tenggat waktu. |
| 3 | Edit Tugas | Mengubah judul, prioritas, atau tenggat waktu tugas berdasarkan nomor tugas. |
| 4 | Tandai Selesai | Mengubah status tugas menjadi selesai berdasarkan nomor tugas. |
| 5 | Hapus Tugas | Menghapus tugas berdasarkan nomor tugas. |
| 6 | Cari Tugas | Mencari tugas berdasarkan kata kunci pada judul. |
| 7 | Filter Tugas | Menyaring daftar tugas berdasarkan status dan prioritas. |
| 8 | Penyimpanan Data | Menyimpan data tugas ke file JSON lokal dan memuatnya kembali saat aplikasi dijalankan. |

#### Atribut Data Tugas

| Atribut | Keterangan | Pengisian |
|---|---|---|
| `title` | Judul tugas. | Input pengguna |
| `priority` | Tingkat prioritas tugas. | Input pengguna |
| `due_date` | Tenggat waktu tugas. | Input pengguna |
| `status` | Status penyelesaian tugas. | Otomatis (awal: belum selesai) |
| `created_at` | Tanggal dan waktu tugas dibuat. | Otomatis oleh sistem |

#### Hasil Identifikasi

MyList.CLI membutuhkan **8 fitur fungsional** dan **5 atribut data tugas**. Atribut `created_at` yang diisi otomatis memunculkan satu kebutuhan tambahan (pencatatan waktu pembuatan) di luar 8 fitur, sehingga total terdapat **9 kebutuhan** yang dirinci pada bagian berikut.

### ID dan Spesifikasi Kebutuhan

#### Ketentuan Umum

- **Nomor tugas** adalah urutan tugas pada daftar, dimulai dari 1. Setelah ada tugas yang dihapus, nomor disusun ulang.
- **Prioritas** yang valid: `rendah`, `sedang`, `tinggi`.
- **Status** yang valid: `belum selesai` dan `selesai`. Tugas baru otomatis berstatus `belum selesai`.
- **Format tenggat waktu**: `YYYY-MM-DD`, misalnya `2026-12-31`.
- **Format `created_at`**: `YYYY-MM-DD HH:MM:SS`.

#### Spesifikasi Kebutuhan Fungsional

| ID | Kebutuhan | Spesifikasi | Sumber |
|---|---|---|---|
| FR1 | Pengguna dapat menambahkan tugas baru dengan mengisi judul, prioritas, dan tenggat waktu. | Judul wajib diisi dan tidak boleh kosong. Prioritas dan tenggat waktu harus sesuai nilai dan format yang valid, jika tidak sistem menampilkan pesan kesalahan dan tugas tidak disimpan. Tugas yang berhasil ditambahkan berstatus `belum selesai`. | Fitur 1 |
| FR2 | Pengguna dapat melihat seluruh tugas beserta nomor tugas, judul, status, prioritas, dan tenggat waktu. | Daftar ditampilkan dalam bentuk tabel di terminal. Jika belum ada tugas, sistem menampilkan pesan bahwa daftar kosong. | Fitur 2 |
| FR3 | Pengguna dapat mengubah judul, prioritas, atau tenggat waktu tugas berdasarkan nomor tugas. | Minimal satu data diubah. Nilai baru divalidasi seperti pada FR1. Jika nomor tugas tidak ditemukan, sistem menampilkan pesan kesalahan. | Fitur 3 |
| FR4 | Pengguna dapat menandai tugas sebagai selesai berdasarkan nomor tugas. | Status berubah menjadi `selesai`. Jika nomor tidak ditemukan, sistem menampilkan pesan kesalahan. Jika tugas sudah selesai, sistem memberi tahu pengguna. | Fitur 4 |
| FR5 | Pengguna dapat menghapus tugas berdasarkan nomor tugas. | Tugas dihapus dari daftar dan dari file penyimpanan. Jika nomor tidak ditemukan, sistem menampilkan pesan kesalahan. | Fitur 5 |
| FR6 | Pengguna dapat mencari tugas berdasarkan kata kunci yang terdapat pada judul. | Pencarian tidak membedakan huruf besar dan kecil, dan cukup mencocokkan sebagian kata. Jika tidak ada hasil, sistem menampilkan pesan bahwa tugas tidak ditemukan. | Fitur 6 |
| FR7 | Pengguna dapat memfilter daftar tugas berdasarkan status dan prioritas. | Filter dapat dipakai berdasarkan status, prioritas, atau keduanya sekaligus. Nilai filter yang tidak valid ditolak dengan pesan kesalahan. Jika tidak ada hasil, sistem menampilkan pesan yang sesuai. | Fitur 7 |
| FR8 | Data tugas disimpan ke dalam file JSON dan dimuat kembali ketika aplikasi dijalankan. | Data disimpan otomatis setiap kali ada perubahan (tambah, edit, selesai, hapus). Jika file belum ada, sistem membuat file kosong. Jika file rusak atau tidak terbaca, sistem menampilkan peringatan dan tidak menimpa file lama. | Fitur 8 |
| FR9 | Sistem mencatat tanggal dan waktu pembuatan setiap tugas secara otomatis. | Nilai `created_at` diisi sistem saat tugas dibuat, tidak dapat diisi atau diubah pengguna, dan tersimpan di file JSON. | Atribut `created_at` |

#### Spesifikasi Kebutuhan Non-Fungsional

| ID | Kategori | Spesifikasi Kebutuhan |
| --- | --- | --- |
| NFR1 | Performance | Aplikasi harus merespons dan menampilkan output perintah CLI dalam waktu kurang dari 1 detik. |
| NFR2 | Reliability | Data tugas harus tersimpan permanen di file lokal dalam bentuk `.json` setelah program ditutup, dan aplikasi otomatis membuat file JSON baru jika file belum ada. |
| NFR3 | Error Handling | Aplikasi tidak boleh *crash* jika pengguna memasukkan ID atau nomor tugas yang tidak valid, serta harus menampilkan pesan peringatan yang jelas di terminal. |
| NFR4 | Usability | Tersedia menu bantuan serta tampilan daftar tugas yang rapi dan mudah dibaca di terminal. |
| NFR5 | Portability | Aplikasi dapat dijalankan menggunakan Python 3.10+ di lingkungan Windows maupun Linux tanpa memerlukan instalasi pustaka pihak ketiga yang rumit. |



