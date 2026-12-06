# MyList.CLI

## Konsep Proyek

MyList.CLI adalah aplikasi to-do list yang dijalankan lewat terminal dan dibuat dengan Python. Aplikasi ini membantu mahasiswa mencatat dan mengecek tugas supaya tidak lupa.

## Permasalahan

Menurut Shatz (2026), sekitar 72,3% mahasiswa melaporkan mengalami perilaku menunda pekerjaan (*procrastination*) dalam 12 bulan terakhir. Selain itu, penelitian Ramadhani et al. (2026) mengidentifikasi beberapa faktor yang berkontribusi terhadap *academic procrastination*, seperti ketakutan terhadap kegagalan (*fear of failure*), perfeksionisme (*perfectionism*), dan kesulitan dalam mengelola emosi (*emotional regulation*). Penelitian tersebut juga menunjukkan bahwa penggunaan teknologi, seperti digital planning tools, berpotensi membantu mahasiswa dalam mengelola waktu dan mengorganisasi aktivitas akademik. Oleh karena itu, MyList.CLI dikembangkan sebagai aplikasi sederhana yang membantu mahasiswa mencatat, mengorganisasi, dan memantau tugas-tugas mereka agar lebih terstruktur dan tidak terlewat.

## Pengguna

Target pengguna aplikasi MyList.CLI adalah mahasiswa yang memiliki berbagai aktivitas, mulai dari perkuliahan, organisasi, hingga kegiatan pengembangan diri. Setiap aktivitas tersebut memiliki tugas dan tanggung jawab masing-masing. Namun, informasi mengenai berbagai kegiatan tersebut sering kali tersebar di berbagai tempat dan tidak terpusat. Kondisi ini dapat menyebabkan mahasiswa melewatkan agenda maupun tugas yang seharusnya diselesaikan.

## Ruang Lingkup

### Fitur yang Dibuat (In Scope)

1. **Tambah tugas**: pengguna dapat menambahkan tugas baru dengan mengisi judul.
2. **Lihat tugas**: pengguna dapat melihat semua tugas beserta statusnya.
3. **Edit tugas**: pengguna dapat mengubah judul tugas yang sudah tersimpan dengan memasukkan nomor tugas dan judul baru.
4. **Tandai selesai**: pengguna dapat menandai tugas sebagai selesai dengan memasukkan nomornya.
5. **Hapus tugas**: pengguna dapat menghapus tugas dengan memasukkan nomornya.
6. **Cari tugas**: pengguna dapat mencari tugas menggunakan kata kunci dari judul.
7. **Penyimpanan data**: tugas disimpan dalam file JSON lokal dan dimuat kembali saat aplikasi dijalankan.

### Fitur yang Tidak Dibuat (Out of Scope)

1. Login dan registrasi pengguna.
2. Penyimpanan cloud atau sinkronisasi online.
3. Kolaborasi atau pemakaian oleh banyak pengguna.
4. Tampilan grafis.
5. Notifikasi pengingat otomatis.
6. Versi web maupun mobile.

## Metodologi Pengembangan

Pengembangan dari perangkat lunak ini menggunakan metodologi **Waterfall**. Metodologi ini dipilih karena ruang lingkup dan kebutuhan proyek telah ditentukan sejak awal serta kompleksitas aplikasi relatif kecil, sehingga perubahan kebutuhan selama proses pengembangan diperkirakan minim. Dengan metodologi ini, setiap tahap pengembangan dilakukan secara berurutan dan menjadi dasar bagi tahap berikutnya.

## Timeline

