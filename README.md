# MyList.CLI

MyList.CLI adalah aplikasi pengelola daftar tugas (*to-do list*) berbasis terminal yang ditulis dengan Python. Pengguna dapat menambah, melihat, mengedit, menandai selesai, menghapus, mencari, dan memfilter tugas lewat perintah teks. Data disimpan otomatis ke file JSON lokal sehingga tidak hilang setelah aplikasi ditutup.

## Tujuan Aplikasi

- Membantu pengguna mencatat dan memantau tugas beserta prioritas dan tenggat waktunya.
- Menyediakan antarmuka terminal yang sederhana dan cepat tanpa pustaka tambahan.
- Menyimpan data secara permanen di komputer pengguna tanpa server atau basis data terpisah.

## Tim

Kelompok 18 KPPL Kelas B.

| No | Nama | NRP |
|----|------|-----|
| 1 | Sheila Alvina Tsabita | 5025251114 |
| 2 | Darwisy Ahmad Alfayyadl | 5025251036 |

## Persyaratan Lingkungan

- Python **3.10 atau lebih baru**.
- Windows, Linux, atau macOS.
- Tidak ada pustaka pihak ketiga; aplikasi hanya memakai modul bawaan Python.

Cek versi Python:

```bash
python --version
```

Di Linux atau macOS, gunakan `python3` bila `python` tidak dikenali.

## Instalasi

Tidak ada library yang perlu dipasang. Cukup salin proyek ke komputer:

```bash
git clone https://github.com/2627-Gasal-KPPL/kpplb_group18_completeness.git
cd kpplb_group18_completeness
```

Folder `data/` dan file `data/tasks.json` dibuat otomatis saat aplikasi pertama kali dijalankan.

## Menjalankan Aplikasi

Jalankan dari root proyek:

```bash
python src/main.py
```

Aplikasi menampilkan prompt `mylist> `. Ketik perintah lalu tekan Enter. Untuk keluar, ketik `exit` atau `quit`, atau tekan `Ctrl+D` (di Windows `Ctrl+Z` lalu Enter). `Ctrl+C` hanya membatalkan baris yang sedang diketik.

Aplikasi tidak menerima argumen saat dijalankan. Bila ada argumen tambahan, aplikasi menampilkan petunjuk penggunaan dan berhenti dengan kode keluar `2`.

## Daftar Perintah

| Perintah | Alias | Fungsi |
|----------|-------|--------|
| `add` | - | Menambahkan tugas baru |
| `list` | `ls` | Menampilkan seluruh tugas dalam bentuk tabel |
| `edit` | - | Mengubah judul, prioritas, atau tenggat tugas |
| `done` | - | Menandai tugas sebagai selesai |
| `delete` | `del`, `rm` | Menghapus tugas |
| `search` | `find` | Mencari tugas berdasarkan kata kunci pada judul |
| `filter` | - | Menyaring tugas berdasarkan status dan/atau prioritas |
| `help` | `?` | Menampilkan bantuan |
| `exit` | `quit` | Keluar dari aplikasi |

Nama perintah tidak membedakan huruf besar-kecil.

### Aturan Penulisan

- `<argumen>` wajib, `[argumen]` opsional.
- Nilai yang mengandung spasi (judul, kata kunci, status `belum selesai`) **wajib diapit tanda kutip ganda** (`"`).
- **Nomor tugas** adalah urutan tugas pada daftar, dimulai dari `1`. Nomor tersusun ulang otomatis setelah ada tugas yang dihapus, jadi cek `list` dulu sebelum memakai nomor.
- Prioritas yang valid: `rendah`, `sedang`, `tinggi`.
- Status yang valid: `belum selesai`, `selesai`.
- Tenggat berformat `YYYY-MM-DD` dan harus tanggal kalender yang valid.

### `add` - Menambah Tugas

```text
add "<judul>" --priority <prioritas> --due <YYYY-MM-DD>
```

Flag singkat: `-p` untuk `--priority`, `-d` untuk `--due`. Judul, prioritas, dan tenggat semuanya wajib. Status awal otomatis `belum selesai` dan waktu pembuatan (`created_at`) dicatat otomatis.

```text
mylist> add "Kerjakan laporan KPPL" --priority tinggi --due 2026-12-12
[OK] Tugas berhasil ditambahkan: "Kerjakan laporan KPPL" (Prioritas: tinggi, Tenggat: 2026-12-12)
```

Bila hanya mengetik `add` tanpa argumen, aplikasi memandu pengisian satu per satu:

```text
mylist> add
Judul tugas: Beli buku catatan
Prioritas (rendah/sedang/tinggi): rendah
Tenggat waktu (YYYY-MM-DD): 2026-12-15
[OK] Tugas berhasil ditambahkan: "Beli buku catatan" (Prioritas: rendah, Tenggat: 2026-12-15)
```

### `list` - Melihat Daftar Tugas

```text
mylist> list
+----+-----------------------+---------------+-----------+------------+
| No | Judul                 | Status        | Prioritas | Tenggat    |
+----+-----------------------+---------------+-----------+------------+
| 1  | Kerjakan laporan KPPL | belum selesai | tinggi    | 2026-12-12 |
| 2  | Beli buku catatan     | selesai       | rendah    | 2026-12-15 |
+----+-----------------------+---------------+-----------+------------+
```

Bila belum ada tugas: `[INFO] Daftar tugas masih kosong.`

### `edit` - Mengedit Tugas

```text
edit <nomor> [--title "<judul_baru>"] [--priority <prioritas>] [--due <YYYY-MM-DD>]
edit <nomor> "<judul_baru>"
```

