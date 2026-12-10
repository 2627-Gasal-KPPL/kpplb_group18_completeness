# MyList.CLI

## Konsep Proyek

MyList.CLI adalah aplikasi to-do list yang dijalankan lewat terminal dan dibuat dengan Python. Aplikasi ini membantu mahasiswa mencatat dan mengecek tugas supaya tidak lupa.

## Permasalahan

Menurut Shatz (2026), sekitar 72,3% mahasiswa melaporkan mengalami perilaku menunda pekerjaan (*procrastination*) dalam 12 bulan terakhir. Selain itu, penelitian Ramadhani et al. (2026) mengidentifikasi beberapa faktor yang berkontribusi terhadap *academic procrastination*, seperti ketakutan terhadap kegagalan (*fear of failure*), perfeksionisme (*perfectionism*), dan kesulitan dalam mengelola emosi (*emotional regulation*). Penelitian tersebut juga menunjukkan bahwa penggunaan teknologi, seperti digital planning tools, berpotensi membantu mahasiswa dalam mengelola waktu dan mengorganisasi aktivitas akademik. Oleh karena itu, MyList.CLI dikembangkan sebagai aplikasi sederhana yang membantu mahasiswa mencatat, mengorganisasi, dan memantau tugas-tugas mereka agar lebih terstruktur dan tidak terlewat.

## Pengguna

Target pengguna aplikasi MyList.CLI adalah mahasiswa yang memiliki berbagai aktivitas, mulai dari perkuliahan, organisasi, hingga kegiatan pengembangan diri. Setiap aktivitas tersebut memiliki tugas dan tanggung jawab masing-masing. Namun, informasi mengenai berbagai kegiatan tersebut sering kali tersebar di berbagai tempat dan tidak terpusat. Kondisi ini dapat menyebabkan mahasiswa melewatkan agenda maupun tugas yang seharusnya diselesaikan.

## Ruang Lingkup

### Fitur yang Dibuat (In Scope)

1. **Tambah tugas**: pengguna dapat menambahkan tugas baru dengan mengisi judul, prioritas (*priority*), dan tenggat waktu (*due date*).
2. **Lihat tugas**: pengguna dapat melihat semua tugas beserta status, prioritas, dan tenggat waktunya.
3. **Edit tugas**: pengguna dapat mengubah judul, prioritas, atau tenggat waktu tugas yang sudah tersimpan dengan memasukkan nomor tugas.
4. **Tandai selesai**: pengguna dapat menandai tugas sebagai selesai dengan memasukkan nomornya.
5. **Hapus tugas**: pengguna dapat menghapus tugas dengan memasukkan nomornya.
6. **Cari tugas**: pengguna dapat mencari tugas menggunakan kata kunci dari judul.
7. **Filter tugas**: pengguna dapat menyaring daftar tugas berdasarkan status dan prioritas.
8. **Penyimpanan data**: tugas disimpan dalam file JSON lokal dan dimuat kembali saat aplikasi dijalankan.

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
| **Day 7**<br>11 Des 2026 | **Implementation**<br>*(Additional Features)* | • Mengimplementasikan fitur edit tugas<br>• Mengimplementasikan fitur tandai tugas sebagai selesai<br>• Mengimplementasikan fitur hapus tugas<br>• Mengimplementasikan fitur pencarian tugas<br>• Mengimplementasikan fitur filter tugas berdasarkan status dan prioritas | Seluruh fitur lanjutan, seperti edit, tandai selesai, hapus, pencarian, dan filter tugas, dapat digunakan sesuai kebutuhan |
| **Day 8**<br>12 Des 2026 | **Testing** | • Menyusun *test case* berdasarkan requirements<br>• Menguji fungsionalitas seluruh fitur aplikasi<br>• Menguji fitur pencarian dan filter berdasarkan status serta prioritas<br>• Menguji validasi input dan kondisi khusus (*edge cases*)<br>• Memperbaiki bug berdasarkan hasil pengujian | Hasil pengujian seluruh fitur terdokumentasi dan bug yang ditemukan telah ditangani |
| **Day 9**<br>13 Des 2026 | **Finalization** | • Melakukan final review aplikasi<br>• Menyusun `README.md` dan petunjuk penggunaan<br>• Menyiapkan slide presentasi proyek<br>• Melakukan final check dan persiapan pengumpulan | Dokumentasi lengkap dan siap dikumpulkan |


## Pembagian Tugas

