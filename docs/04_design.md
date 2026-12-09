# Dokumen Desain Sistem MyList.CLI

## Rancangan Perintah CLI (*Command Line Interface*)

Bagian ini menjelaskan rancangan perintah CLI yang digunakan pengguna untuk berinteraksi dengan aplikasi **MyList.CLI**, meliputi model interaksi terminal, daftar perintah, format input, aturan validasi, serta contoh penggunaan dan keluaran setiap perintah.

---

### Model Interaksi & Konvensi Sintaks

MyList.CLI dijalankan melalui terminal sebagai aplikasi CLI interaktif (*command prompt loop*) dengan *prompt* `mylist> `. Pengguna mengetikkan perintah beserta argumen atau *flag* yang diperlukan, dan aplikasi memproses perintah tersebut hingga pengguna menjalankan perintah keluar (`exit` atau `quit`).

#### Konvensi Penulisan Sintaks
- `<argumen>` : Argumen wajib (*required*).
- `[argumen]` : Argumen atau opsi tambahan (*optional*).
- `"teks"` : Nilai teks yang mengandung spasi (seperti judul tugas atau kata kunci lebih dari satu kata) **wajib diapit tanda kutip ganda** (`"`).
- `nomor` : Nomor urut tugas pada daftar (bilangan bulat positif dimulai dari `1`).

---

### Ringkasan Daftar Perintah CLI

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

### Spesifikasi Detail Perintah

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

### Standar Output & *Exit Codes*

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

## Rancangan Struktur Data dan Format Penyimpanan JSON

Bagian ini menjelaskan rancangan penyimpanan data lokal berbasis JSON untuk aplikasi **MyList.CLI**, meliputi pemilihan media penyimpanan, struktur data setiap tugas, skema atribut, format file JSON, serta mekanisme pemuatan (*load*) dan penyimpanan (*save*) data.

---

### Media Penyimpanan Lokal

MyList.CLI menggunakan **file JSON lokal** (`.json`) sebagai media penyimpanan permanen (*persistent storage*) sesuai kebutuhan **FR8** dan **NFR2**.

- **Lokasi & Nama File**: `data/tasks.json` (relatif pada root project, dikelola menggunakan modul standar Python `pathlib.Path` agar portabel di Windows maupun Linux sesuai **NFR5**).
- **Encoding**: `UTF-8` (`utf-8`).
- **Pustaka**: Menggunakan modul bawaan Python (`json`, `pathlib`) tanpa dependensi pihak ketiga (**NFR5**).
- **Alasan Pemilihan JSON**:
  1. Ringan dan tidak memerlukan server basis data terpisah.
  2. Terbaca langsung oleh manusia (*human-readable*) sehingga memudahkan inspeksi dan *debugging*.
  3. Terintegrasi langsung dengan tipe data bawaan Python (`list` dan `dict`).

---

### Struktur Data Tugas

Setiap tugas direpresentasikan sebagai sebuah objek JSON (*dictionary* di Python), sedangkan keseluruhan daftar tugas disimpan dalam sebuah **array JSON** (*list* di Python).

#### Pertimbangan Nomor Tugas
Sesuai ketentuan pada `docs/02_requirements.md`, **nomor tugas** adalah urutan tugas pada daftar yang dimulai dari `1` dan disusun ulang secara otomatis apabila ada tugas yang dihapus. Oleh karena itu:
- Nomor tugas **tidak disimpan** sebagai atribut permanen di dalam file JSON.
- Nomor tugas dihitung secara dinamis saat aplikasi berjalan berdasarkan posisi indeks pada array (`nomor = indeks + 1`).

---

### Skema Atribut Tugas

Setiap objek tugas memiliki **5 atribut wajib** sesuai spesifikasi kebutuhan fungsional (**FR1**, **FR4**, **FR9**):

