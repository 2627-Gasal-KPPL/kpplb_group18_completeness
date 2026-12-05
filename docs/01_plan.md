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