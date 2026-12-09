# Dokumen Desain Sistem MyList.CLI

## 1. Rancangan Perintah CLI (*Command Line Interface*)

Bagian ini menjelaskan rancangan perintah CLI yang digunakan pengguna untuk berinteraksi dengan aplikasi **MyList.CLI**, meliputi model interaksi terminal, daftar perintah, format input, aturan validasi, serta contoh penggunaan dan keluaran setiap perintah.

---

### 1.1 Model Interaksi & Konvensi Sintaks

MyList.CLI dijalankan melalui terminal sebagai aplikasi CLI interaktif (*command prompt loop*) dengan *prompt* `mylist> `. Pengguna mengetikkan perintah beserta argumen atau *flag* yang diperlukan, dan aplikasi memproses perintah tersebut hingga pengguna menjalankan perintah keluar (`exit` atau `quit`).

#### Konvensi Penulisan Sintaks
- `<argumen>` : Argumen wajib (*required*).
- `[argumen]` : Argumen atau opsi tambahan (*optional*).
- `"teks"` : Nilai teks yang mengandung spasi (seperti judul tugas atau kata kunci lebih dari satu kata) **wajib diapit tanda kutip ganda** (`"`).
- `nomor` : Nomor urut tugas pada daftar (bilangan bulat positif dimulai dari `1`).

---

### 1.2 Ringkasan Daftar Perintah CLI

| Perintah | Alias | Fungsi | Kebutuhan / Use Case |
| :--- | :--- | :--- | :--- |
| `add` | - | Menambahkan tugas baru (judul, prioritas, tenggat waktu). | FR1, FR8, FR9 / UC-01 |
| `list` | `ls` | Menampilkan seluruh daftar tugas dalam bentuk tabel. | FR2 / UC-02 |
| `edit` | - | Mengedit judul, prioritas, atau tenggat waktu tugas berdasarkan nomor. | FR3, FR8 / UC-03 |
| `done` | - | Menandai tugas sebagai `selesai` berdasarkan nomor. | FR4, FR8 / UC-04 |
| `delete` | `del`, `rm` | Menghapus tugas dari daftar berdasarkan nomor. | FR5, FR8 / UC-05 |
| `search` | `find` | Mencari tugas berdasarkan kata kunci pada judul. | FR6 / UC-06 |
| `filter` | - | Menyaring daftar tugas berdasarkan status dan/atau prioritas. | FR7 / UC-07 |
| `help` | `?` | Menampilkan daftar perintah dan panduan singkat penggunaan. | NFR4 |
| `exit` | `quit` | Keluar dari aplikasi MyList.CLI. | - |

---

### 1.3 Spesifikasi Detail Perintah

#### 1. Menambahkan Tugas (`add`)
- **Fungsi**: Menambahkan tugas baru ke dalam daftar dengan judul, prioritas, dan tenggat waktu. Status awal otomatis diset menjadi `belum selesai` dan `created_at` dicatat otomatis oleh sistem (**FR1**, **FR9**, **UC-01**).
- **Format Input**:
  ```text
  add "<judul>" --priority <prioritas> --due <YYYY-MM-DD>
  ```
  - `<judul>` (`string`, wajib): Judul tugas, tidak boleh kosong atau hanya spasi.
  - `--priority` / `-p` (`string`, wajib): Nilai valid adalah `rendah`, `sedang`, atau `tinggi`.
  - `--due` / `-d` (`string`, wajib): Tenggat waktu dengan format `YYYY-MM-DD` dan merupakan tanggal kalender yang valid.
  - *Mode interaktif*: Jika pengguna hanya mengetik `add` tanpa argumen, sistem akan memandu pengguna mengisi judul, prioritas, dan tenggat waktu satu per satu.
- **Contoh Penggunaan**:
  ```text
  mylist> add "Kerjakan laporan KPPL" --priority tinggi --due 2026-12-12
  [OK] Tugas berhasil ditambahkan: "Kerjakan laporan KPPL" (Prioritas: tinggi, Tenggat: 2026-12-12)

  mylist> add "Beli buku catatan" -p rendah -d 2026-12-15
  [OK] Tugas berhasil ditambahkan: "Beli buku catatan" (Prioritas: rendah, Tenggat: 2026-12-15)
  ```
