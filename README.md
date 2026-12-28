# Klasifikasi FAQ & Pengarahan Layanan Akademik (Sprint 1 & Sprint 2)

Purwarupa sistem untuk **Kecerdasan Buatan Praktis (MK230) — Kelompok 2**. Sistem menerima pertanyaan akademik mahasiswa dalam bentuk teks bebas, mengklasifikasikan topik layanan, menilai kelengkapan informasi, dan memberikan rekomendasi unit tujuan menggunakan API LLM nyata.

Pada Sprint 1, proyek berfokus pada pembangunan dan pengujian logika inti. Pada Sprint 2, logika inti tersebut diintegrasikan dengan antarmuka web menggunakan Streamlit.

## Fungsi Sistem

Sistem menghasilkan empat atribut utama:

- `topik_layanan`: Kategori layanan, yaitu `KRS`, `Cuti Kuliah`, `Transkrip`, `Surat Keterangan`, `Jadwal Administrasi`, atau `Lainnya`.
- `kebutuhan_utama`: Ringkasan kebutuhan mahasiswa.
- `kelengkapan_informasi`: Penilaian `Lengkap`, `Parsial`, atau `Tidak Memadai`.
- `unit_tujuan`: Rekomendasi unit layanan akademik atau `Tidak Diketahui`.

Sistem tidak boleh mengarang aturan, jadwal, persyaratan, maupun keputusan akademik.

Pemetaan unit tujuan dilakukan berdasarkan informasi fakultas atau program studi yang dapat diidentifikasi secara jelas. Jika fakultas atau program studi tidak diketahui, sistem tidak boleh menebak unit tujuan.

Hasil pengarahan merupakan rekomendasi sistem dan tetap harus dikonfirmasi oleh petugas akademik.

## Fitur Sprint 2

Antarmuka Streamlit menyediakan:

- Kolom untuk memasukkan pertanyaan akademik.
- Tombol contoh pertanyaan.
- Tombol **Arahkan Layanan** untuk menjalankan klasifikasi.
- Tampilan empat atribut hasil klasifikasi.
- Peringatan ketika pertanyaan kosong.
- Indikator proses saat sistem sedang menganalisis pertanyaan.
- Penanganan kesalahan ketika proses klasifikasi gagal.
- Tampilan hasil JSON melalui bagian yang dapat dibuka.

Logika klasifikasi dan pemanggilan API tetap berada di `core.py`. File `app.py` hanya menangani antarmuka dan interaksi pengguna.

## Struktur Proyek

```text
Klasifikasi.AI/
│
├── .venv/                  # Lingkungan virtual lokal
├── tests/                  # Pengujian lokal
│   └── test_core.py
│
├── .env                    # Konfigurasi API lokal, tidak di-commit
├── .env.example            # Template konfigurasi tanpa rahasia
├── .gitignore              # Daftar file yang tidak di-commit
│
├── app.py                  # Antarmuka web menggunakan Streamlit
├── core.py                 # Logika inti klasifikasi dan API LLM
├── mulai.py                # Bantuan menjalankan proyek Sprint 1
│
├── requirements.txt        # Daftar dependensi proyek
├── catatan_uji.md          # Dokumentasi hasil pengujian
├── KANBAN.md               # Papan Kanban pekerjaan proyek
└── README.md               # Dokumentasi proyek
```

## Persyaratan

- Python.
- Koneksi internet untuk mengakses API LLM.
- API key yang valid sesuai penyedia layanan LLM yang digunakan.

## Instalasi

Buat lingkungan virtual:

```bash
python -m venv .venv
```

### Windows PowerShell

Aktifkan lingkungan virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instal dependensi:

```powershell
pip install -r requirements.txt
```

Jika file `.env` belum tersedia, buat dari template:

```powershell
Copy-Item .env.example .env
```

Jika `.env` sudah tersedia dan berisi API key, jangan menyalinnya ulang agar konfigurasi tidak tertimpa.

### Linux/macOS

Aktifkan lingkungan virtual:

```bash
source .venv/bin/activate
```

Instal dependensi:

```bash
pip install -r requirements.txt
```

