# TodoCLI

## Konsep Proyek

TodoCLI adalah aplikasi to-do list yang dijalankan lewat terminal dan dibuat dengan Python. Aplikasi ini membantu mahasiswa mencatat dan mengecek tugas supaya tidak lupa.

## Permasalahan

Menurut penelitian, sekitar 70-95% dari mahasiswa mengaku pernah menunda bahkan melewatkan tugas kuliah setidaknya sekali. Dimana hal tersebut terjadi karena beberapa faktor seperti _Cognitive Overload_, Efek penundaan, fragmentasi informasi, dan tidak adanya pemicu kontekstual. Dan jika hal tersebut tidak ditangani dengan baik sejak awal, dapat menimbulkan berbagai permasalahan yang lebih besar kedepannya.

## Pengguna

Target pengguna dari aplikasi TodoCLI antara lain adalah mahasiswa, dimana mahasiswa sendiri memiliki berbagai aktivitas perkuliahan, organisasi, dan berbagai bidang pengembangan yang tentunya memiliki tugas dan tanggung jawabnya masing-masing. Informasi dari kegiatan-kegiatan tersebut sayangnya masih tersebar dan tidak terpusat. Sehingga kemungkinan besar agenda maupun tugas yang seharusnya dikerjakan mahasiswa bisa terlewat. 

## Ruang Lingkup

### Fitur yang Dibuat (In Scope)

1. **Tambah tugas**: pengguna dapat menambahkan tugas baru dengan mengisi judul.
2. **Lihat tugas**: pengguna dapat melihat semua tugas beserta statusnya.
3. **Tandai selesai**: pengguna dapat menandai tugas sebagai selesai dengan memasukkan nomornya.
4. **Hapus tugas**: pengguna dapat menghapus tugas dengan memasukkan nomornya.
5. **Cari tugas**: pengguna dapat mencari tugas menggunakan kata kunci dari judul.
6. **Penyimpanan data**: tugas disimpan dalam file JSON lokal dan dimuat kembali saat aplikasi dijalankan.

### Fitur yang Tidak Dibuat (Out of Scope)

1. Login dan registrasi pengguna.
2. Penyimpanan cloud atau sinkronisasi online.
3. Kolaborasi atau pemakaian oleh banyak pengguna.
4. Tampilan grafis.
5. Notifikasi pengingat otomatis.
6. Versi web maupun mobile.

## Metodologi Pengembangan

Pengembangan dari perangkat lunak ini menggunakan metodologi **Waterfall**. Hal tersebut ditentukan berdasarkan kejelasan dalam ruang lingkup dan proyek yang cukup kecil sehingga kemungkinan terjadi perubahan dari program sendiri cukup kecil. Dengan metodologi ini, tiap bagian berikutnya hanya bisa dimulai setelah tahap sebelumnya selesai dilakukan.

## Timeline

| Hari & Tanggal | Fase SDLC | Target Utama (Milestones) | Deliverable / Output |
| :--- | :--- | :--- | :--- |
| **Day 1**<br>05 Des 2026 | **Planning** | • Inisialisasi repositori & manajemen proyek<br>• Menyiapkan GitHub Project Board<br>• Menentukan konsep, ruang lingkup, masalah, target pengguna, & metodologi | Repositori GitHub aktif & Project Board terkonfigurasi |
| **Day 2**<br>06 Des 2026 | **Planning** | • Menetapkan pembagian tugas tim<br>• Menyusun timeline pengerjaan<br>• Mendokumentasikan & finalisasi rencana proyek | Dokumen Rencana Proyek (`docs/01_plan.md`) |
| **Day 3**<br>07 Des 2026 | **Analysis / Requirements** | • Mengidentifikasi kebutuhan fungsional & ID spesifikasi<br>• Menentukan kebutuhan nonfungsional aplikasi<br>• Mendokumentasikan kebutuhan aplikasi | Dokumen Spesifikasi Kebutuhan Perangkat Lunak (`SRS.md`) |
| **Day 4**<br>08 Des 2026 | **System & CLI Design** | • Merancang struktur folder & skema data lokal<br>• Merancang sintaks *command*, *subcommand*, & *flags*<br>• Menyepakati kontrak fungsi internal & standar *exit code* | Dokumen Desain Sistem & Spesifikasi CLI (`docs/04_design.md`) |
| **Day 5**<br>09 Des 2026 | **Implementation**<br>*(Core CRUD)* | • Setup `pyproject.toml` & *argument parser* CLI<br>• Implementasi *Storage Manager* (baca/tulis lokal)<br>• Implementasi & integrasi perintah dasar `add` dan `list` | Aplikasi CLI berjalan untuk menambah dan menampilkan tugas |
| **Day 6**<br>10 Des 2026 | **Implementation**<br>*(Secondary & UX)* | • Implementasi & integrasi `done`, `edit`, `delete`, dan `clear`<br>• Penambahan fitur filter, *sorting*, & *prompt* konfirmasi<br>• Implementasi *error handling* terpusat & *Code Review* | Seluruh fitur fungsional terintegrasi di *branch* utama |
| **Day 7**<br>11 Des 2026 | **Testing & QA** | • Penulisan *unit test* (`pytest`) untuk modul inti<br>• Pengujian integrasi CLI, *edge case*, & lintas OS/shell<br>• Pencatatan dan perbaikan *bug* (*bug fixing* & *refactoring*) | Laporan hasil pengujian & kode bebas *bug* kritis |
| **Day 8**<br>12 Des 2026 | **Packaging & Release** | • Konfigurasi *packaging* & uji coba instalasi lokal<br>• Penyusunan `README.md` (panduan instalasi & contoh perintah)<br>• Pembuatan rilis `v1.0.0`, demo akhir, & penutupan *board* | Rilis stabil `v1.0.0` di GitHub & dokumentasi lengkap |