- **Contoh Penanganan Kesalahan**:
  ```text
  mylist> add "" -p tinggi -d 2026-12-12
  [ERROR] Judul tugas tidak boleh kosong.

  mylist> add "Belajar Python" -p darurat -d 2026-12-12
  [ERROR] Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi.

  mylist> add "Belajar Python" -p sedang -d 2026-02-30
  [ERROR] Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD.
  ```

---

#### 2. Melihat Daftar Tugas (`list`)
- **Fungsi**: Menampilkan seluruh tugas yang tersimpan dalam bentuk tabel rapi di terminal, mencakup nomor tugas, judul, status, prioritas, dan tenggat waktu (**FR2**, **NFR4**, **UC-02**).
- **Format Input**:
  ```text
  list
  ```
  *(Alias: `ls`)*
- **Contoh Penggunaan**:
  ```text
  mylist> list
  +----+-------------------------------+---------------+-----------+------------+
  | No | Judul                         | Status        | Prioritas | Tenggat    |
  +----+-------------------------------+---------------+-----------+------------+
  | 1  | Kerjakan laporan KPPL         | belum selesai | tinggi    | 2026-12-12 |
  | 2  | Beli buku catatan             | selesai       | rendah    | 2026-12-15 |
  +----+-------------------------------+---------------+-----------+------------+
  ```
- **Contoh Kondisi Kosong**:
  ```text
  mylist> list
  [INFO] Daftar tugas masih kosong.
  ```

---

#### 3. Mengedit Tugas (`edit`)
- **Fungsi**: Mengubah judul tugas (serta opsional mengubah prioritas atau tenggat waktu) berdasarkan nomor tugas yang tampil pada daftar (**FR3**, **UC-03**).
- **Format Input**:
  ```text
  edit <nomor> [--title "<judul_baru>"] [--priority <prioritas_baru>] [--due <YYYY-MM-DD>]
  ```
  - `<nomor>` (`integer`, wajib): Nomor urut tugas yang ingin diubah (mulai dari `1`).
  - `--title` / `-t` (`string`, opsional): Judul tugas baru (tidak boleh kosong).
  - `--priority` / `-p` (`string`, opsional): Prioritas baru (`rendah`, `sedang`, atau `tinggi`).
  - `--due` / `-d` (`string`, opsional): Tenggat waktu baru (`YYYY-MM-DD`).
  - Minimal satu *flag* perubahan harus diberikan.
- **Contoh Penggunaan**:
  ```text
  mylist> edit 1 --title "Finalisasi laporan KPPL"
  [OK] Tugas nomor 1 berhasil diperbarui.

  mylist> edit 1 -t "Finalisasi laporan KPPL" -p sedang -d 2026-12-13
  [OK] Tugas nomor 1 berhasil diperbarui.
  ```
- **Contoh Penanganan Kesalahan**:
  ```text
  mylist> edit 99 --title "Tugas baru"
  [ERROR] Tugas dengan nomor 99 tidak ditemukan.

  mylist> edit 1
  [ERROR] Tidak ada data yang diubah. Sertakan minimal satu opsi (--title, --priority, atau --due).
  ```

---

#### 4. Menandai Tugas Selesai (`done`)
- **Fungsi**: Mengubah status tugas menjadi `selesai` berdasarkan nomor tugas (**FR4**, **UC-04**).
- **Format Input**:
  ```text
  done <nomor>
  ```
  - `<nomor>` (`integer`, wajib): Nomor urut tugas yang akan ditandai selesai.
- **Contoh Penggunaan**:
  ```text
  mylist> done 1
  [OK] Tugas nomor 1 ("Finalisasi laporan KPPL") ditandai sebagai selesai.
  ```
- **Contoh Penanganan Kesalahan / Kondisi Khusus**:
  ```text
  mylist> done 1
  [INFO] Tugas nomor 1 sudah berstatus selesai.

  mylist> done 99
  [ERROR] Tugas dengan nomor 99 tidak ditemukan.
  ```

---

#### 5. Menghapus Tugas (`delete`)
- **Fungsi**: Menghapus tugas dari daftar dan menyusun ulang nomor urut tugas mulai dari `1` (**FR5**, **UC-05**).
- **Format Input**:
  ```text
  delete <nomor> [--force]
  ```
  *(Alias: `del`, `rm`)*
  - `<nomor>` (`integer`, wajib): Nomor urut tugas yang akan dihapus.
  - `--force` / `-f` (`flag`, opsional): Menghapus tugas langsung tanpa prompt konfirmasi `y/n`.
