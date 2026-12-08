# Papan Kanban Sprint 1 — Kelompok 7

Dokumen ini mencatat status aktual **10 kartu kerja Sprint 1** sesuai kolom wajib pada lembar kerja: **Backlog**, **To Do**, **In Progress**, **Review**, dan **Done**.

> **Topik Kelompok 7:** Klasifikasi Masukan & Evaluasi Peserta Kegiatan / Layanan (`aspek_utama`, `jenis_masukan`, `poin_ringkas`, `perlu_tindak_lanjut`).
>
> **Aturan Status Jujur:** Kartu hanya dipindahkan ke **Done** setelah bukti teknis nyata (eksekusi lokal, unit test, dan/atau output API aktual) benar-benar dijalankan dan diperiksa oleh tim.

---

## Anggota Kelompok 7

- **Adhel Syasqilah** (`2024230053`)
- **Muammar** (`2024230056`)
- **Muh. Faiz Ahmad** (`2025230051`)
- **Nur Ilahiman** (`2024230045`)

---

## Ringkasan Papan Kanban

### Backlog
- *(Kosong — seluruh 10 kartu Sprint 1 sudah masuk antrean kerja aktif)*

### To Do
- **Kartu 10:** Review DoD dan persiapan demo *(menyiapkan tangkapan layar keluaran JSON terminal untuk `U1`–`U3`, pengecekan `git status`, dan lembar DoD Sprint 1)*

### In Progress
- **Kartu 1:** Repository tim dan akses anggota *(menyamakan sinkronisasi `git clone` / `git pull` di seluruh perangkat anggota Kelompok 7)*
- **Kartu 4:** Keamanan kredensial *(memastikan `.env` lokal tidak pernah ter-commit dan tangkapan layar bebas API key)*

### Review
- **Kartu 3:** `.gitignore` dan `.env.example` *(file sudah tersedia tanpa API key asli; menunggu konfirmasi `git status --ignored` di lokal tiap anggota)*
- **Kartu 6:** `SYSTEM_PROMPT` sesuai proposal *(`SYSTEM_PROMPT` Kelompok 7 sudah tertanam di `core.py` dengan skema 4 kunci wajib dan guardrails anti-karangan; menunggu uji API nyata `U1`–`U3`)*
- **Kartu 9:** `README.md` dan tiga kasus pengujian *(dokumentasi dan skenario `U1`–`U3` Kelompok 7 sudah diperbarui di `README.md`; menunggu eksekusi uji API nyata dan pencatatan hasil di terminal)*

### Done
- **Kartu 2:** Virtual environment dan dependensi *(`requirements.txt` berisi `requests` dan `python-dotenv`, serta skrip `mulai.py` siap menyiapkan `.venv`)*
- **Kartu 5:** Arsitektur dan kontrak fungsi `core.py` *(`core.py` terpisah dari UI dengan fungsi `klasifikasi_masukan(masukan: str) -> dict`, serta blok CLI di `if __name__ == "__main__":`)*
- **Kartu 7:** Integrasi API LLM nyata dan timeout *(`call_llm_api()` mengirim HTTP POST nyata ke endpoint OpenAI-compatible dengan `timeout` eksplisit dan sanitasi rahasia pada pesan error)*
- **Kartu 8:** Parsing serta validasi JSON *(`parse_and_validate_output()` memvalidasi JSON murni, tepat 4 kunci wajib Kelompok 7, serta enum `jenis_masukan`)*

---

## Detail 10 Kartu Kerja Sprint 1

| No | Kartu Kerja | Penanggung Jawab | Status Saat Ini | Catatan & Bukti Kerja |
| --- | --- | --- | --- | --- |
| 1 | Repository tim dan akses anggota | Adhel Syasqilah (`2024230053`) | **In Progress** | Struktur repository Sprint 1 disiapkan untuk Kelompok 7; menunggu verifikasi `git clone`/`git pull` dari seluruh anggota. |
| 2 | Virtual environment dan dependensi | Muammar (`2024230056`) | **Done** | `requirements.txt` (`requests`, `python-dotenv`) dan `mulai.py` tersedia untuk setup `.venv` otomatis. |
| 3 | `.gitignore` dan `.env.example` | Muammar (`2024230056`) | **Review** | `.gitignore` mengecualikan `.env` dan `.venv/`, serta `.env.example` hanya berisi placeholder; menunggu konfirmasi `git status --ignored`. |
| 4 | Keamanan kredensial | Adhel Syasqilah (`2024230053`) | **In Progress** | Menjaga `.env` tetap lokal dan memastikan seluruh commit serta screenshot pengumpulan bebas API key. |
| 5 | Arsitektur dan kontrak fungsi `core.py` | Muh. Faiz Ahmad (`2025230051`) | **Done** | `core.py` menyediakan fungsi publik `klasifikasi_masukan(masukan: str) -> dict` tanpa UI dan membungkus CLI di `if __name__ == "__main__":`. |
| 6 | `SYSTEM_PROMPT` sesuai proposal | Nur Ilahiman (`2024230045`) | **Review** | `SYSTEM_PROMPT` disesuaikan dengan topik Kelompok 7 (`aspek_utama`, `jenis_masukan`, `poin_ringkas`, `perlu_tindak_lanjut`) dan aturan anti-karangan; siap diuji dengan API nyata. |
| 7 | Integrasi API LLM nyata dan timeout | Muh. Faiz Ahmad (`2025230051`) | **Done** | `call_llm_api()` mengirim HTTP POST nyata ke endpoint OpenAI-compatible dengan `timeout` eksplisit dan sanitasi error tanpa membocorkan API key. |
| 8 | Parsing serta validasi JSON | Nur Ilahiman (`2024230045`) | **Done** | `parse_and_validate_output()` memvalidasi JSON murni, tepat 4 kunci wajib, dan nilai `jenis_masukan` (`Apresiasi`, `Keluhan`, `Saran`, `Campuran`, `Tidak Diketahui`). |
| 9 | `README.md` dan tiga kasus pengujian | Adhel Syasqilah & Nur Ilahiman | **Review** | `README.md` diperbarui dengan identitas Kelompok 7, panduan setup, dan skenario `U1`–`U3`; menunggu hasil uji API nyata oleh tim. |
| 10 | Review DoD dan persiapan demo | Seluruh Anggota Kelompok 7 | **To Do** | Menyiapkan demo terminal `python core.py` (`U1` dan `U3`), screenshot keluaran JSON, `git status`, dan lembar DoD Sprint 1. |
