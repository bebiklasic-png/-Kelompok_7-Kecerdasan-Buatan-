# Klasifikasi Masukan & Evaluasi Peserta Kegiatan / Layanan (Sprint 1)

Purwarupa logika inti (*core logic*) untuk proyek **Kelompok 7 (Sprint 1)**. Sistem ini menerima umpan balik atau evaluasi peserta (*workshop*, seminar, atau layanan) dalam bentuk teks bebas, lalu mengklasifikasikan serta mengekstrak poin intinya menjadi JSON terstruktur menggunakan pemanggilan API LLM nyata.

> **Catatan Ruang Lingkup Sprint 1:** Proyek ini berfokus pada modul otak sistem (`core.py`), pengelolaan kredensial yang aman, dan pengujian terstruktur di terminal. Antarmuka web/UI (seperti Streamlit) ditunda ke Sprint 2.

---

## Anggota Kelompok 7

| Nama | NIM |
| --- | --- |
| Adhel Syasqilah | `2024230053` |
| Muammar | `2024230056` |
| Muh. Faiz Ahmad | `2025230051` |
| Nur Ilahiman | `2024230045` |

---

## Tujuan dan Fungsi Sistem

Peserta *workshop*, seminar, atau layanan sering memberikan umpan balik teks bebas yang bercampur antara apresiasi, kendala teknis/materi, dan saran perbaikan. Sistem mengekstrak teks masukan peserta menjadi satu objek JSON murni dengan tepat empat atribut wajib:

- `aspek_utama`: Aspek atau topik utama yang dibahas dalam masukan (misalnya materi, pemateri, audio/mikrofon, fasilitas, atau registrasi).
- `jenis_masukan`: Klasifikasi jenis umpan balik (`"Apresiasi"`, `"Keluhan"`, `"Saran"`, `"Campuran"`, atau `"Tidak Diketahui"` jika masukan terlalu minim/di luar domain).
- `poin_ringkas`: Ringkasan singkat poin inti masukan sesuai teks peserta.
- `perlu_tindak_lanjut`: Status kebutuhan tindak lanjut oleh penyelenggara/pengelola (`"Ya"`, `"Tidak"`, atau `"Tidak Diketahui"`, dapat disertai alasan singkat yang didukung teks masukan).

### Guardrails & Human-in-the-Loop
- Jika informasi tidak tertulis atau terlalu minim/ambigu, sistem mengisi `"Tidak Diketahui"` dan dilarang mengarang detail masukan yang tidak tertulis (*anti-hallucination*).
- Penyelenggara/pengelola tetap melakukan peninjauan (*human-in-the-loop*) atas keluhan dan saran hasil ekstraksi sebelum menyusun perbaikan.

---

## Teknologi yang Digunakan

- **Python 3.10+** (direkomendasikan)
- **`requests`** — pengiriman permintaan HTTP POST nyata ke endpoint API LLM OpenAI-compatible
- **`python-dotenv`** — pembacaan konfigurasi lokal dari file `.env`
- **`unittest` & `json`** (pustaka standar Python) — pengujian unit non-API, parsing, dan validasi JSON

---

## Struktur Repository

```text
Ekstraksi.AI/
├── .env.example        # Template variabel environment (tanpa API key asli)
├── .gitignore          # Daftar file/folder yang diabaikan Git (.env, .venv, dll.)
├── KANBAN.md           # Papan Kanban 10 kartu Sprint 1
├── README.md           # Dokumentasi proyek dan panduan menjalankan program
├── core.py             # Modul inti klasifikasi masukan + antarmuka CLI
├── mulai.py            # Peluncur otomatis 1 perintah (.venv, deps, .env -> core.py)
├── requirements.txt    # Daftar dependensi minimum Python
└── tests/
    └── test_core.py    # Pengujian unit lokal (non-API) untuk core.py
```

*(File `.env` dan folder `.venv/` dibuat secara lokal di komputer masing-masing dan tidak dimasukkan ke Git.)*

---

## Prasyarat Instalasi

1. **Python 3.10 atau lebih baru** terpasang dan tersedia di terminal (`python --version`).
2. **Git** terpasang untuk mengelola dan menyinkronkan repository tim.
3. **API Key LLM** aktif dari provider yang mendukung endpoint OpenAI-compatible Chat Completions (misalnya Groq, OpenAI, OpenRouter, atau endpoint kompatibel lainnya).

---

## Panduan Cepat Setelah `git clone` (Untuk Anggota Kelompok)