- **Contoh Penggunaan**:
  ```text
  mylist> delete 2
  Apakah Anda yakin ingin menghapus tugas "Beli buku catatan"? (y/n): y
  [OK] Tugas nomor 2 berhasil dihapus.

  mylist> delete 2 --force
  [OK] Tugas nomor 2 berhasil dihapus.
  ```
- **Contoh Penanganan Kesalahan**:
  ```text
  mylist> delete 99
  [ERROR] Tugas dengan nomor 99 tidak ditemukan.
  ```

---

#### 6. Mencari Tugas (`search`)
- **Fungsi**: Mencari tugas berdasarkan kata kunci pada judul secara *case-insensitive* dan mendukung pencocokan sebagian kata (*substring*), dengan tetap menampilkan nomor urut asli tugas pada daftar lengkap (**FR6**, **UC-06**).
- **Format Input**:
  ```text
  search "<kata_kunci>"
  ```
  *(Alias: `find`)*
  - `<kata_kunci>` (`string`, wajib): Kata kunci yang dicari pada judul tugas (tidak boleh kosong).
- **Contoh Penggunaan**:
  ```text
  mylist> search "laporan"
  +----+-------------------------+---------------+-----------+------------+
  | No | Judul                   | Status        | Prioritas | Tenggat    |
  +----+-------------------------+---------------+-----------+------------+
  | 1  | Finalisasi laporan KPPL | selesai       | sedang    | 2026-12-13 |
  +----+-------------------------+---------------+-----------+------------+
  ```
- **Contoh Tidak Ditemukan**:
  ```text
  mylist> search "olahraga"
  [INFO] Tugas dengan kata kunci "olahraga" tidak ditemukan.
  ```

---

#### 7. Memfilter Tugas (`filter`)
- **Fungsi**: Menyaring daftar tugas berdasarkan status, prioritas, atau kombinasi keduanya, dengan tetap mempertahankan nomor urut asli tugas pada daftar lengkap (**FR7**, **UC-07**).
- **Format Input**:
  ```text
  filter [--status "<status>"] [--priority <prioritas>]
  ```
  - `--status` / `-s` (`string`, opsional): `belum selesai` atau `selesai`.
  - `--priority` / `-p` (`string`, opsional): `rendah`, `sedang`, atau `tinggi`.
  - Minimal satu *flag* filter harus diberikan.
- **Contoh Penggunaan**:
  ```text
  mylist> filter --status "belum selesai" --priority tinggi
  +----+-----------------------+---------------+-----------+------------+
  | No | Judul                 | Status        | Prioritas | Tenggat    |
  +----+-----------------------+---------------+-----------+------------+
  | 3  | Persiapan presentasi  | belum selesai | tinggi    | 2026-12-13 |
  +----+-----------------------+---------------+-----------+------------+
  ```
- **Contoh Penanganan Kesalahan**:
  ```text
  mylist> filter --status aktif
  [ERROR] Status tidak valid. Gunakan: "belum selesai" atau "selesai".
  ```

---

#### 8. Bantuan (`help`)
- **Fungsi**: Menampilkan daftar perintah yang tersedia beserta deskripsi singkat dan format penggunaannya (**NFR4**).
- **Format Input**:
  ```text
  help [nama_perintah]
  ```
  *(Alias: `?`)*
- **Contoh Penggunaan**:
  ```text
  mylist> help
  Daftar Perintah MyList.CLI:
    add      Menambahkan tugas baru
    list     Menampilkan seluruh daftar tugas
    edit     Mengubah judul, prioritas, atau tenggat tugas
    done     Menandai tugas sebagai selesai
    delete   Menghapus tugas dari daftar
    search   Mencari tugas berdasarkan kata kunci judul
    filter   Menyaring tugas berdasarkan status/prioritas
    help     Menampilkan bantuan ini
    exit     Keluar dari aplikasi
  ```

---

#### 9. Keluar dari Aplikasi (`exit`)
- **Fungsi**: Menghentikan sesi interaktif dan menutup aplikasi **MyList.CLI** secara aman.
- **Format Input**:
  ```text
  exit
  ```
  *(Alias: `quit`)*
- **Contoh Penggunaan**:
  ```text
  mylist> exit
  Terima kasih telah menggunakan MyList.CLI. Sampai jumpa!
  ```