| Atribut | Tipe Data (JSON / Python) | Wajib | Pengisian | Aturan & Format Validasi |
| :--- | :--- | :---: | :--- | :--- |
| `title` | `string` / `str` | Ya | Input pengguna | Tidak boleh kosong atau hanya berisi spasi (*whitespace*). |
| `priority` | `string` / `str` | Ya | Input pengguna | Hanya menerima nilai: `"rendah"`, `"sedang"`, atau `"tinggi"`. |
| `due_date` | `string` / `str` | Ya | Input pengguna | Format tanggal `YYYY-MM-DD` (contoh: `"2026-12-31"`), harus merupakan tanggal kalender yang valid. |
| `status` | `string` / `str` | Ya | Otomatis sistem | Hanya menerima nilai: `"belum selesai"` atau `"selesai"`. Nilai awal saat tugas dibuat adalah `"belum selesai"`. |
| `created_at` | `string` / `str` | Ya | Otomatis sistem | Format `YYYY-MM-DD HH:MM:SS` (contoh: `"2026-12-09 08:30:00"`). Diisi otomatis saat tugas dibuat dan tidak dapat diubah pengguna (**FR9**). |

---

### Format Data JSON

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

### Mekanisme Pemuatan dan Penyimpanan Data

Operasi baca-tulis file JSON dipusatkan pada modul penyimpanan agar terpisah dari logika antarmuka CLI.

#### A. Mekanisme Pemuatan Data (`load_tasks`)
Dijalankan satu kali saat aplikasi dijalankan, dan diulang oleh `ensure_storage_ready` jika sebelumnya gagal dimuat (file rusak). Setelah itu data dipakai dari memori (`AppState.tasks`).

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

## Rancangan Struktur Kode dan Daftar Fungsi

Bagian ini menjelaskan rancangan struktur file/modul aplikasi **MyList.CLI**, pembagian fungsi beserta tanggung jawabnya, serta keterkaitan setiap fungsi dengan ID kebutuhan fungsional (**FR**) dan non-fungsional (**NFR**). Rancangan ini menjadi acuan implementasi dan mengikuti rancangan perintah CLI serta format penyimpanan JSON pada bagian sebelumnya.

---

### Prinsip Perancangan

1. **Pemisahan tanggung jawab (*separation of concerns*)**: kode dibagi menjadi tiga layer: interface CLI (input/output terminal), logika tugas (aturan bisnis), dan penyimpanan (baca-tulis JSON). Logika tugas tidak boleh memanggil `print()` maupun `input()`, dan lapisan CLI tidak membaca/menulis file secara langsung.
2. **Fungsi bersifat sederhana dan dapat diuji**: fungsi pada layer logika menerima `list[dict]` sebagai parameter dan mengembalikan hasil, sehingga dapat diuji tanpa terminal dan tanpa file.
3. **Tanpa dependency pihak ketiga**: hanya modul bawaan Python (`json`, `pathlib`, `datetime`, `shlex`, `copy`, `os`, `sys`) sesuai **NFR5**. Target versi Python adalah 3.10+, sehingga *type hint* modern seperti `str | None` boleh dipakai.
4. **Penanganan kesalahan terpusat**: kesalahan input dan kegagalan operasi direpresentasikan sebagai *exception* khusus, lalu ditangkap pada layer CLI dan ditampilkan dengan prefix `[ERROR]` / `[WARNING]` tanpa membuat aplikasi *crash* (**NFR3**).

---

### Struktur File dan Modul

Seluruh kode program ditempatkan di dalam direktori `src/`, sedangkan dokumentasi tetap di `docs/`.

```text
kppl-final/
├── docs/
│   ├── 01_plan.md
│   ├── 02_requirements.md
│   ├── 03_use_case/
│   ├── 04_design.md
│   └── 05_testing.md
├── src/
│   ├── main.py              # Entry point aplikasi
│   └── mylist/
│       ├── __init__.py
│       ├── cli.py           # Prompt loop, parsing perintah, dispatcher
│       ├── commands.py      # Handler untuk setiap perintah CLI
│       ├── tasks.py         # Logika tugas (add, edit, done, delete, search, filter)
│       ├── storage.py       # Pemuatan & penyimpanan data JSON
│       ├── validators.py    # Validasi judul, prioritas, tanggal, status, nomor
│       ├── formatter.py     # Tabel & pesan terminal ([OK], [INFO], [ERROR], [WARNING])
│       └── errors.py        # Definisi exception khusus aplikasi
├── tests/
│   ├── test_tasks.py
│   ├── test_storage.py
│   └── test_validators.py
├── data/
│   └── tasks.json           # Penyimpanan data (dibuat otomatis jika belum ada)
├── .gitignore
└── README.md
```