Supaya aman, file `.env` (API key) dan `.venv/` **tidak** diunggah ke GitHub. Setelah melakukan `git clone`, gunakan peluncur otomatis **`mulai.py`** agar tidak perlu menyiapkan `.venv` dan `pip install` secara manual:

```bash
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
python mulai.py
```

Saat dijalankan pertama kali, `mulai.py` otomatis membuat `.venv`, menginstal `requirements.txt`, dan menyalin `.env.example` menjadi `.env`. Anda tinggal mengisi `LLM_API_KEY` di file `.env` lokal lalu jalankan ulang `python mulai.py`.

<details>
<summary>Atau langkah manual satu per satu (PowerShell / Git Bash)</summary>

### Windows PowerShell
```powershell
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
*(Jika PowerShell memblokir aktivasi `.venv`, jalankan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` sekali terlebih dahulu.)*

### Git Bash
```bash
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
cp .env.example .env
```

</details>

### Isi `.env` Lokal Sebelum Menjalankan Program
Buka file `.env` yang baru dibuat, lalu isi `LLM_API_KEY` (minta key kelompok lewat chat pribadi atau buat API key gratis di `console.groq.com`, **jangan** lewat GitHub). Nilai default di `.env.example` sudah disesuaikan dengan konfigurasi Groq:

```env
LLM_API_KEY=isi_api_key_groq_anda_di_sini
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=openai/gpt-oss-20b
LLM_TIMEOUT_SECONDS=30
LLM_USE_JSON_MODE=true
```

Setelah `.env` disimpan, langsung jalankan:
```bash
python mulai.py
```
*(Atau dengan `.venv` aktif: `python -m unittest discover -s tests -v` dan `python core.py`.)*

---

## Cara Clone Repository

Jalankan perintah berikut untuk mengunduh repository tim:

```bash
git clone https://github.com/akuuuel/Ekstraksi.AI.git
cd Ekstraksi.AI
```

---

## Cara Membuat dan Mengaktifkan Virtual Environment

Buat virtual environment `.venv` di folder root proyek:

### Windows PowerShell
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
*(Jika PowerShell memblokir eksekusi skrip, jalankan `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` terlebih dahulu.)*

### Windows Command Prompt (CMD)
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### Linux / macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## Instalasi Dependensi

Pastikan virtual environment `.venv` sudah aktif, lalu jalankan:

```bash
pip install -r requirements.txt
```

---

## Konfigurasi Environment (`.env`)

1. Salin `.env.example` menjadi `.env`:
   - **Windows PowerShell:**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **Windows CMD:**
     ```cmd
     copy .env.example .env
     ```
   - **Linux / macOS:**
     ```bash
     cp .env.example .env
     ```

2. Buka file `.env` di editor lokal Anda dan isi konfigurasi berikut (jangan pernah menuliskan API key asli ke `README.md`, kode sumber, atau chat):

| Variabel | Wajib | Nilai Default Aman | Penjelasan |
| --- | --- | --- | --- |
| `LLM_API_KEY` | Ya | *(tidak ada — isi sendiri)* | API key rahasia dari provider LLM Anda. |
| `LLM_BASE_URL` | Tidak | `https://api.openai.com/v1` | Base URL endpoint OpenAI-compatible (atau URL lengkap `/chat/completions`). |
| `LLM_MODEL` | Tidak | `gpt-4o-mini` | Nama model yang tersedia pada provider pilihan Anda. |
| `LLM_TIMEOUT_SECONDS` | Tidak | `30` | Batas waktu tunggu permintaan API dalam detik (harus `> 0`). |
| `LLM_USE_JSON_MODE` | Tidak | `false` | Ubah ke `true` hanya jika provider/model mendukung `response_format={"type": "json_object"}`. |

---

## Cara Menjalankan Program (`python core.py`)

Dengan virtual environment aktif dan `.env` terisi, jalankan:

```bash
python core.py
```

### Cara Memasukkan Masukan Multi-Baris di Terminal
1. Ketik atau tempel (*paste*) teks umpan balik / evaluasi peserta Anda di terminal.
2. Untuk mengakhiri input dan mulai memproses:
   - Tekan **Enter** pada baris kosong setelah baris terakhir masukan, **atau**
   - Ketik `END` pada baris baru lalu tekan **Enter**, **atau**
   - Tekan tombol EOF (`Ctrl+Z` lalu `Enter` di Windows, atau `Ctrl+D` di Linux/macOS).
3. Program akan mengirim masukan ke API LLM dan menampilkan hasil JSON yang sudah divalidasi dengan `json.dumps(..., ensure_ascii=False, indent=2)`.

---