Flag singkat: `-t`, `-p`, `-d`. Judul baru boleh ditulis langsung setelah nomor atau lewat `--title`, tetapi tidak keduanya sekaligus. Minimal satu perubahan harus diberikan. Status dan waktu pembuatan tidak dapat diubah.

```text
mylist> edit 1 -t "Finalisasi laporan KPPL" -p sedang -d 2026-12-13
[OK] Tugas nomor 1 berhasil diperbarui: "Finalisasi laporan KPPL"
```

### `done` - Menandai Selesai

```text
mylist> done 1
[OK] Tugas nomor 1 ("Finalisasi laporan KPPL") ditandai sebagai selesai.
```

Bila tugas sudah selesai: `[INFO] Tugas nomor 1 sudah berstatus selesai.`

### `delete` - Menghapus Tugas

```text
delete <nomor> [--force]
```

Secara bawaan aplikasi meminta konfirmasi (`y` atau `n`). Opsi `--force` (`-f`) menghapus langsung tanpa konfirmasi.

```text
mylist> delete 2
Apakah Anda yakin ingin menghapus tugas "Beli buku catatan"? (y/n): y
[OK] Tugas nomor 2 berhasil dihapus.
```

Bila dijawab `n`: `[INFO] Penghapusan tugas dibatalkan.`

### `search` - Mencari Tugas

```text
search "<kata_kunci>"
```

Pencarian tidak membedakan huruf besar-kecil dan cocok pada sebagian kata. Nomor yang ditampilkan adalah nomor asli pada daftar lengkap, sehingga dapat langsung dipakai untuk `edit`, `done`, atau `delete`.

```text
mylist> search "laporan"
+----+-------------------------+---------------+-----------+------------+
| No | Judul                   | Status        | Prioritas | Tenggat    |
+----+-------------------------+---------------+-----------+------------+
| 1  | Finalisasi laporan KPPL | belum selesai | sedang    | 2026-12-13 |
+----+-------------------------+---------------+-----------+------------+
```

Bila tidak ada hasil: `[INFO] Tugas dengan kata kunci "olahraga" tidak ditemukan.`

### `filter` - Memfilter Tugas

```text
filter [--status "<status>"] [--priority <prioritas>]
```

Flag singkat: `-s` untuk `--status`, `-p` untuk `--priority`. Minimal satu flag harus diberikan. Bila keduanya dipakai, tugas harus memenuhi kedua kondisi.

```text
mylist> filter --status "belum selesai" --priority sedang
+----+-------------------------+---------------+-----------+------------+
| No | Judul                   | Status        | Prioritas | Tenggat    |
+----+-------------------------+---------------+-----------+------------+
| 1  | Finalisasi laporan KPPL | belum selesai | sedang    | 2026-12-13 |
+----+-------------------------+---------------+-----------+------------+
```

Bila tidak ada tugas yang cocok: `[INFO] Tidak ada tugas yang cocok dengan filter.`

> Status `belum selesai` wajib memakai tanda kutip. Tanpa kutip, kata `selesai` dibaca sebagai argumen sisa dan aplikasi menampilkan `[ERROR]`.

### `help` dan `exit`

```text
mylist> help
mylist> help delete
mylist> exit
Terima kasih telah menggunakan MyList.CLI. Sampai jumpa!
```

## Jenis Pesan

| Prefix | Arti |
|--------|------|
| `[OK]` | Operasi berhasil |
| `[INFO]` | Informasi netral (daftar kosong, tidak ditemukan, dibatalkan, dan sejenisnya) |
| `[ERROR]` | Input tidak valid atau operasi gagal; aplikasi tetap berjalan |
| `[WARNING]` | Peringatan sistem, misalnya file penyimpanan rusak |

## Penyimpanan Data

Data tersimpan di `data/tasks.json` (UTF-8, indentasi 2 spasi). Setiap perubahan yang berhasil (tambah, edit, tandai selesai, hapus) langsung disimpan. Penyimpanan dilakukan lewat file sementara lalu diganti, sehingga file tidak setengah tertulis bila proses terhenti. Contoh isi:

```json
[
  {
    "title": "Kerjakan laporan KPPL",
    "priority": "tinggi",
    "due_date": "2026-12-12",
    "status": "belum selesai",
    "created_at": "2026-12-09 08:15:00"
  }
]
```

Bila file rusak atau strukturnya tidak valid, aplikasi menampilkan `[WARNING]`, tidak menimpa file lama, dan menolak perubahan sampai file diperbaiki. Setelah diperbaiki, perintah berikutnya otomatis memuat ulang data. Folder `data/` tidak ikut dikelola git (`.gitignore`).

## Struktur Proyek

```text
├── docs/                  # Dokumentasi (rencana, kebutuhan, use case, desain, pengujian)
├── src/
│   ├── main.py            # Entry point aplikasi
│   └── mylist/
│       ├── cli.py         # Prompt loop, parsing, dispatcher
│       ├── commands.py    # Handler setiap perintah
│       ├── tasks.py       # Logika tugas
│       ├── storage.py     # Baca-tulis data JSON
│       ├── validators.py  # Validasi input
│       ├── formatter.py   # Tabel dan pesan terminal
│       └── errors.py      # Exception khusus aplikasi
├── data/                  # Dibuat otomatis (tasks.json)
└── README.md
```

## Dokumentasi dan Pengujian

Rancangan lengkap ada di `docs/04_design.md`, sedangkan daftar test case dan hasil pengujian ada di `docs/05_testing.md`.