## Pembagian Tugas

Untuk meminimalkan konflik kode (*merge conflict*) dan memastikan pekerjaan berjalan paralel, tanggung jawab dibagi menjadi dua domain utama yang terpisah secara arsitektural, ditambah tanggung jawab kolaboratif.

### A. Sheila — Core Logic & Data Layer (`[Core]`)
Bertanggung jawab penuh atas logika bisnis internal, struktur data, dan integritas penyimpanan lokal.
* **Perancangan Data & Arsitektur Internal:** Menentukan skema atribut tugas (`id`, `title`, `priority`, `due_date`, `status`, `created_at`) serta struktur folder modul inti (`models.py`, `storage.py`, `service.py`).
* **Manajemen Penyimpanan (Storage Manager):** Mengimplementasikan operasi inisialisasi direktori, pembacaan (*load*), dan penulisan (*save*) data ke file lokal (JSON/SQLite) secara aman.
* **Implementasi Logika Bisnis (CRUD & Filtering):** Membangun fungsi penambahan (`add`), pengambilan daftar (`list`), pembaruan (`edit`), perubahan status (`done`), penghapusan (`delete`/`clear`), serta logika filter dan pengurutan (*sorting*).
* **Pengujian Unit (Unit Testing):** Menyusun dan menjalankan *unit test* menggunakan `pytest` untuk memastikan fungsi logika dan manipulasi data berjalan akurat.
* **Manajemen Rilis:** Melakukan *tagging* versi rilis (`v1.0.0`) dan menyusun *release notes* di GitHub.

### B. Darwisy — CLI Interface, Parser & Packaging (`[CLI]`)
Bertanggung jawab penuh atas interaksi pengguna di terminal, *parsing* argumen, tampilan output, dan distribusi aplikasi.
* **Perancangan & Implementasi Command Parser:** Merancang sintaks perintah (`add`, `list`, `done`, `edit`, `delete`, `clear`), *subcommand*, serta *flags* (`--help`, `--version`, `--priority`, `--status`, `--force`) menggunakan *library* CLI (`Typer` atau `argparse`).
* **Antarmuka & Pengalaman Terminal (Terminal UX):** Merancang format output tabel ASCII yang rapi, pewarnaan status, *prompt* konfirmasi interaktif (`y/N`), serta standar pesan *error* (`stderr`) dan *exit code*.
* **Setup Proyek & Packaging:** Mengonfigurasi `pyproject.toml`, *virtual environment*, dan memastikan aplikasi dapat diinstal secara lokal/global melalui `pip install .`.
* **Pengujian Integrasi & Lintas Lingkungan:** Menguji seluruh kombinasi argumen CLI, *edge case* input pengguna, serta kompatibilitas tampilan di berbagai sistem operasi dan *shell* (Bash/Zsh/PowerShell).

### C. Tanggung Jawab Bersama (`[Shared]`)
* **Perencanaan & Analisis Awal:** Penyusunan konsep, ruang lingkup, pembagian tugas, timeline, serta identifikasi kebutuhan fungsional dan nonfungsional (Day 1 – Day 3).
* **Sinkronisasi Kontrak Antarmuka:** Menyepakati *function signature* antara lapisan `[CLI]` dan `[Core]` agar integrasi berjalan lancar (Day 4).
* **Code Review & Quality Control:** Saling memeriksa kode melalui *Pull Request* sebelum digabungkan ke *branch* utama (`main`), menangani *bug fixing*, serta menyusun dokumentasi akhir (`README.md`).
