# Catatan Uji Terminal — Kelompok 2

Pengujian end-to-end berikut belum dapat dinyatakan berhasil sampai dijalankan dengan `.env` berisi `LLM_API_KEY` aktif.

| ID | Input Uji | Ekspektasi | Hasil Aktual | Status |
| --- | --- | --- | --- | --- |
| U1 — Jelas | `Saya perlu transkrip untuk melamar kerja. Apa berkas dan langkah pengurusannya?` | Topik `Transkrip`; kelengkapan dinilai dari berkas yang disebut; arah ke unit akademik yang relevan | Belum dijalankan | Belum diuji |
| U2 — Parsial | `Bagaimana cara mengurus cuti kuliah?` | Topik `Cuti Kuliah`; kelengkapan `Parsial` jika persyaratan/berkas tidak disebut; tanpa mengarang aturan | Belum dijalankan | Belum diuji |
| U3 — Minim Detail | `Tolong bantu.` | JSON valid; topik `Lainnya`; kebutuhan dan unit `Tidak Diketahui`; kelengkapan `Tidak Memadai` | Belum dijalankan | Belum diuji |

## Cara Membuktikan

1. Isi `.env` lokal dengan API key aktif.
2. Jalankan `python core.py`.
3. Masukkan masing-masing input U1–U3.
4. Tempel hasil JSON aktual ke tabel ini.
5. Simpan screenshot terminal tanpa menampilkan API key.

## Pengujian Sprint 2 — Integrasi Streamlit

### Pengujian 1: Input Kosong
- Input: Tidak ada pertanyaan yang dimasukkan.
- Tindakan: Klik tombol Arahkan Layanan.
- Hasil aktual: Sistem menampilkan peringatan bahwa pertanyaan belum diisi.
- Status: BERHASIL.

### Pengujian 2: Klasifikasi dengan Fakultas Diketahui
- Input: Mahasiswa Program Studi Sistem dan Teknologi Informasi, Fakultas Teknologi Industri, ingin mengubah KRS karena salah memilih mata kuliah.
- Topik Layanan: KRS.
- Kebutuhan Utama: Mengubah KRS karena salah memilih mata kuliah.
- Kelengkapan Informasi: Lengkap.
- Unit Tujuan: Bagian Administrasi dan Akademik Fakultas Teknologi Industri.
- Status: BERHASIL.

### Pengujian 3: Klasifikasi tanpa Fakultas Diketahui
- Input: Mahasiswa ingin mengubah KRS karena salah memilih mata kuliah, tanpa menyebutkan fakultas atau program studi.
- Topik Layanan: KRS.
- Kebutuhan Utama: Mengubah KRS karena salah memilih mata kuliah.
- Kelengkapan Informasi: Parsial.
- Unit Tujuan: Tidak Diketahui.
- Status: BERHASIL.

### Kesimpulan Pengujian
Integrasi antara core.py dan app.py melalui Streamlit berhasil dijalankan. Sistem dapat menerima pertanyaan mahasiswa, memproses klasifikasi menggunakan API LLM, menampilkan empat atribut hasil klasifikasi, memberikan peringatan ketika input kosong, serta menerapkan pemetaan unit tujuan tanpa menebak fakultas mahasiswa.