Jika file `.env` belum tersedia:

```bash
cp .env.example .env
```

## Konfigurasi API

Isi konfigurasi pada file `.env` lokal sesuai penyedia API yang digunakan:

```env

LLM_API_KEY=your_api_key_here
LLM_BASE_URL=https://api.groq.com/openai/v1
LLM_MODEL=openai/gpt-oss-20b
LLM_TIMEOUT_SECONDS=30
LLM_USE_JSON_MODE=true

```

Pastikan nama variabel dan nilai konfigurasi sesuai dengan kebutuhan `core.py` serta penyedia API yang digunakan.

**Keamanan:**

- Jangan memasukkan API key ke dalam kode program.
- Jangan mengunggah atau melakukan commit file `.env`.
- Jangan menampilkan API key dalam screenshot.
- Pastikan `.env` tercantum di `.gitignore`.

## Menjalankan Aplikasi Web (Sprint 2)

Pastikan lingkungan virtual sudah aktif dan dependensi sudah terinstal.

Jalankan aplikasi dengan perintah:

```powershell
python -m streamlit run app.py
```

Setelah aplikasi berjalan, buka alamat lokal berikut melalui browser:

```text
http://localhost:8501
```

Masukkan pertanyaan layanan akademik pada kolom yang tersedia, kemudian klik tombol **Arahkan Layanan**.

Sistem akan menampilkan empat hasil klasifikasi:

1. Topik Layanan.
2. Kebutuhan Utama.
3. Kelengkapan Informasi.
4. Unit Tujuan.

Hasil JSON lengkap juga dapat dilihat melalui bagian **Lihat Hasil dalam Format JSON**.

Untuk menghentikan aplikasi, tekan `Ctrl + C` pada terminal yang menjalankan Streamlit.

## Menjalankan CLI (Sprint 1)

Logika inti tetap dapat dijalankan melalui terminal:

```bash
python core.py
```

Masukkan pertanyaan, lalu tekan Enter pada baris kosong atau ketik `END` untuk memproses.

Contoh:

```text
Saya ingin tahu persyaratan pengambilan transkrip untuk melamar kerja.
```

Fungsi klasifikasi juga dapat dipanggil langsung dari modul:

```python
from core import klasifikasi_pertanyaan

hasil = klasifikasi_pertanyaan(
    "Saya berencana cuti satu semester. Apa yang harus saya siapkan?"
)

print(hasil)
```

Alias fungsi berikut juga tersedia:

```python
analisis_tiket(pertanyaan)
```

## Pengujian

### Pengujian lokal

Jalankan pengujian lokal dengan perintah:

```bash
python -m unittest discover -s tests -v
```

### Pengujian integrasi Sprint 2

Pengujian antarmuka dan API dilakukan melalui aplikasi Streamlit.

| Kasus | Input atau tindakan | Hasil yang diperoleh |
|---|---|---|
| Input kosong | Klik Arahkan Layanan tanpa mengisi pertanyaan | Peringatan input kosong muncul |
| Fakultas diketahui | Pertanyaan KRS dengan identitas Prodi STI dan FTI | Unit tujuan FTI berhasil direkomendasikan |
| Fakultas tidak diketahui | Pertanyaan KRS tanpa menyebutkan fakultas atau prodi | Unit tujuan Tidak Diketahui |

Hasil pengujian dan catatan lebih lengkap disimpan dalam `catatan_uji.md`.

## Keamanan dan Batasan Sistem

- Jangan melakukan commit terhadap `.env`.
- Jangan melakukan commit terhadap `.venv`, `__pycache__`, atau rahasia lainnya.
- Jalankan `git status` sebelum melakukan commit.
- Sistem memberikan rekomendasi klasifikasi dan pengarahan awal.
- Sistem tidak mengambil keputusan administratif.
- Petugas akademik tetap bertanggung jawab memverifikasi informasi dan mengambil keputusan resmi.

## Status Pengembangan

- **Sprint 1:** Pembangunan logika inti klasifikasi dan integrasi API LLM.
- **Sprint 2:** Integrasi logika inti dengan antarmuka Streamlit serta pengujian fungsi utama.