Aplikasi dijalankan dari root project dengan perintah `python src/main.py`. Folder `data/` berada di root project (bukan di dalam `src/`) agar data pengguna terpisah dari kode program.

#### Tanggung Jawab Modul

| Modul | Layer | Tanggung Jawab | Boleh `print`/`input`? | Boleh akses file? |
| :--- | :--- | :--- | :---: | :---: |
| `main.py` | CLI | Memanggil `cli.run()` dan mengembalikan *exit code*. | Tidak | Tidak |
| `cli.py` | CLI | Menampilkan *prompt* `mylist> `, membaca input, memecah token, memanggil handler, menangani `EOF`/`Ctrl+C`. | Ya | Tidak |
| `commands.py` | CLI | Satu handler per perintah: memvalidasi argumen, memanggil `tasks.py` dan `storage.py`, lalu mencetak hasil. | Ya (via `formatter`) | Tidak (via `storage`) |
| `tasks.py` | Logika | Operasi inti atas daftar tugas (`list[dict]`). | Tidak | Tidak |
| `validators.py` | Logika | Memvalidasi dan menormalkan nilai input. | Tidak | Tidak |
| `storage.py` | Penyimpanan | Membaca dan menulis `data/tasks.json`. | Tidak | Ya |
| `formatter.py` | Presentasi | Membentuk teks tabel dan pesan dengan prefix. | Tidak (hanya mengembalikan `str`) | Tidak |
| `errors.py` | Umum | Kelas exception aplikasi. | Tidak | Tidak |

#### Alur Ketergantungan Antarmodul

```text
main.py
  └── cli.py
        └── commands.py
              ├── tasks.py ──── validators.py
              ├── storage.py ── errors.py
              └── formatter.py
```

Aturan: panah hanya menunjuk ke bawah. `tasks.py`, `validators.py`, dan `storage.py` tidak boleh mengimpor `cli.py` maupun `commands.py`.

---

### Exception Khusus (`errors.py`)

| Kelas | Dipicu Ketika | Ditampilkan Sebagai |
| :--- | :--- | :--- |
| `ValidationError(message)` | Input tidak valid (judul kosong, prioritas, tanggal, status, atau nomor tidak valid). | `[ERROR] <message>` |
| `TaskNotFoundError(number)` | Nomor tugas di luar rentang `1..jumlah tugas`. | `[ERROR] Tugas dengan nomor <n> tidak ditemukan.` |
| `StorageError(message)` | File JSON rusak, bukan `list`, atau `OSError` saat baca/tulis. | `[WARNING]` (gagal muat) atau `[ERROR]` (gagal simpan) |

`TaskNotFoundError` dan `ValidationError` merupakan turunan dari `MyListError` sehingga dapat ditangkap bersama di `cli.py`.

---

### Daftar Fungsi per Modul

#### 1. Modul Penyimpanan (`storage.py`)