---

### 1.4 Standar Output & *Exit Codes*

Untuk menjaga konsistensi respons aplikasi di terminal (**NFR3**, **NFR4**):

1. **Prefix Pesan Terminal**:
   - `[OK]` : Operasi berhasil dijalankan (misal: tugas ditambah, diubah, ditandai selesai, atau dihapus).
   - `[INFO]` : Informasi kondisi netral (misal: daftar kosong, hasil pencarian tidak ditemukan, atau tugas sudah selesai).
   - `[ERROR]` : Kesalahan input pengguna, nomor tugas tidak ditemukan, atau kegagalan operasi (aplikasi tetap berjalan pada mode interaktif tanpa *crash*).
   - `[WARNING]` : Peringatan sistem (misal: file `data/tasks.json` rusak/korup sehingga operasi mutasi ditolak).

2. ***Exit Codes* Aplikasi**:
   - `0` : Aplikasi berhenti secara normal melalui perintah `exit` / `quit` (atau sinyal EOF `Ctrl+D`).
   - `1` : Terjadi kesalahan fatal sistem yang tidak dapat dipulihkan saat inisialisasi aplikasi.
   - `2` : Kesalahan sintaks argumen saat aplikasi dipanggil langsung dari shell (jika mendukung argumen CLI saat startup).

---

## 2. Rancangan Struktur Data dan Format Penyimpanan JSON

Bagian ini menjelaskan rancangan penyimpanan data lokal berbasis JSON untuk aplikasi **MyList.CLI**, meliputi pemilihan media penyimpanan, struktur data setiap tugas, skema atribut, format file JSON, serta mekanisme pemuatan (*load*) dan penyimpanan (*save*) data.

---

### 2.1 Media Penyimpanan Lokal

MyList.CLI menggunakan **file JSON lokal** (`.json`) sebagai media penyimpanan permanen (*persistent storage*) sesuai kebutuhan **FR8** dan **NFR2**.

- **Lokasi & Nama File**: `data/tasks.json` (relatif terhadap direktori kerja/proyek aplikasi, dikelola menggunakan modul standar Python `pathlib.Path` agar portabel di Windows maupun Linux sesuai **NFR5**).
- **Encoding**: `UTF-8` (`utf-8`).
- **Pustaka**: Menggunakan modul bawaan Python (`json`, `pathlib`) tanpa dependensi pihak ketiga (**NFR5**).
- **Alasan Pemilihan JSON**:
  1. Ringan dan tidak memerlukan server basis data terpisah.
  2. Terbaca langsung oleh manusia (*human-readable*) sehingga memudahkan inspeksi dan *debugging*.
  3. Terintegrasi langsung dengan tipe data bawaan Python (`list` dan `dict`).

---

### 2.2 Struktur Data Tugas

Setiap tugas direpresentasikan sebagai sebuah objek JSON (*dictionary* di Python), sedangkan keseluruhan daftar tugas disimpan dalam sebuah **array JSON** (*list* di Python).

#### Pertimbangan Nomor Tugas
Sesuai ketentuan pada `docs/02_requirements.md`, **nomor tugas** adalah urutan tugas pada daftar yang dimulai dari `1` dan disusun ulang secara otomatis apabila ada tugas yang dihapus. Oleh karena itu:
- Nomor tugas **tidak disimpan** sebagai atribut permanen di dalam file JSON.
- Nomor tugas dihitung secara dinamis saat aplikasi berjalan berdasarkan posisi indeks pada array (`nomor = indeks + 1`).

---

### 2.3 Skema Atribut Tugas

Setiap objek tugas memiliki **5 atribut wajib** sesuai spesifikasi kebutuhan fungsional (**FR1**, **FR4**, **FR9**):

| Atribut | Tipe Data (JSON / Python) | Wajib | Pengisian | Aturan & Format Validasi |
| :--- | :--- | :---: | :--- | :--- |
| `title` | `string` / `str` | Ya | Input pengguna | Tidak boleh kosong atau hanya berisi spasi (*whitespace*). |
| `priority` | `string` / `str` | Ya | Input pengguna | Hanya menerima nilai: `"rendah"`, `"sedang"`, atau `"tinggi"`. |
| `due_date` | `string` / `str` | Ya | Input pengguna | Format tanggal `YYYY-MM-DD` (contoh: `"2026-12-31"`), harus merupakan tanggal kalender yang valid. |
| `status` | `string` / `str` | Ya | Otomatis sistem | Hanya menerima nilai: `"belum selesai"` atau `"selesai"`. Nilai awal saat tugas dibuat adalah `"belum selesai"`. |
| `created_at` | `string` / `str` | Ya | Otomatis sistem | Format `YYYY-MM-DD HH:MM:SS` (contoh: `"2026-12-09 08:30:00"`). Diisi otomatis saat tugas dibuat dan tidak dapat diubah pengguna (**FR9**). |

