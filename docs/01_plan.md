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
| **Day 3**<br>07 Des 2026 | **Analysis / Requirements** | • Mengidentifikasi kebutuhan fungsional & ID spesifikasi<br>• Menentukan kebutuhan nonfungsional aplikasi<br>• Mendokumentasikan kebutuhan aplikasi | Dokumen Spesifikasi Kebutuhan Perangkat Lunak (`Docs\SRS.md`) |
| **Day 4**<br>08 Des 2026 | **Use Case** | • Mengidentifikasi Use Case Aplikasi<br>• Membuat Use Case Diagram<br>• Menyusun Deskripsi setiap Use Case<br>• Review dan Finalisasi Use Case | Dokumen Use Case Diagram, Dokumen Spesifikasi kebutuhan perangkat lunak (`Docs\SRS.md`) |
| **Day 5**<br>09 Des 2026 | **System & CLI Design** | • Menentukan desain perintah CLI<br>• Menentukan format dan struktur penyimpanan data<br>• Menentukan struktur dan fungsi kode<br>• Review dan validasi desain aplikasi<br> | Dokumen Desain Sistem & Spesifikasi CLI (`docs/04_design.md`) |
| **Day 6**<br>10 Des 2026 | **Implementation**<br>*(Core CRUD)* | • Mengimplementasikan struktur dasar aplikasi<br>• Mengimplementasikan Penyimpanan dan Pemuatan data JSON<br>• Mengimplementasikan fitur tambah tugas<br>• Mengimplmentasikan Fitur lihat daftar tugasi<br> | Aplikasi CLI berjalan untuk menambah dan menampilkan tugas |
| **Day 7**<br>11 Des 2026 | **Implementation**<br>*(Secondary)* | • Mengimplementasikan fitur edit tugas<br>• Mengimplementasikan fitur tandai tugas selesai<br>• Mengimplementasikan fitur hapus tugas<br>• Mengimplementasikan fitur cari tugas<br> | Fitur  utama seperti edit tugas, tandai tugas selesai, hapus, dan cari tugas bekerja sebagaimana mestinya. |
| **Day 8**<br>12 Des 2026 | **Testing & QA** | • Menyusun Test Cases Berdasarkan Requirementsl<br>• Menguji Fungsi Aplikasi<br>• Menguji Validasi Input dan Edge Cases<br>• Memperbaiki bug berdasarkan hasil pengujian<br> | Aplikasi matang dan siap digunakan |
| **Day 9**<br>13 Des 2026 | **Final Review** | • Melakukan final review aplikasi<br>• Menyusun `README.md` dan petunjuk penggunaan<br>• Menyiapkan slide presentasi proyek<br>• Melakukan final check dan persiapan pengumpulan | Dokumentasi lengkap dan siap dikumpulkan |


## Pembagian Tugas

Untuk meminimalkan konflik kode (*merge conflict*) dan memastikan pekerjaan berjalan paralel, tanggung jawab dibagi menjadi dua domain utama yang terpisah secara arsitektural, ditambah tanggung jawab kolaboratif.

### A. Sheila — Core Logic, Data & Analisis Sistem (`[Core]`)
Bertanggung jawab penuh atas pemodelan sistem, logika bisnis internal, integritas penyimpanan data JSON, dan pengujian fungsional inti.
* **Analisis Kebutuhan & Pemodelan Use Case (Day 3 – Day 4):** Mengidentifikasi kebutuhan fungsional beserta ID spesifikasinya (`Docs\SRS.md`), merancang *Use Case Diagram*, serta menyusun deskripsi detail untuk setiap *use case*.
* **Perancangan Data & Struktur Fungsi Internal (Day 5):** Menentukan format dan skema penyimpanan data JSON serta merancang struktur dan fungsi kode inti (*storage* dan *service*) dalam dokumen desain (`docs/04_design.md`).
* **Implementasi Penyimpanan & Fitur Inti (Day 6):** Mengimplementasikan mekanisme penyimpanan dan pemuatan data JSON serta logika bisnis untuk fitur **tambah tugas** dan **lihat daftar tugas**.
* **Implementasi Fitur Sekunder (Day 7):** Mengimplementasikan logika bisnis untuk fitur **edit tugas** dan **cari tugas** (pencarian/filter data JSON).
* **Pengujian Fungsi Aplikasi (Day 8):** Menyusun *test cases* berdasarkan dokumen *requirements* (`Docs\SRS.md`) dan menguji kebenaran seluruh fungsi inti serta manipulasi data.
* **Dokumentasi Teknis & Slide Presentasi (Day 9):** Menyusun materi arsitektur sistem, alur *use case*, dan struktur data untuk **slide presentasi proyek**.

### B. Darwisy— CLI Interface, Parser & Dokumentasi Pengguna (`[CLI]`)
Bertanggung jawab penuh atas spesifikasi nonfungsional, interaksi pengguna di terminal, *parsing* argumen perintah, dan validasi input.
* **Spesifikasi Nonfungsional & Dokumentasi Kebutuhan (Day 3 – Day 4):** Menentukan kebutuhan nonfungsional aplikasi, menyusun dokumen spesifikasi kebutuhan (`Docs\SRS.md`), serta mendokumentasikan hasil finalisasi *use case*.
* **Perancangan Desain Perintah CLI (Day 5):** Menentukan sintaks perintah CLI, *subcommand*, argumen, dan format tampilan output terminal pada dokumen desain (`docs/04_design.md`).
* **Implementasi Struktur Dasar & Antarmuka CRUD Utama (Day 6):** Mengimplementasikan struktur dasar aplikasi CLI (*entry point* & *command parser*) serta menghubungkan antarmuka terminal untuk fitur **tambah tugas** dan **lihat daftar tugas**.
* **Implementasi Antarmuka Fitur Sekunder (Day 7):** Menghubungkan perintah CLI dan tampilan terminal untuk fitur **tandai tugas selesai** dan **hapus tugas** (termasuk konfirmasi/validasi argumen).
* **Pengujian Validasi Input & Edge Cases (Day 8):** Menguji ketahanan aplikasi terhadap input tidak valid, argumen kosong, dan *edge cases* di terminal.
* **Panduan Pengguna (`README.md`) (Day 9):** Menyusun `README.md` lengkap berisi cara instalasi, petunjuk penggunaan setiap perintah CLI, dan contoh output.

### C. Tanggung Jawab Bersama (`[Shared]`)
* **Inisialisasi & Perencanaan Proyek (Day 1 – Day 2):** Menyiapkan repositori GitHub, GitHub Project Board, menentukan ruang lingkup/metodologi, menetapkan pembagian tugas, menyusun timeline, dan memfinalisasi `docs/01_plan.md`.
* **Review & Validasi Desain (Day 4 – Day 5):** Melakukan *review* dan finalisasi *Use Case* serta menyepakati kontrak fungsi antara lapisan `[CLI]` dan `[Core]` dalam `docs/04_design.md`.
* **Perbaikan Bug & Final Check (Day 8 – Day 9):** Melakukan *bug fixing* berdasarkan hasil pengujian, menjalankan *final review* aplikasi secara menyeluruh, melengkapi slide presentasi, dan melakukan pengecekan akhir sebelum pengumpulan.