| Fungsi | Parameter → Return | Tanggung Jawab | Requirement |
| :--- | :--- | :--- | :--- |
| `get_data_path()` | `() → Path` | Mengembalikan path `data/tasks.json` pada root project, dihitung dari lokasi `storage.py` (`Path(__file__).resolve().parents[2] / "data" / "tasks.json"`) sehingga tidak bergantung pada direktori kerja saat aplikasi dijalankan. Menggunakan `pathlib` agar portabel di Windows dan Linux. | FR8, NFR5 |
| `load_tasks()` | `() → list[dict]` | Memuat daftar tugas. Jika file belum ada: membuat direktori `data/` dan file berisi `[]`, lalu mengembalikan `[]`. Jika file rusak: melempar `StorageError` **tanpa menimpa file lama**. | FR8, NFR2, NFR3 |
| `save_tasks(tasks)` | `(list[dict]) → None` | Menulis seluruh tugas dengan `indent=2`, `ensure_ascii=False`, `utf-8`. Menulis ke file sementara (`tasks.json.tmp`) lalu `replace()` agar tidak korup. Melempar `StorageError` jika `OSError`. | FR8, NFR3 |
| `_validate_structure(data)` | `(Any) → None` | *(internal)* Memastikan data berupa `list` dan setiap elemen `dict` memiliki kelima atribut wajib (`title`, `priority`, `due_date`, `status`, `created_at`); selain itu melempar `StorageError`. | FR8, NFR3 |

#### 2. Modul Validasi (`validators.py`)

| Fungsi | Parameter → Return | Tanggung Jawab | Requirement |
| :--- | :--- | :--- | :--- |
| `validate_title(title)` | `(str) → str` | Memangkas spasi tepi; melempar `ValidationError` jika kosong/hanya spasi. Mengembalikan judul yang sudah dinormalkan. | FR1, FR3 |
| `validate_priority(value)` | `(str) → str` | Menerima `rendah`/`sedang`/`tinggi` (case-insensitive); selain itu `ValidationError`. | FR1, FR3, FR7 |
| `validate_due_date(value)` | `(str) → str` | Memastikan format `YYYY-MM-DD` dan tanggal kalender valid (mis. `2026-02-30` ditolak) dengan `datetime.strptime`. | FR1, FR3 |
| `validate_status(value)` | `(str) → str` | Menerima `belum selesai` atau `selesai`; selain itu `ValidationError`. | FR7 |
| `validate_task_number(raw, total)` | `(str, int) → int` | Mengonversi ke bilangan bulat positif dan memastikan `1 ≤ nomor ≤ total`; selain itu `ValidationError` atau `TaskNotFoundError`. | FR3, FR4, FR5 |
| `validate_keyword(keyword)` | `(str) → str` | Memastikan kata kunci tidak kosong. | FR6 |

#### 3. Modul Logika Tugas (`tasks.py`)

Semua fungsi pada modul ini murni terhadap `list[dict]`: tidak melakukan I/O dan tidak memanggil `storage`. Pemanggil (`commands.py`) bertanggung jawab memanggil `save_tasks()` setelah operasi mutasi berhasil.

| Fungsi | Parameter → Return | Tanggung Jawab | Requirement |
| :--- | :--- | :--- | :--- |
| `add_task(tasks, title, priority, due_date)` | `(list, str, str, str) → dict` | Memvalidasi input, membuat objek tugas dengan `status = "belum selesai"` dan `created_at` otomatis (`YYYY-MM-DD HH:MM:SS`), menambahkannya ke akhir `tasks`, dan mengembalikan objek tugas baru. | FR1, FR9 |
| `get_all_tasks(tasks)` | `(list) → list[tuple[int, dict]]` | Mengembalikan pasangan `(nomor, tugas)` dengan `nomor = indeks + 1`. | FR2 |
| `edit_task(tasks, number, title=None, priority=None, due_date=None)` | `(list, int, ...) → dict` | Mengubah atribut yang diberikan setelah divalidasi. Melempar `ValidationError` bila ketiga opsi bernilai `None`. `status` dan `created_at` tidak dapat diubah. | FR3 |
| `mark_done(tasks, number)` | `(list, int) → bool` | Mengubah `status` menjadi `selesai`. Mengembalikan `True` jika berubah, `False` jika sudah berstatus `selesai` (handler menampilkan `[INFO]`). | FR4 |
| `delete_task(tasks, number)` | `(list, int) → dict` | Menghapus tugas pada indeks `nomor - 1` dan mengembalikan tugas yang dihapus. Nomor otomatis tersusun ulang karena dihitung dari indeks. | FR5 |
| `search_tasks(tasks, keyword)` | `(list, str) → list[tuple[int, dict]]` | Pencarian *substring* pada `title` tanpa memperhatikan huruf besar-kecil (`casefold()`); mempertahankan nomor asli. | FR6 |
| `filter_tasks(tasks, status=None, priority=None)` | `(list, str\|None, str\|None) → list[tuple[int, dict]]` | Menyaring berdasarkan status dan/atau prioritas (kondisi AND); mempertahankan nomor asli. Melempar `ValidationError` bila kedua parameter `None`. | FR7 |
| `_now_timestamp()` | `() → str` | *(internal)* Mengembalikan waktu saat ini berformat `YYYY-MM-DD HH:MM:SS`. | FR9 |