---

### 2.4 Format Data JSON

File `data/tasks.json` menggunakan format **JSON Array of Objects** dengan indentasi `2` spasi (`indent=2`) dan `ensure_ascii=False`.

#### Contoh Kondisi Kosong (Belum Ada Tugas)
```json
[]
```

#### Contoh Kondisi Berisi Data Tugas
```json
[
  {
    "title": "Menyelesaikan dokumen desain MyList.CLI",
    "priority": "tinggi",
    "due_date": "2026-12-09",
    "status": "selesai",
    "created_at": "2026-12-09 08:15:00"
  },
  {
    "title": "Review Pull Request modul penyimpanan",
    "priority": "sedang",
    "due_date": "2026-12-10",
    "status": "belum selesai",
    "created_at": "2026-12-09 09:00:00"
  }
]
```

---

### 2.5 Mekanisme Pemuatan dan Penyimpanan Data

Operasi baca-tulis file JSON dipusatkan pada modul penyimpanan agar terpisah dari logika antarmuka CLI.

#### A. Mekanisme Pemuatan Data (`load_tasks`)
Dijalankan setiap kali aplikasi membutuhkan daftar tugas (melihat, menambah, mengedit, menandai selesai, menghapus, mencari, atau memfilter).

1. **Pengecekan Keberadaan File**:
   - Jika file `data/tasks.json` **belum ada** (**FR8**, **NFR2**):
     - Buat direktori `data/` jika belum tersedia (`mkdir(parents=True, exist_ok=True)`).
     - Buat file `data/tasks.json` baru berisi array kosong `[]`.
     - Kembalikan daftar kosong `[]`.
2. **Pembacaan dan Parsing JSON**:
   - Buka file dengan encoding `utf-8` dan baca isi menggunakan `json.load()`.
   - Validasi bahwa hasil parsing bertipe `list` dan setiap elemennya berupa `dict` yang memiliki kelima atribut wajib (`title`, `priority`, `due_date`, `status`, `created_at`).
3. **Penanganan File Rusak / Korup (**FR8**, **NFR3**)**:
   - Jika terjadi `json.JSONDecodeError`, struktur JSON bukan `list`, atau terjadi `OSError` saat membaca file:
     - Tampilkan pesan peringatan yang jelas di terminal bahwa file penyimpanan rusak atau tidak dapat dibaca.
     - **Jangan menimpa file lama** agar data asli tetap aman untuk diperiksa/dipulihkan pengguna.
     - Hentikan operasi mutasi pada sesi tersebut atau kembalikan sinyal gagal muat agar aplikasi tidak *crash* dan tidak menimpa data lama dengan list kosong.

#### B. Mekanisme Penyimpanan Data (`save_tasks`)
Dijalankan secara **otomatis** setiap kali terjadi perubahan data yang valid (**FR8**):
- Setelah **Tambah Tugas** berhasil (**FR1**).
- Setelah **Edit Tugas** berhasil (**FR3**).
- Setelah **Tandai Selesai** berhasil (**FR4**).
- Setelah **Hapus Tugas** berhasil (**FR5**).

**Langkah Penyimpanan:**
1. Pastikan direktori induk (`data/`) tersedia.
2. Tulis seluruh `list[dict]` tugas ke file `data/tasks.json` dengan opsi `indent=2` dan `ensure_ascii=False` menggunakan encoding `utf-8`.
3. Untuk mencegah file korup jika penulisan terhenti di tengah jalan, penulisan dapat dilakukan ke file sementara terlebih dahulu lalu dipindahkan (*replace*) ke `data/tasks.json`.
4. Jika terjadi kegagalan sistem berkas (`OSError`), tangkap pengecualian dan tampilkan pesan kesalahan yang jelas di terminal tanpa membuat aplikasi *crash* (**NFR3**).
