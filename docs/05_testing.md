# Testing: MyList.CLI

## Data Awal

- **D0**: `data/tasks.json` berisi `[]` (belum ada tugas).
- **D1**: `data/tasks.json` berisi tiga tugas berikut.

| No | Judul | Status | Prioritas | Tenggat |
|----|-------|--------|-----------|---------|
| 1 | Kerjakan laporan KPPL | belum selesai | tinggi | 2026-12-12 |
| 2 | Beli buku catatan | selesai | rendah | 2026-12-15 |
| 3 | Persiapan presentasi | belum selesai | tinggi | 2026-12-13 |

Awalan `[D0]` / `[D1]` pada kolom Input menunjukkan data awal yang dipakai sebelum perintah diketik. Kolom Actual dan Result diisi saat pengujian dijalankan.

## Test Cases (Run 1)

| ID | Req | Input | Expected | Actual | Result |
|----|-----|-------|----------|--------|--------|
| TC-ADD-01 | FR1, FR9 | [D0] `add "Kerjakan laporan KPPL" --priority tinggi --due 2026-12-12` | `[OK] Tugas berhasil ditambahkan: "Kerjakan laporan KPPL" (Prioritas: tinggi, Tenggat: 2026-12-12)`; status `belum selesai`; `created_at` terisi otomatis | [OK] Tugas berhasil ditambahkan: "Kerjakan laporan KPPL" (Prioritas: tinggi, Tenggat: 2026-12-12)`; status `belum selesai`; `created_at` terisi otomatis| Pass|
| TC-ADD-02 | FR1 | [D0] `add "Beli buku catatan" -p rendah -d 2026-12-15` | `[OK] Tugas berhasil ditambahkan: ...` (flag singkat diterima) | `[OK] Tugas berhasil ditambahkan: "Beli buku catatan" (Prioritas: rendah, Tenggat: 2026-12-15)`flag singkat diterima| Pass|
| TC-ADD-03 | FR1 | [D0] `add`, lalu isi judul `Belajar Python`, prioritas `sedang`, tenggat `2026-12-20` | Mode interaktif memandu pengisian, lalu `[OK] Tugas berhasil ditambahkan: ...` | `mylist> add      <br>Judul tugas: Belajar Python<br>Prioritas (rendah/sedang/tinggi): sedang<br>Tenggat waktu (YYYY-MM-DD): 2026-12-20<br>[OK] Tugas berhasil ditambahkan: "Belajar Python" (Prioritas: sedang, Tenggat: 2026-12-20)`| Pass|
| TC-ADD-04 | FR1 | [D0] `add "" -p tinggi -d 2026-12-12` | `[ERROR] Judul tugas tidak boleh kosong.` | Muncul `[ERROR] Judul tugas tidak boleh kosong.`| Pass|
| TC-ADD-05 | FR1 | [D0] `add "Belajar Python" -p darurat -d 2026-12-12` | `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.` | Output `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.`| Pass|
| TC-ADD-06 | FR1 | [D0] `add "Belajar Python" -p sedang -d 2026-02-30` | `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.` | Output `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.`| Pass|
| TC-LIST-01 | FR2 | [D1] `list` | Tabel kolom No, Judul, Status, Prioritas, Tenggat berisi 3 tugas bernomor 1-3 | Muncul tabel yang berisi kolom No, Judul, Status, Prioritas, Tenggat berisi tugas yang telah ditambahkan| Pass|
| TC-LIST-02 | FR2 | [D1] `ls` | Hasil sama dengan `list` (alias) | Output hasil yang sama dengan list| Pass|
| TC-LIST-03 | FR2 | [D0] `list` | `[INFO] Daftar tugas masih kosong.` | muncul `[INFO] Daftar tugas masih kosong.`| Pass|
| TC-EDIT-01 | FR3 | [D1] `edit 1 --title "Finalisasi laporan KPPL"` | `[OK] Tugas nomor 1 berhasil diperbarui.`; hanya judul berubah | Output `[OK] Tugas Nomor 1 berhasil diperbarui: "Finalisasi Laporan KPPL"` | Pass|
| TC-EDIT-02 | FR3 | [D1] `edit 1 -t "Finalisasi laporan KPPL" -p sedang -d 2026-12-13` | `[OK] Tugas nomor 1 berhasil diperbarui.`; judul, prioritas, tenggat berubah | Judul, prioritas, dan tanggal berubah dengan output sesuai ekspektasi.| Pass|
| TC-EDIT-03 | FR3 | [D1] `edit 99 --title "Tugas baru"` | `[ERROR] Tugas dengan nomor 99 tidak ditemukan.` | output `[ERROR] Tugas dengan nomor 99 tidak ditemukan.`| Pass|
| TC-EDIT-04 | FR3 | [D1] `edit 1` | `[ERROR] Tidak ada data yang diubah. Sertakan minimal satu opsi (--title, --priority, atau --due).` | output `[ERROR] Tidak ada data yang diubah. Masukkan judul baru atau minimal satu opsi (--title, --priority, atau --due).`| Pass|
| TC-EDIT-05 | FR3 | [D1] `edit 1 --title ""` | `[ERROR] Judul tugas tidak boleh kosong.`; judul lama tetap | `[ERROR] Judul tugas tidak boleh kosong.`| Pass|
| TC-EDIT-06 | FR3 | [D1] `edit 1 -p darurat` | `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.` | Output `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.`| Pass|
| TC-EDIT-07 | FR3 | [D1] `edit 1 -d 2026-02-30` | `[ERROR]` tenggat tidak valid; tenggat lama tetap | Output `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.`| Pass|
| TC-DONE-01 | FR4 | [D1] `done 1` | `[OK] Tugas nomor 1 ("Kerjakan laporan KPPL") ditandai sebagai selesai.`; status menjadi `selesai` | Output sesuai expected | Pass|
| TC-DONE-02 | FR4 | [D1] `done 2` | `[INFO] Tugas nomor 2 sudah berstatus selesai.` | Output sesuai expected | Pass |
| TC-DONE-03 | FR4 | [D1] `done 99` | `[ERROR] Tugas dengan nomor 99 tidak ditemukan.` | Output sesuai expected | pass |
| TC-DONE-04 | FR4 | [D1] `done` dan `done abc` | `[ERROR]` nomor tidak diberikan / bukan bilangan bulat positif | [ERROR] Nomor tugas harus berupa bilangan bulat positif. | Pass |
| TC-DEL-01 | FR5 | [D1] `delete 2`, jawab `y` | Konfirmasi `Apakah Anda yakin ingin menghapus tugas "Beli buku catatan"? (y/n):`, lalu `[OK] Tugas nomor 2 berhasil dihapus.` |Output `[OK] Tugas nomor 2 berhasil dihapus.` dan tugas nomor 2 menghilang dari `list`  | Pass | 
| TC-DEL-02 | FR5 | [D1] `delete 2 --force` | `[OK] Tugas nomor 2 berhasil dihapus.` tanpa konfirmasi | Output sesuai expected dan tugas nomor 2 menghilang dari `list`  | Pass |
| TC-DEL-03 | FR5 | [D1] `delete 1 -f`, lalu `list` | Tugas 1 terhapus; tugas lama nomor 2 dan 3 menjadi nomor 1 dan 2 | `[OK] Tugas nomor 1 berhasil dihapus.` urutan nomor tugas naik | pass |
| TC-DEL-04 | FR5 | [D1] `rm 2 -f` dan `del 3 -f` | Alias `rm` dan `del` berfungsi sama dengan `delete` | tugas 2 dan 3 terhapus sama seperti ketika menggunakan `delete` | Pass |
| TC-DEL-05 | FR5 | [D1] `delete 1`, jawab `n` | Penghapusan dibatalkan; 3 tugas tetap ada | Output seperti expected | Pass |
| TC-DEL-06 | FR5 | [D1] `delete 99` | `[ERROR] Tugas dengan nomor 99 tidak ditemukan.` | Output sesuai expected | Pass |
| TC-DEL-07 | FR5 | [D1] `delete` dan `delete 0` | `[ERROR]`; data tidak berubah | `delete` memberi output `[ERROR] Format: delete <nomor> [--force]` sementara `delete 0` memberi output `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`. Data tidak berubah | Pass |
| TC-SRC-01 | FR6 | [D1] `search "laporan"` | Tabel berisi tugas nomor 1 saja | Tabel berisi tugas nomor 1 yaitu "laporan" | Pass |
| TC-SRC-02 | FR6 | [D1] `search "LAPORAN"` | Hasil sama dengan TC-SRC-01 (tidak membedakan huruf besar-kecil) | hasil sama seperti TC-SRC-01 | Pass |
| TC-SRC-03 | FR6 | [D1] `find "lapor"` | Pencocokan sebagian kata berhasil; alias `find` berfungsi | Pencocokan sebagian kata berhasil. `find` berfungsi sama seperti `search` | Pass |
| TC-SRC-04 | FR6 | [D1] `search "presentasi"` | Tabel menampilkan nomor asli 3, bukan 1 | Tabel menampilkan nomor asli tugas | Pass |
| TC-SRC-05 | FR6 | [D1] `search "olahraga"` | `[INFO] Tugas dengan kata kunci "olahraga" tidak ditemukan.` | Output menampilkan `[INFO] Tugas dengan kata kunci "olahraga" tidak ditemukan.` | Pass |
| TC-SRC-06 | FR6 | [D1] `search ""` | `[ERROR] Kata kunci pencarian tidak boleh kosong.` | Output sama seperti expected | Pass |
| TC-FLT-01 | FR7 | [D1] `filter --status selesai` | Hanya tugas nomor 2 | Perintah `filter` tidak dapat ditemukan karena tidak ada fungsi yang berkaitan | Fail |
| TC-FLT-02 | FR7 | [D1] `filter --priority tinggi` | Tugas nomor 1 dan 3 |Perintah `filter` tidak dapat ditemukan karena tidak ada fungsi yang berkaitan | Fail |
| TC-FLT-03 | FR7 | [D1] `filter --status "belum selesai" --priority tinggi` | Tugas nomor 1 dan 3 (kondisi AND), nomor asli dipertahankan |Perintah `filter` tidak dapat ditemukan karena tidak ada fungsi yang berkaitan | Fail |
| TC-FLT-04 | FR7 | [D1] `filter --status aktif` | `[ERROR] Status tidak valid. Gunakan: "belum selesai" atau "selesai".` |Perintah `filter` tidak dapat ditemukan karena tidak ada fungsi yang berkaitan | Fail |
| TC-FLT-05 | FR7 | [D1] `filter` | `[ERROR]` minimal satu flag filter wajib diberikan |Perintah `filter` tidak dapat ditemukan karena tidak ada fungsi yang berkaitan | Fail |
| TC-FLT-06 | FR7 | [D1] `filter --status selesai --priority tinggi` | `[INFO]` tidak ada tugas yang cocok |Perintah `filter` tidak dapat ditemukan karena tidak ada fungsi yang berkaitan | Fail |
| TC-STO-01 | FR8 | File `data/tasks.json` belum ada; jalankan aplikasi, lalu `list` | File dibuat otomatis berisi `[]`; `[INFO] Daftar tugas masih kosong.` | File `data/tasks.json` hanya berisi array kosong dan terminal menampilkan  `[INFO] Daftar tugas masih kosong.` | Pass |
| TC-STO-02 | FR8 | [D0] `add "Tugas A" -p sedang -d 2026-12-20`, `exit`, jalankan ulang, `list` | Tugas A masih ada (data persisten) | Data tugas masih ada | Pass |
| TC-STO-03 | FR8 | [D1] `edit 1 -t "Judul baru"`, buka `data/tasks.json` | File langsung berisi judul baru tanpa menunggu `exit` | Judul tugas langsung digantikan dengan yang baru | Pass |
| TC-STO-04 | FR8 | [D1] `done 1`, `delete 3 -f`, buka `data/tasks.json` | Tugas 1 berstatus `selesai`; tugas 3 sudah tidak ada | Tugas 1 berganti status menjadi `selesai` dan tugas 3 tidak ada di file `data/tasks.json` | Pass |
| TC-STO-05 | FR8 | [D0] `add "Tugas A" -p sedang -d 2026-12-20`, buka `data/tasks.json` | JSON array berindentasi 2 spasi; tiap objek punya 5 atribut (`title`, `priority`, `due_date`, `status`, `created_at`) | isi file `data/tasks.json` menunjukkan JSON array indentasi 2 spasi dan tiap objek punya 5 atribut | Pass |
| TC-STO-06 | FR8 | File berisi `{rusak`; jalankan aplikasi, lalu `list` | `[WARNING]` file rusak; aplikasi tidak crash; file lama tidak ditimpa | Output menunjukkan peringatan `[WARNING] File penyimpanan 'C:\path\data\tasks.json' rusak atau format JSON tidak valid. Periksa atau perbaiki file tersebut sebelum melakukan perubahan.` | Pass |
| TC-STO-07 | FR8 | File rusak seperti TC-STO-06; `add "Tugas A" -p sedang -d 2026-12-20` | Perubahan ditolak dengan `[WARNING]`; file rusak tidak berubah | Aplikasi berhasil menjalankan perintah `add` dan menambahkan tugas baru ("Tugas C") ke file penyimpanan. Data tugas sebelumnya tetap dipertahankan, tetapi file JSON yang sebelumnya rusak berhasil diperbaiki/ditulis ulang menjadi JSON valid. | Fail |
| TC-STO-08 | FR9 | [D0] Tambah tugas, buka `data/tasks.json` | `created_at` berformat `YYYY-MM-DD HH:MM:SS` sesuai waktu penambahan dan tidak bisa diubah lewat `edit` | Output sesuai expected | Pass |
| TC-VAL-01 | FR1, FR3 | [D0] `add "  Belajar Python  " -p tinggi -d 2026-12-20` | Judul disimpan dan ditampilkan sebagai `Belajar Python` tanpa spasi tepi | Judul disimpan dan ditampilkan tanpa spasi tepi| Pass|
| TC-VAL-02 | FR1, FR3 | [D0] `add "   " -p sedang -d 2026-12-20` | `[ERROR] Judul tugas tidak boleh kosong.`; tugas tidak disimpan | Muncul keterangan `[Error] Judul tidak boleh kosong.` dan tugas tidak disimpan| Pass|
| TC-VAL-03 | FR1, FR3 | [D0] `add "Belajar Python" -p TINGGI -d 2026-12-20` | Prioritas dinormalisasi menjadi `tinggi`; tugas berhasil ditambahkan | Prioritas dinormalisasikan menjadi `tinggi` dan berhasil ditambahkan| Pass|
| TC-VAL-05 | FR1, FR3 | [D0] `add "Belajar Python" -p sedang -d 2024-02-29` | Tenggat diterima karena 29 Februari merupakan tanggal kabisat | Tugas tersimpan dengan tanggal tertera| Pass|
| TC-VAL-06 | FR1, FR3 | [D0] `add "Belajar Python" -p sedang -d 2025-02-29` | `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.`; tugas tidak disimpan | Muncul `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD`; tugas tidak disimpan| Pass|
| TC-VAL-07 | FR1, FR3 | [D0] `add "Belajar Python" -p sedang -d 2026-1-5` | `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.`; tugas tidak disimpan | Muncul `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD`; tugas tidak disimpan| Pass|
| TC-VAL-09 | FR6 | [D1] `search "   "` | `[ERROR] Kata kunci pencarian tidak boleh kosong.` | Muncul `[ERROR] Kata kunci pencarian tidak boleh kosong.` | Pass|
| TC-VAL-10 | FR3, FR4, FR5, NFR3 | [D1] `edit 0`, `done 0`, dan `delete 0 -f` | `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tidak berubah | Ketiga perintah menghasilkan `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tetap 3 tugas | Pass |
| TC-VAL-11 | FR3, FR4, FR5, NFR3 | [D1] `edit abc`, `done abc`, dan `delete abc -f` | `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tidak berubah | Ketiga perintah menghasilkan `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tetap 3 tugas | Pass |
| TC-VAL-12 | FR3, FR4, FR5, NFR3 | [D1] `edit 4`, `done 4`, dan `delete 4 -f` | `[ERROR] Tugas dengan nomor 4 tidak ditemukan.`; data tidak berubah | Ketiga perintah menghasilkan `[ERROR] Tugas dengan nomor 4 tidak ditemukan.`; data tetap 3 tugas | Pass |
| TC-VAL-13 | NFR3 | [D0] `add "Belajar Python -p sedang -d 2026-12-20` | `[ERROR] Tanda kutip tidak seimbang. Periksa kembali perintah Anda.`; aplikasi tidak crash | Muncul `[ERROR] Tanda kutip tidak seimbang. Periksa kembali perintah Anda.`; aplikasi tidak crash | Pass |

## Run 2 (setelah perbaikan)

| ID     | Actual | Result |
|--------|--------|--------|
| TC-FLT-01 | Output menampilkan hanya tugas yang sudah selesai, nomor tugas tetap | Pass |
| TC-FLT-02 | Output menampilkan hanya tugas yang berprioritas tinggi, nomor tugas tetap | Pass |
| TC-FLT-03 | Output menampilkan hanya tugas yang berprioritas tinggi dan berstatus belum selesai, nomor tugas tetap | Pass |
| TC-FLT-04 | Menampilkan pesan `[ERROR] Status tidak valid. Gunakan: "belum selesai" atau "selesai".` | Pass |
| TC-FLT-05 | Perintah tidak diproses karena tidak ada setidaknya satu filter. Menampilkan pesan `[ERROR] Minimal satu filter wajib diberikan: --status atau --priority.` | Pass |
| TC-FLT-06 | Output menampilkan pesan `[INFO] Tidak ada tugas yang cocok dengan filter.` | Pass |
| TC-STO-06 | Muncul `[WARNING] File penyimpanan 'C:\Users\lenovo\Documents\kppl-final\data\tasks.json' rusak atau format JSON tidak valid. Periksa atau perbaiki file tersebut sebelum melakukan perubahan.` | Pass |


## Summary

58 test case. Run 1: 51 pass, 7 fail.
Run 2: all 7 pass.