#### 4. Modul Presentasi (`formatter.py`)

| Fungsi | Parameter → Return | Tanggung Jawab | Requirement |
| :--- | :--- | :--- | :--- |
| `format_table(rows)` | `(list[tuple[int, dict]]) → str` | Membentuk tabel ASCII dengan kolom `No`, `Judul`, `Status`, `Prioritas`, `Tenggat`; lebar kolom menyesuaikan isi terpanjang. | FR2, FR6, FR7, NFR4 |
| `msg_ok(text)` | `(str) → str` | Mengembalikan `"[OK] " + text`. | NFR3, NFR4 |
| `msg_info(text)` | `(str) → str` | Mengembalikan `"[INFO] " + text`. | NFR4 |
| `msg_error(text)` | `(str) → str` | Mengembalikan `"[ERROR] " + text`. | NFR3, NFR4 |
| `msg_warning(text)` | `(str) → str` | Mengembalikan `"[WARNING] " + text`. | NFR3, NFR4 |
| `format_help(command=None)` | `(str\|None) → str` | Menyusun teks bantuan seluruh perintah atau satu perintah tertentu. | NFR4 |

#### 5. Modul Handler Perintah (`commands.py`)

Setiap handler memiliki function signature seragam `handle_xxx(args: list[str], state: AppState) -> None`, dengan `AppState` menyimpan `tasks` (hasil muat) dan `storage_ok` (status keberhasilan muat). Pola umum handler **mutasi** (`add`, `edit`, `done`, `delete`):

```text
1. ensure_storage_ready(state)
     → jika storage_ok == False: coba load_tasks() ulang.
       Berhasil → pulihkan state (storage_ok = True), lanjut.
       Gagal    → tampilkan [WARNING], hentikan (file lama tidak ditimpa).
2. Parse & validasi argumen (argumen wajib yang kurang → ValidationError, mis. `done` tanpa nomor).
3. working = copy.deepcopy(state.tasks)      # salinan kerja
4. Panggil fungsi di tasks.py pada `working`.
5. save_tasks(working)
     → gagal  : StorageError, state.tasks TIDAK berubah (data sebelumnya dipertahankan).
     → berhasil: state.tasks = working.
6. Cetak pesan [OK] / [INFO].
(ValidationError / TaskNotFoundError / StorageError ditangkap di cli.py → [ERROR]/[WARNING])
```

Pola umum handler **baca** (`list`, `search`, `filter`): memanggil `ensure_storage_ready(state)` terlebih dahulu. Jika file masih rusak, handler menampilkan `[WARNING]` dan tidak menampilkan `[INFO] Daftar tugas masih kosong.`, agar pengguna tidak mengira datanya hilang.

Perintah selain `add` tidak memiliki mode interaktif: nomor tugas atau kata kunci wajib ditulis bersama perintah (mis. `done 1`), dan bila kurang sistem menampilkan `[ERROR]`. Langkah "sistem meminta pengguna memasukkan ..." pada *main flow* use case dipenuhi melalui argumen perintah tersebut.

Langkah 3–5 menjamin perilaku pada alur alternatif UC-01 A4, UC-03 A6, UC-04 A3, dan UC-05 A2: bila penyimpanan gagal, data sebelumnya (di memori maupun di file) tetap dipertahankan.