| Hari & Tanggal | Fase SDLC | Target Utama (Milestones) | Deliverable / Output |
| :--- | :--- | :--- | :--- |
| **Day 1**<br>05 Des 2026 | **Planning** | • Inisialisasi repositori & manajemen proyek<br>• Menyiapkan GitHub Project Board<br>• Menentukan konsep, ruang lingkup, masalah, target pengguna, & metodologi | Repositori GitHub aktif & Project Board terkonfigurasi |
| **Day 2**<br>06 Des 2026 | **Planning** | • Menetapkan pembagian tugas tim<br>• Menyusun timeline pengerjaan<br>• Mendokumentasikan & finalisasi rencana proyek | Dokumen Rencana Proyek (`docs/01_plan.md`) |
| **Day 3**<br>07 Des 2026 | **Requirements Analysis** | • Mengidentifikasi kebutuhan fungsional & ID spesifikasi<br>• Menentukan kebutuhan nonfungsional aplikasi<br>• Mendokumentasikan kebutuhan aplikasi | Dokumen Spesifikasi Kebutuhan Perangkat Lunak (`docs/02_requirements.md`) |
| **Day 4**<br>08 Des 2026 | **Use Case** | • Mengidentifikasi use case aplikasi<br>• Membuat use case diagram<br>• Menyusun deskripsi setiap use case<br>• Melakukan review dan finalisasi use case | Dokumen Use Case Diagram (`docs/03_use_case/use_case_diagram.png`) dan Dokumen Deskripsi Use Case (`docs/03_use_case/use_cases.md`) |
| **Day 5**<br>09 Des 2026 | **Design** | • Menentukan desain perintah CLI<br>• Menentukan format dan struktur penyimpanan data<br>• Menentukan struktur dan fungsi kode<br>• Review dan validasi desain aplikasi | Dokumen Desain Sistem & Spesifikasi CLI (`docs/04_design.md`) |
| **Day 6**<br>10 Des 2026 | **Implementation**<br>*(Core Features)* | • Mengimplementasikan struktur dasar aplikasi<br>• Mengimplementasikan mekanisme penyimpanan dan pemuatan data JSON<br>• Mengimplementasikan fitur tambah tugas<br>• Mengimplementasikan fitur lihat daftar tugas | Aplikasi CLI dapat dijalankan untuk menambahkan dan menampilkan tugas |
| **Day 7**<br>11 Des 2026 | **Implementation**<br>*(Additional Features)* | • Mengimplementasikan fitur edit tugas<br>• Mengimplementasikan fitur tandai tugas sebagai selesai<br>• Mengimplementasikan fitur hapus tugas<br>• Mengimplementasikan fitur pencarian tugas | Seluruh fitur lanjutan, seperti edit, tandai selesai, hapus, dan cari tugas, dapat digunakan sesuai kebutuhan |
| **Day 8**<br>12 Des 2026 | **Testing** | • Menyusun test case berdasarkan requirements<br>• Menguji fungsionalitas aplikasi<br>• Menguji validasi input dan kondisi khusus (*edge cases*)<br>• Memperbaiki bug berdasarkan hasil pengujian | Hasil pengujian terdokumentasi dan bug yang ditemukan telah ditangani |
| **Day 9**<br>13 Des 2026 | **Finalization** | • Melakukan final review aplikasi<br>• Menyusun `README.md` dan petunjuk penggunaan<br>• Menyiapkan slide presentasi proyek<br>• Melakukan final check dan persiapan pengumpulan | Dokumentasi lengkap dan siap dikumpulkan |


## Pembagian Tugas

Untuk meminimalkan konflik kode (*merge conflict*) dan memastikan pekerjaan berjalan paralel, tanggung jawab dibagi menjadi dua domain utama yang terpisah secara arsitektural, ditambah tanggung jawab kolaboratif.

### A. Sheila — Core Logic, Data & Analisis Sistem (`[Core]`)
Bertanggung jawab penuh atas pemodelan sistem, logika bisnis internal, integritas penyimpanan data JSON, dan pengujian fungsional inti.
* **Analisis Kebutuhan & Pemodelan Use Case (Day 3–Day 4):** Mengidentifikasi kebutuhan fungsional beserta ID spesifikasinya dan mendokumentasikan kebutuhan aplikasi dalam `docs/02_requirements.md` (Day 3), kemudian merancang *Use Case Diagram* (`docs/03_use_case/use_case_diagram.png`) serta menyusun deskripsi setiap *use case* (`docs/03_use_case/use_cases.md`) (Day 4).
* **Perancangan Data & Struktur Fungsi Internal (Day 5):** Menentukan format dan skema penyimpanan data JSON serta merancang struktur dan fungsi kode inti (*storage* dan *service*) dalam dokumen desain (`docs/04_design.md`).
* **Implementasi Penyimpanan & Fitur Inti (Day 6):** Mengimplementasikan mekanisme penyimpanan dan pemuatan data JSON serta logika bisnis untuk fitur **tambah tugas** dan **lihat daftar tugas**.
* **Implementasi Fitur Lanjutan (Day 7):** Mengimplementasikan logika bisnis untuk fitur **edit tugas**, **tandai tugas selesai**, **hapus tugas**, dan **cari tugas**, termasuk proses perubahan, penghapusan, serta pencarian data dalam penyimpanan JSON.
* **Pengujian Fungsional Aplikasi (Day 8):** Menyusun *test cases* berdasarkan dokumen kebutuhan aplikasi (`docs/02_requirements.md`) serta menguji kesesuaian seluruh fitur dan proses pengolahan data dengan kebutuhan yang telah ditentukan.
* **Dokumentasi Teknis & Slide Presentasi (Day 9):** Menyusun materi arsitektur sistem, alur *use case*, dan struktur data untuk **slide presentasi proyek**.