Untuk meminimalkan konflik kode (*merge conflict*) dan memastikan pekerjaan berjalan paralel, tanggung jawab dibagi menjadi dua domain utama yang terpisah secara arsitektural, ditambah tanggung jawab kolaboratif.
### A. Sheila — CLI Interface, Desain Perintah & Arsitektur Kode (`[CLI & Architecture]`)
- **Inisialisasi & Perencanaan Awal (Day 1–Day 2):** Melakukan inisialisasi repositori dan konfigurasi manajemen proyek, menyiapkan GitHub Project Board, serta menentukan konsep dan ruang lingkup aplikasi (Day 1), kemudian mendokumentasikan rencana proyek (`docs/01_plan.md`) serta melakukan *review* dan finalisasi perencanaan (Day 2).
- **Analisis Kebutuhan Fungsional & Deskripsi Use Case (Day 3–Day 4):** Mengidentifikasi kebutuhan fungsional beserta ID spesifikasinya pada `docs/02_requirements.md` (Day 3), kemudian menyusun deskripsi detail setiap *use case* (skenario utama & alternatif) pada `docs/03_use_case/use_cases.md` (Day 4).
- **Perancangan Desain Perintah CLI & Struktur Kode (Day 5):** Menentukan desain sintaks perintah CLI (*subcommand*, argumen/*flags*, standar output & *exit codes*) serta merancang struktur folder dan fungsi kode aplikasi pada dokumen desain (`docs/04_design.md`).
- **Implementasi Struktur Dasar Aplikasi (Day 6):** Mengimplementasikan struktur dasar aplikasi CLI, meliputi *entry point*, *command parser* dan *dispatcher* perintah, *prompt loop* interaktif, perintah bantuan (`help`) dan keluar (`exit`), serta *error handling* terpusat untuk perintah tidak dikenal dan input tidak valid.
- **Implementasi Fitur Lanjutan — Penghapusan, Pencarian & Filter (Day 7):** Mengimplementasikan logika bisnis beserta antarmuka CLI untuk fitur **hapus tugas** (termasuk konfirmasi interaktif) dan **cari tugas** (pencarian kata kunci serta filter status/prioritas).
- **Pengujian Validasi Input & Edge Cases (Day 8):** Menyusun skenario pengujian dan menguji ketahanan aplikasi terhadap input tidak valid, argumen kosong, nomor tugas tidak ditemukan, dan karakter khusus.

### B. Darwisy — Data Storage, Pemodelan Diagram & Fitur Mutasi (`[Storage & Logic]`)
- **Identifikasi Masalah & Penyusunan Jadwal (Day 1–Day 2):** Mengidentifikasi permasalahan, target pengguna, serta menetapkan metodologi pengembangan perangkat lunak (Day 1), kemudian menetapkan pembagian tugas tim dan menyusun *timeline* pengerjaan proyek secara rinci pada `docs/01_plan.md` (Day 2).
- **Spesifikasi Nonfungsional & Diagram Use Case (Day 3–Day 4):** Menentukan kebutuhan nonfungsional aplikasi dan melengkapi struktur dokumen spesifikasi kebutuhan pada `docs/02_requirements.md` (Day 3), kemudian mengidentifikasi daftar *use case* dan merancang *Use Case Diagram* (`docs/03_use_case/use_case_diagram.jpg`) (Day 4).
- **Perancangan Format & Struktur Penyimpanan Data (Day 5):** Menentukan format, skema atribut tugas (`title`, `priority`, `due_date`, `status`, `created_at`), serta mekanisme penyimpanan data JSON dalam dokumen desain (`docs/04_design.md`).
- **Implementasi Penyimpanan JSON, Fitur Tambah Tugas & Lihat Daftar Tugas (Day 6):** Mengimplementasikan modul penyimpanan dan pemuatan data JSON (inisialisasi file otomatis, operasi *save* & *load*, penanganan file kosong/korup), serta mengembangkan logika dan antarmuka perintah CLI untuk fitur **tambah tugas** dan **lihat daftar tugas** (termasuk format tampilan tabel daftar tugas).
- **Implementasi Fitur Lanjutan — Pembaruan & Status Tugas (Day 7):** Mengimplementasikan logika bisnis beserta antarmuka perintah CLI untuk fitur **edit tugas** dan **tandai tugas selesai**, termasuk validasi perubahan data sebelum disimpan kembali ke file JSON.
- **Pengujian Fungsional Aplikasi (Day 8):** Menyusun *test cases* berdasarkan dokumen kebutuhan aplikasi (`docs/02_requirements.md`) serta menguji kesesuaian seluruh fitur dan integritas pengolahan data dengan spesifikasi yang telah ditentukan.

### C. Tanggung Jawab Bersama (`[Shared]`)
- **Review & Sinkronisasi Antar Fase (Day 2–Day 5):** Melakukan *review* dokumen perencanaan, dokumen spesifikasi kebutuhan, dan *use case*, serta menyepakati kontrak fungsi antara lapisan CLI (`Sheila`) dan lapisan penyimpanan JSON (`Darwisy`) pada tahap desain.
- **Integrasi Kode & Perbaikan Bug (Day 6–Day 8):** Saling melakukan *Pull Request review* sebelum menggabungkan kode ke *branch* utama serta melakukan *bug fixing* berdasarkan hasil pengujian fungsional maupun *edge cases*.
- **Dokumentasi Akhir, Presentasi & Final Review (Day 9):** Menyusun `README.md` beserta petunjuk instalasi dan penggunaan aplikasi, menyiapkan slide presentasi proyek, melakukan *final review* aplikasi secara menyeluruh, dan menjalankan *final check* sebelum pengumpulan.

## Referensi

1. Ramadhani, E., Setiyosari, P., Indreswari, H., Setiyowati, A. J., & Putri, R. D. (2026). Academic procrastination: A systematic review of causal factors and interventions. *Journal of Behavioral and Cognitive Therapy, 36*(1), 100552. https://doi.org/10.1016/j.jbct.2025.100552

2. Shatz, I. (2026). Procrastination among US college students: Prevalence and impact relative to common health and life issues. *PLOS ONE, 21*(10), e0357714. https://doi.org/10.1371/journal.pone.0357714
