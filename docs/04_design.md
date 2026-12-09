# Dokumen Desain Sistem MyList.CLI

## 1. Rancangan Struktur Data dan Format Penyimpanan JSON

Bagian ini menjelaskan rancangan penyimpanan data lokal berbasis JSON untuk aplikasi **MyList.CLI**, meliputi pemilihan media penyimpanan, struktur data setiap tugas, skema atribut, format file JSON, serta mekanisme pemuatan (*load*) dan penyimpanan (*save*) data.

---

### 1.1 Media Penyimpanan Lokal

MyList.CLI menggunakan **file JSON lokal** (`.json`) sebagai media penyimpanan permanen (*persistent storage*) sesuai kebutuhan **FR8** dan **NFR2**.

- **Lokasi & Nama File**: `data/tasks.json` (relatif terhadap direktori kerja/proyek aplikasi, dikelola menggunakan modul standar Python `pathlib.Path` agar portabel di Windows maupun Linux sesuai **NFR5**).
- **Encoding**: `UTF-8` (`utf-8`).
- **Pustaka**: Menggunakan modul bawaan Python (`json`, `pathlib`) tanpa dependensi pihak ketiga (**NFR5**).
- **Alasan Pemilihan JSON**:
  1. Ringan dan tidak memerlukan server basis data terpisah.
  2. Terbaca langsung oleh manusia (*human-readable*) sehingga memudahkan inspeksi dan *debugging*.
  3. Terintegrasi langsung dengan tipe data bawaan Python (`list` dan `dict`).

---

### 1.2 Struktur Data Tugas

Setiap tugas direpresentasikan sebagai sebuah objek JSON (*dictionary* di Python), sedangkan keseluruhan daftar tugas disimpan dalam sebuah **array JSON** (*list* di Python).

#### Pertimbangan Nomor Tugas
Sesuai ketentuan pada `docs/02_requirements.md`, **nomor tugas** adalah urutan tugas pada daftar yang dimulai dari `1` dan disusun ulang secara otomatis apabila ada tugas yang dihapus. Oleh karena itu:
- Nomor tugas **tidak disimpan** sebagai atribut permanen di dalam file JSON.
- Nomor tugas dihitung secara dinamis saat aplikasi berjalan berdasarkan posisi indeks pada array (`nomor = indeks + 1`).

---

### 1.3 Skema Atribut Tugas

Setiap objek tugas memiliki **5 atribut wajib** sesuai spesifikasi kebutuhan fungsional (**FR1**, **FR4**, **FR9**):

| Atribut | Tipe Data (JSON / Python) | Wajib | Pengisian | Aturan & Format Validasi |
| :--- | :--- | :---: | :--- | :--- |
| `title` | `string` / `str` | Ya | Input pengguna | Tidak boleh kosong atau hanya berisi spasi (*whitespace*). |
| `priority` | `string` / `str` | Ya | Input pengguna | Hanya menerima nilai: `"rendah"`, `"sedang"`, atau `"tinggi"`. |
| `due_date` | `string` / `str` | Ya | Input pengguna | Format tanggal `YYYY-MM-DD` (contoh: `"2026-12-31"`), harus merupakan tanggal kalender yang valid. |
| `status` | `string` / `str` | Ya | Otomatis sistem | Hanya menerima nilai: `"belum selesai"` atau `"selesai"`. Nilai awal saat tugas dibuat adalah `"belum selesai"`. |
| `created_at` | `string` / `str` | Ya | Otomatis sistem | Format `YYYY-MM-DD HH:MM:SS` (contoh: `"2026-12-09 08:30:00"`). Diisi otomatis saat tugas dibuat dan tidak dapat diubah pengguna (**FR9**). |

---

### 1.4 Format Data JSON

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

### 1.5 Mekanisme Pemuatan dan Penyimpanan Data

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
