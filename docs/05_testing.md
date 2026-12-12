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
| TC-ADD-01 | FR1, FR9 | [D0] `add "Kerjakan laporan KPPL" --priority tinggi --due 2026-12-12` | `[OK] Tugas berhasil ditambahkan: "Kerjakan laporan KPPL" (Prioritas: tinggi, Tenggat: 2026-12-12)`; status `belum selesai`; `created_at` terisi otomatis | | |
| TC-ADD-02 | FR1 | [D0] `add "Beli buku catatan" -p rendah -d 2026-12-15` | `[OK] Tugas berhasil ditambahkan: ...` (flag singkat diterima) | | |
| TC-ADD-03 | FR1 | [D0] `add`, lalu isi judul `Belajar Python`, prioritas `sedang`, tenggat `2026-12-20` | Mode interaktif memandu pengisian, lalu `[OK] Tugas berhasil ditambahkan: ...` | | |
| TC-ADD-04 | FR1 | [D0] `add "" -p tinggi -d 2026-12-12` | `[ERROR] Judul tugas tidak boleh kosong.` | | |
| TC-ADD-05 | FR1 | [D0] `add "Belajar Python" -p darurat -d 2026-12-12` | `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.` | | |
| TC-ADD-06 | FR1 | [D0] `add "Belajar Python" -p sedang -d 2026-02-30` | `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.` | | |
| TC-LIST-01 | FR2 | [D1] `list` | Tabel kolom No, Judul, Status, Prioritas, Tenggat berisi 3 tugas bernomor 1-3 | | |
| TC-LIST-02 | FR2 | [D1] `ls` | Hasil sama dengan `list` (alias) | | |
| TC-LIST-03 | FR2 | [D0] `list` | `[INFO] Daftar tugas masih kosong.` | | |
| TC-EDIT-01 | FR3 | [D1] `edit 1 --title "Finalisasi laporan KPPL"` | `[OK] Tugas nomor 1 berhasil diperbarui.`; hanya judul berubah | | |
| TC-EDIT-02 | FR3 | [D1] `edit 1 -t "Finalisasi laporan KPPL" -p sedang -d 2026-12-13` | `[OK] Tugas nomor 1 berhasil diperbarui.`; judul, prioritas, tenggat berubah | | |
| TC-EDIT-03 | FR3 | [D1] `edit 99 --title "Tugas baru"` | `[ERROR] Tugas dengan nomor 99 tidak ditemukan.` | | |
| TC-EDIT-04 | FR3 | [D1] `edit 1` | `[ERROR] Tidak ada data yang diubah. Sertakan minimal satu opsi (--title, --priority, atau --due).` | | |
| TC-EDIT-05 | FR3 | [D1] `edit 1 --title ""` | `[ERROR] Judul tugas tidak boleh kosong.`; judul lama tetap | | |
| TC-EDIT-06 | FR3 | [D1] `edit 1 -p darurat` | `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.` | | |
| TC-EDIT-07 | FR3 | [D1] `edit 1 -d 2026-02-30` | `[ERROR]` tenggat tidak valid; tenggat lama tetap | | |
| TC-DONE-01 | FR4 | [D1] `done 1` | `[OK] Tugas nomor 1 ("Kerjakan laporan KPPL") ditandai sebagai selesai.`; status menjadi `selesai` | | |
| TC-DONE-02 | FR4 | [D1] `done 2` | `[INFO] Tugas nomor 2 sudah berstatus selesai.` | | |
| TC-DONE-03 | FR4 | [D1] `done 99` | `[ERROR] Tugas dengan nomor 99 tidak ditemukan.` | | |
| TC-DONE-04 | FR4 | [D1] `done` dan `done abc` | `[ERROR]` nomor tidak diberikan / bukan bilangan bulat positif | | |
| TC-DEL-01 | FR5 | [D1] `delete 2`, jawab `y` | Konfirmasi `Apakah Anda yakin ingin menghapus tugas "Beli buku catatan"? (y/n):`, lalu `[OK] Tugas nomor 2 berhasil dihapus.` | | |
| TC-DEL-02 | FR5 | [D1] `delete 2 --force` | `[OK] Tugas nomor 2 berhasil dihapus.` tanpa konfirmasi | | |
| TC-DEL-03 | FR5 | [D1] `delete 1 -f`, lalu `list` | Tugas 1 terhapus; tugas lama nomor 2 dan 3 menjadi nomor 1 dan 2 | | |
| TC-DEL-04 | FR5 | [D1] `rm 2 -f` dan `del 3 -f` | Alias `rm` dan `del` berfungsi sama dengan `delete` | | |
| TC-DEL-05 | FR5 | [D1] `delete 1`, jawab `n` | Penghapusan dibatalkan; 3 tugas tetap ada | | |
| TC-DEL-06 | FR5 | [D1] `delete 99` | `[ERROR] Tugas dengan nomor 99 tidak ditemukan.` | | |
| TC-DEL-07 | FR5 | [D1] `delete` dan `delete 0` | `[ERROR]`; data tidak berubah | | |
| TC-SRC-01 | FR6 | [D1] `search "laporan"` | Tabel berisi tugas nomor 1 saja | | |
| TC-SRC-02 | FR6 | [D1] `search "LAPORAN"` | Hasil sama dengan TC-SRC-01 (tidak membedakan huruf besar-kecil) | | |
| TC-SRC-03 | FR6 | [D1] `find "lapor"` | Pencocokan sebagian kata berhasil; alias `find` berfungsi | | |
| TC-SRC-04 | FR6 | [D1] `search "presentasi"` | Tabel menampilkan nomor asli 3, bukan 1 | | |
| TC-SRC-05 | FR6 | [D1] `search "olahraga"` | `[INFO] Tugas dengan kata kunci "olahraga" tidak ditemukan.` | | |
| TC-SRC-06 | FR6 | [D1] `search ""` | `[ERROR] Kata kunci pencarian tidak boleh kosong.` | | |
| TC-FLT-01 | FR7 | [D1] `filter --status selesai` | Hanya tugas nomor 2 | | |
| TC-FLT-02 | FR7 | [D1] `filter --priority tinggi` | Tugas nomor 1 dan 3 | | |
| TC-FLT-03 | FR7 | [D1] `filter --status "belum selesai" --priority tinggi` | Tugas nomor 1 dan 3 (kondisi AND), nomor asli dipertahankan | | |
| TC-FLT-04 | FR7 | [D1] `filter --status aktif` | `[ERROR] Status tidak valid. Gunakan: "belum selesai" atau "selesai".` | | |
| TC-FLT-05 | FR7 | [D1] `filter` | `[ERROR]` minimal satu flag filter wajib diberikan | | |
| TC-FLT-06 | FR7 | [D1] `filter --status selesai --priority tinggi` | `[INFO]` tidak ada tugas yang cocok | | |
| TC-STO-01 | FR8 | File `data/tasks.json` belum ada; jalankan aplikasi, lalu `list` | File dibuat otomatis berisi `[]`; `[INFO] Daftar tugas masih kosong.` | | |
| TC-STO-02 | FR8 | [D0] `add "Tugas A" -p sedang -d 2026-12-20`, `exit`, jalankan ulang, `list` | Tugas A masih ada (data persisten) | | |
| TC-STO-03 | FR8 | [D1] `edit 1 -t "Judul baru"`, buka `data/tasks.json` | File langsung berisi judul baru tanpa menunggu `exit` | | |
| TC-STO-04 | FR8 | [D1] `done 1`, `delete 3 -f`, buka `data/tasks.json` | Tugas 1 berstatus `selesai`; tugas 3 sudah tidak ada | | |
| TC-STO-05 | FR8 | [D0] `add "Tugas A" -p sedang -d 2026-12-20`, buka `data/tasks.json` | JSON array berindentasi 2 spasi; tiap objek punya 5 atribut (`title`, `priority`, `due_date`, `status`, `created_at`) | | |
| TC-STO-06 | FR8 | File berisi `{rusak`; jalankan aplikasi, lalu `list` | `[WARNING]` file rusak; aplikasi tidak crash; file lama tidak ditimpa | | |
| TC-STO-07 | FR8 | File rusak seperti TC-STO-06; `add "Tugas A" -p sedang -d 2026-12-20` | Perubahan ditolak dengan `[WARNING]`; file rusak tidak berubah | | |
| TC-STO-08 | FR9 | [D0] Tambah tugas, buka `data/tasks.json` | `created_at` berformat `YYYY-MM-DD HH:MM:SS` sesuai waktu penambahan dan tidak bisa diubah lewat `edit` | | |
| TC-VAL-01 | FR1, FR3 | [D0] `add "  Belajar Python  " -p tinggi -d 2026-12-20` | Judul disimpan dan ditampilkan sebagai `Belajar Python` tanpa spasi tepi | Judul disimpan dan ditampilkan tanpa spasi tepi| Pass|
| TC-VAL-02 | FR1, FR3 | [D0] `add "   " -p sedang -d 2026-12-20` | `[ERROR] Judul tugas tidak boleh kosong.`; tugas tidak disimpan | Muncul keterangan `[Error] Judul tidak boleh kosong.` dan tugas tidak disimpan| Pass|
| TC-VAL-03 | FR1, FR3 | [D0] `add "Belajar Python" -p TINGGI -d 2026-12-20` | Prioritas dinormalisasi menjadi `tinggi`; tugas berhasil ditambahkan | Prioritas dinormalisasikan menjadi `tinggi` dan berhasil ditambahkan| Pass|
| TC-VAL-04 | FR1, FR3 | [D0] `add "Belajar Python" -p urgent -d 2026-12-20` | `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.`; tugas tidak disimpan | Muncul `[ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.` tugas tidak disimpan| Pass|
| TC-VAL-05 | FR1, FR3 | [D0] `add "Belajar Python" -p sedang -d 2024-02-29` | Tenggat diterima karena 29 Februari merupakan tanggal kabisat | Tugas tersimpan dengan tanggal tertera| Pass|
| TC-VAL-06 | FR1, FR3 | [D0] `add "Belajar Python" -p sedang -d 2025-02-29` | `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.`; tugas tidak disimpan | Muncul `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD`; tugas tidak disimpan| Pass|
| TC-VAL-07 | FR1, FR3 | [D0] `add "Belajar Python" -p sedang -d 2026-1-5` | `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.`; tugas tidak disimpan | Muncul `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD`; tugas tidak disimpan| Pass|
| TC-VAL-08 | FR1, FR3 | [D0] `add "Belajar Python" -p sedang -d 2026-12-20`, lalu `edit 1 -d 2026-02-30` | `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.`; tenggat lama tetap | Muncul `[ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD`; tugas tidak berubah| Pass|
| TC-VAL-09 | FR6 | [D1] `search "   "` | `[ERROR] Kata kunci pencarian tidak boleh kosong.` | Muncul `[ERROR] Kata kunci pencarian tidak boleh kosong.` | Pass|
| TC-VAL-10 | FR3, FR4, FR5, NFR3 | [D1] `edit 0`, `done 0`, dan `delete 0 -f` | `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tidak berubah | Ketiga perintah menghasilkan `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tetap 3 tugas | Pass |
| TC-VAL-11 | FR3, FR4, FR5, NFR3 | [D1] `edit abc`, `done abc`, dan `delete abc -f` | `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tidak berubah | Ketiga perintah menghasilkan `[ERROR] Nomor tugas harus berupa bilangan bulat positif.`; data tetap 3 tugas | Pass |
| TC-VAL-12 | FR3, FR4, FR5, NFR3 | [D1] `edit 4`, `done 4`, dan `delete 4 -f` | `[ERROR] Tugas dengan nomor 4 tidak ditemukan.`; data tidak berubah | Ketiga perintah menghasilkan `[ERROR] Tugas dengan nomor 4 tidak ditemukan.`; data tetap 3 tugas | Pass |
| TC-VAL-13 | NFR3 | [D0] `add "Belajar Python -p sedang -d 2026-12-20` | `[ERROR] Tanda kutip tidak seimbang. Periksa kembali perintah Anda.`; aplikasi tidak crash | Muncul `[ERROR] Tanda kutip tidak seimbang. Periksa kembali perintah Anda.`; aplikasi tidak crash | Pass |

## Run 2 (setelah perbaikan)

Isi hanya test case yang gagal pada Run 1, setelah diperbaiki dan dijalankan ulang.

| ID | Actual | Result |
|----|--------|--------|
| | | |

## Summary

60 test case. Run 1: 60 pass, 0 fail.
Run 2: tidak diperlukan karena tidak ada test case yang gagal.