| Fungsi | Perintah | Tanggung Jawab | Requirement / UC |
| :--- | :--- | :--- | :--- |
| `handle_add(args, state)` | `add` | Mem-*parse* `--priority/-p` dan `--due/-d`; mendukung mode interaktif jika tanpa argumen (`_prompt_add_interactive()`); memanggil `add_task` pada salinan kerja lalu `save_tasks`. | FR1, FR8, FR9 / UC-01 |
| `handle_list(args, state)` | `list`, `ls` | Memanggil `get_all_tasks` dan mencetak tabel; jika kosong mencetak `[INFO] Daftar tugas masih kosong.` | FR2, NFR4 / UC-02 |
| `handle_edit(args, state)` | `edit` | Mem-*parse* nomor dan flag `--title/-t`, `--priority/-p`, `--due/-d`; memanggil `edit_task` lalu `save_tasks`. | FR3, FR8 / UC-03 |
| `handle_done(args, state)` | `done` | Memanggil `mark_done`; `[OK]` bila berubah, `[INFO]` bila sudah selesai; menyimpan bila berubah. | FR4, FR8 / UC-04 |
| `handle_delete(args, state)` | `delete`, `del`, `rm` | Mengonfirmasi `y/n` kecuali ada `--force/-f`; memanggil `delete_task` lalu `save_tasks`. | FR5, FR8 / UC-05 |
| `handle_search(args, state)` | `search`, `find` | Memanggil `search_tasks`; jika daftar tugas kosong mencetak `[INFO] Daftar tugas masih kosong.`; mencetak tabel atau `[INFO]` jika tidak ditemukan. | FR6 / UC-06 |
| `handle_filter(args, state)` | `filter` | Mem-*parse* `--status/-s` dan `--priority/-p`; memanggil `filter_tasks`; jika daftar tugas kosong mencetak `[INFO] Daftar tugas masih kosong.`; selain itu mencetak tabel atau `[INFO]` jika tidak ada yang cocok. | FR7 / UC-07 |
| `handle_help(args, state)` | `help`, `?` | Mencetak hasil `format_help`. | NFR4 |
| `handle_exit(args, state)` | `exit`, `quit` | Mencetak pesan perpisahan dan memberi sinyal berhenti ke *loop* (`return` kode `0`). | - |
| `_parse_flags(args, spec)` | *(internal)* | Memetakan flag panjang/pendek ke nilai, menolak flag tak dikenal dengan `ValidationError`. | NFR4 |
| `_confirm(prompt_text)` | *(internal)* | Mengajukan pertanyaan `y/n` dan mengembalikan `bool`. | FR5 |
| `ensure_storage_ready(state)` | *(internal)* | Bila `storage_ok == False`, mencoba `load_tasks()` ulang; bila masih gagal, melempar `StorageError` sehingga ditampilkan sebagai `[WARNING]`. Mewujudkan "menolak perubahan sampai file diperbaiki". | FR8, NFR3 / SP-01 A2 |

#### 6. Modul Interface CLI (`cli.py`)

| Fungsi | Parameter → Return | Tanggung Jawab | Requirement |
| :--- | :--- | :--- | :--- |
| `run()` | `() → int` | Menginisialisasi `AppState` (memanggil `load_tasks`; jika `StorageError` tampilkan `[WARNING]` dan set `storage_ok = False`), menjalankan *loop* `mylist> `, dan mengembalikan *exit code*. | FR8, NFR3 |
| `parse_line(line)` | `(str) → list[str]` | Memecah baris input menggunakan `shlex.split` sehingga teks berkutip ganda tetap utuh; kutip tidak seimbang menghasilkan `ValidationError`. | NFR4 |
| `dispatch(tokens, state)` | `(list[str], AppState) → bool` | Menerjemahkan perintah/alias ke handler melalui tabel `COMMANDS`; perintah tidak dikenal menampilkan `[ERROR]` dan saran `help`. Mengembalikan `False` bila aplikasi harus berhenti. | NFR4 |
| `handle_errors(exc)` | `(Exception) → None` | Mencetak pesan sesuai jenis exception; `KeyboardInterrupt` dan `EOFError` ditangani tanpa *crash*. | NFR3 |