### B. Darwisy — CLI Interface, Parser & Dokumentasi Pengguna (`[CLI]`)
Bertanggung jawab penuh atas spesifikasi nonfungsional, interaksi pengguna di terminal, *parsing* argumen perintah, dan validasi input.
* **Spesifikasi Nonfungsional & Dokumentasi Kebutuhan (Day 3–Day 4):** Menentukan kebutuhan nonfungsional aplikasi dan membantu menyusun serta melengkapi dokumen spesifikasi kebutuhan (`docs/02_requirements.md`) pada Day 3, kemudian membantu proses review dan finalisasi dokumentasi use case pada Day 4.
* **Perancangan Desain Perintah CLI (Day 5):** Menentukan sintaks perintah CLI, *subcommand*, argumen, dan format tampilan output terminal pada dokumen desain (`docs/04_design.md`).
* **Implementasi Struktur Dasar & Antarmuka Fitur Inti (Day 6):** Mengimplementasikan struktur dasar aplikasi CLI (*entry point* & *command parser*) serta menghubungkan antarmuka terminal untuk fitur **tambah tugas** dan **lihat daftar tugas**.
* **Implementasi Antarmuka Fitur Lanjutan (Day 7):** Menghubungkan perintah CLI dan tampilan terminal untuk fitur **edit tugas**, **tandai tugas selesai**, **hapus tugas**, dan **cari tugas**, termasuk validasi argumen serta penanganan input pengguna.
* **Pengujian Validasi Input & Edge Cases (Day 8):** Menguji ketahanan aplikasi terhadap input tidak valid, argumen kosong, dan *edge cases* di terminal.
* **Panduan Pengguna (`README.md`) (Day 9):** Menyusun `README.md` yang berisi deskripsi aplikasi, prasyarat untuk menjalankan aplikasi, cara menjalankan program melalui terminal, petunjuk penggunaan setiap perintah CLI, dan contoh penggunaan beserta output.

### C. Tanggung Jawab Bersama (`[Shared]`)
* **Inisialisasi & Perencanaan Proyek (Day 1 – Day 2):** Menyiapkan repositori GitHub, GitHub Project Board, menentukan ruang lingkup/metodologi, menetapkan pembagian tugas, menyusun timeline, dan memfinalisasi `docs/01_plan.md`.
* **Review & Validasi Desain (Day 4 – Day 5):** Melakukan *review* dan finalisasi *Use Case* serta menyepakati kontrak fungsi antara lapisan `[CLI]` dan `[Core]` dalam `docs/04_design.md`.
* **Perbaikan Bug & Final Check (Day 8 – Day 9):** Melakukan *bug fixing* berdasarkan hasil pengujian, menjalankan *final review* aplikasi secara menyeluruh, melengkapi slide presentasi, dan melakukan pengecekan akhir sebelum pengumpulan.

## Referensi

1. Ramadhani, E., Setiyosari, P., Indreswari, H., Setiyowati, A. J., & Putri, R. D. (2026). Academic procrastination: A systematic review of causal factors and interventions. *Journal of Behavioral and Cognitive Therapy, 36*(1), 100552. https://doi.org/10.1016/j.jbct.2025.100552

2. Shatz, I. (2026). Procrastination among US college students: Prevalence and impact relative to common health and life issues. *PLOS ONE, 21*(10), e0357714. https://doi.org/10.1371/journal.pone.0357714