## Cara Menggunakan `klasifikasi_masukan(masukan)` dari Modul Python Lain

Fungsi publik `klasifikasi_masukan(masukan: str) -> dict` dapat diimpor langsung oleh modul lain (misalnya antarmuka Streamlit pada Sprint 2) tanpa memicu CLI:

```python
from core import CoreError, klasifikasi_masukan

masukan = (
    "Materi workshop AI sangat menarik dan mudah dipahami, tetapi suara mikrofon "
    "pemateri sering putus-putus. Sebaiknya panitia menyiapkan mikrofon cadangan."
)

try:
    hasil = klasifikasi_masukan(masukan)
    print(hasil)
except (CoreError, ValueError, TypeError) as err:
    print(f"Terjadi kesalahan: {err}")
```

---

## Cara Menjalankan Pengujian

### 1. Pengujian Unit Otomatis (Non-API)
Untuk memeriksa validasi input, konfigurasi, parsing/validasi JSON, dan penanganan error HTTP/jaringan (tanpa memanggil API nyata):

```bash
python -m unittest discover -s tests -v
```

### 2. Pengujian Manual End-to-End melalui API Nyata (`U1`–`U3`)
Uji unit tidak menggantikan uji API nyata. Setelah `.env` diisi API key yang valid, jalankan `python core.py` untuk menguji tiga skenario wajib (`U1`–`U3`) sesuai domain Kelompok 7:

- **`U1` — Kasus Normal / Campuran Lengkap:**
  - *Input:* `"Materi workshop AI sangat menarik dan mudah dipahami, tetapi suara mikrofon pemateri sering putus-putus. Sebaiknya panitia menyiapkan mikrofon cadangan."`
  - *Ekspektasi:* `jenis_masukan` = `"Campuran"`, `aspek_utama` mencerminkan materi dan audio/mikrofon, `poin_ringkas` merangkum pujian, kendala, dan saran tanpa mengarang detail, `perlu_tindak_lanjut` = `"Ya..."`.
- **`U2` — Kasus Detail Sebagian (Tunggal):**
  - *Input:* `"Pelayanan di meja registrasi pagi ini sangat ramah dan cepat."`
  - *Ekspektasi:* `jenis_masukan` = `"Apresiasi"`, `aspek_utama` mencerminkan pelayanan registrasi, `perlu_tindak_lanjut` = `"Tidak"`.
- **`U3` — Kasus Minim Detail / Ambigu:**
  - *Input:* `"Tolong bantu."`
  - *Ekspektasi:* Tetap mengembalikan JSON valid dengan tepat 4 kunci wajib tanpa mengarang aspek, keluhan, atau saran, dan mengisi nilai tidak jelas dengan `"Tidak Diketahui"`.

---

## Penanganan Error Umum

- **API key belum diisi / masih placeholder (`ConfigurationError`):**
  Pastikan file `.env` sudah dibuat dari `.env.example` dan `LLM_API_KEY` berisi kunci aktif, bukan `your_api_key_here`.
- **Autentikasi ditolak (`HTTP 401` / `403`):**
  Periksa apakah `LLM_API_KEY` masih berlaku dan sesuai dengan `LLM_BASE_URL` provider yang digunakan.
- **Permintaan timeout (`LLMAPIError`):**
  Koneksi lambat atau server belum merespons dalam batas `LLM_TIMEOUT_SECONDS`. Naikkan nilai timeout (misalnya `45` atau `60`) dan periksa koneksi internet.
- **Koneksi gagal (`ConnectionError`):**
  Periksa koneksi jaringan lokal dan pastikan `LLM_BASE_URL` diawali `http://` atau `https://` serta ditulis dengan benar.
- **Respons JSON tidak valid (`ResponseValidationError`):**
  Model mengeluarkan teks di luar JSON murni, Markdown fence, kunci kurang/berlebih, nilai `jenis_masukan` di luar daftar yang diizinkan, atau nilai non-string. Coba ulangi atau gunakan model yang lebih patuh instruksi JSON (atau aktifkan `LLM_USE_JSON_MODE=true` jika didukung provider).

---

## Peringatan Keamanan

> **PERINGATAN:**
> - **JANGAN PERNAH** mengunggah, melakukan `git add`, atau meng-commit file `.env` ke GitHub.
> - **JANGAN PERNAH** menyalin API key asli ke `README.md`, `core.py`, commit message, chat, atau tangkapan layar (*screenshot*) pengumpulan tugas.
> - Selalu jalankan `git status` sebelum `git commit` untuk memastikan hanya file aman yang akan direkam.