Tabel mapping perintah dan alias (`COMMANDS`) didefinisikan sebagai *dictionary* tunggal:

```python
COMMANDS = {
    "add": handle_add,
    "list": handle_list,   "ls": handle_list,
    "edit": handle_edit,
    "done": handle_done,
    "delete": handle_delete, "del": handle_delete, "rm": handle_delete,
    "search": handle_search, "find": handle_search,
    "filter": handle_filter,
    "help": handle_help,   "?": handle_help,
    "exit": handle_exit,   "quit": handle_exit,
}
```

---

### Alur Eksekusi Contoh: `add "Belajar Python" -p sedang -d 2026-12-20`

```text
cli.run()
 └─ parse_line()            → ["add", "Belajar Python", "-p", "sedang", "-d", "2026-12-20"]
 └─ dispatch()              → handle_add()
      ├─ _parse_flags()
      ├─ tasks.add_task()   → validate_title / validate_priority / validate_due_date
      │                       + status "belum selesai" + created_at otomatis
      ├─ storage.save_tasks()  → tulis tasks.json.tmp → replace → tasks.json
      └─ formatter.msg_ok() → [OK] Tugas berhasil ditambahkan: ...
```

---

### Traceability Matrix Kebutuhan terhadap Fungsi

#### Kebutuhan Fungsional

| ID | Kebutuhan | Handler (`commands.py`) | Logika (`tasks.py`) | Pendukung |
| :--- | :--- | :--- | :--- | :--- |
| FR1 | Menambah tugas | `handle_add` | `add_task` | `validate_title`, `validate_priority`, `validate_due_date` |
| FR2 | Menampilkan daftar tugas | `handle_list` | `get_all_tasks` | `format_table` |
| FR3 | Mengedit tugas | `handle_edit` | `edit_task` | `validate_task_number`, `validate_title`, `validate_priority`, `validate_due_date` |
| FR4 | Menandai tugas selesai | `handle_done` | `mark_done` | `validate_task_number` |
| FR5 | Menghapus tugas | `handle_delete` | `delete_task` | `validate_task_number`, `_confirm` |
| FR6 | Mencari tugas | `handle_search` | `search_tasks` | `validate_keyword`, `format_table` |
| FR7 | Memfilter tugas | `handle_filter` | `filter_tasks` | `validate_status`, `validate_priority`, `format_table` |
| FR8 | Penyimpanan otomatis ke JSON | `handle_add`, `handle_edit`, `handle_done`, `handle_delete` | - | `load_tasks`, `save_tasks`, `_validate_structure`, `get_data_path` |
| FR9 | `created_at` otomatis | `handle_add` | `add_task`, `_now_timestamp` | - |

#### Use Case dan Proses Pendukung

| ID | Use Case / Proses | Handler | Fungsi Logika / Penyimpanan | Alur Alternatif yang Ditangani oleh |
| :--- | :--- | :--- | :--- | :--- |
| UC-01 | Menambahkan Tugas | `handle_add` | `add_task`, `save_tasks` | A1–A3: `validate_title`, `validate_priority`, `validate_due_date`; A4: `StorageError` + salinan kerja |
| UC-02 | Melihat Daftar Tugas | `handle_list` | `get_all_tasks`, `format_table` | A1: pesan `[INFO]` daftar kosong |
| UC-03 | Mengedit Tugas | `handle_edit` | `edit_task`, `save_tasks` | A1: `validate_task_number`; A2: `edit_task` (tanpa opsi); A3–A5: `validate_*`; A6: `StorageError` + salinan kerja |
| UC-04 | Menandai Tugas Selesai | `handle_done` | `mark_done`, `save_tasks` | A1: `validate_task_number`; A2: `mark_done` mengembalikan `False`; A3: `StorageError` + salinan kerja |
| UC-05 | Menghapus Tugas | `handle_delete` | `delete_task`, `save_tasks` | A1: `validate_task_number`; A2: `StorageError` + salinan kerja |
| UC-06 | Mencari Tugas | `handle_search` | `search_tasks`, `format_table` | A1: pesan `[INFO]` daftar kosong; A2: pesan `[INFO]` tidak ditemukan |
| UC-07 | Memfilter Tugas | `handle_filter` | `filter_tasks`, `format_table` | A1–A2: `validate_status`, `validate_priority`; A3: daftar kosong; A4: tidak ditemukan |
| SP-01 | Penyimpanan dan Pemuatan Data | `run`, `ensure_storage_ready` | `load_tasks`, `save_tasks`, `_validate_structure` | A1: `load_tasks` membuat file `[]`; A2: `StorageError` + `storage_ok = False` + penolakan mutasi |

#### Kebutuhan Non-Fungsional

| ID | Aspek | Fungsi/Modul yang Memenuhi |
| :--- | :--- | :--- |
| NFR1 | Performance (< 1 detik) | `load_tasks` (file dibaca satu kali per perintah), `search_tasks` dan `filter_tasks` (satu kali iterasi atas list), `format_table`; tidak ada proses jaringan atau *delay* buatan |
| NFR2 | Reliability (data persisten) | `load_tasks`, `save_tasks` |
| NFR3 | Error Handling (tanpa *crash*) | `handle_errors`, `errors.py`, `validate_task_number`, atomic write pada `save_tasks`, `msg_error`, `msg_warning`, penolakan mutasi saat `storage_ok = False` |
| NFR4 | Usability | `format_table`, `format_help`, `handle_help`, `msg_*`, `parse_line`, `dispatch` (alias dan pesan perintah tak dikenal) |
| NFR5 | Portability (Python 3.10+, Windows/Linux, tanpa pustaka pihak ketiga) | `get_data_path` (`pathlib`), seluruh modul hanya memakai standard library |

---

### Ringkasan Pembagian Tanggung Jawab Fungsi

| Kelompok Fungsi | Modul | Fungsi Utama |
| :--- | :--- | :--- |
| Tambah tugas | `tasks.py`, `commands.py` | `add_task`, `handle_add` |
| Tampil daftar | `tasks.py`, `formatter.py`, `commands.py` | `get_all_tasks`, `format_table`, `handle_list` |
| Edit judul (dan prioritas/tenggat) | `tasks.py`, `commands.py` | `edit_task`, `handle_edit` |
| Tandai selesai | `tasks.py`, `commands.py` | `mark_done`, `handle_done` |
| Hapus dan cari | `tasks.py`, `commands.py` | `delete_task`, `search_tasks`, `handle_delete`, `handle_search` |
| Filter | `tasks.py`, `commands.py` | `filter_tasks`, `handle_filter` |
| Simpan dan muat JSON | `storage.py` | `load_tasks`, `save_tasks` |
| Validasi | `validators.py` | `validate_*` |
| Loop dan dispatch CLI | `cli.py`, `main.py` | `run`, `parse_line`, `dispatch` |

---

### Pembagian *Exit Code* pada Kode

| Kode | Ditetapkan Oleh | Kondisi |
| :--- | :--- | :--- |
| `0` | `cli.run()` | Keluar normal melalui `exit`/`quit` atau `EOF` (`Ctrl+D`). |
| `1` | `main.py` | Kesalahan fatal tak terpulihkan saat inisialisasi (exception tak tertangani pada `run()`). |
| `2` | `main.py` | Kesalahan sintaks argumen saat aplikasi dipanggil langsung dari *shell*. |

> File rusak (`StorageError` saat `load_tasks`) **bukan** kesalahan fatal: aplikasi tetap berjalan dalam mode read-only (`storage_ok = False`) dengan `[WARNING]`, sesuai ketentuan bahwa file lama tidak boleh ditimpa.
