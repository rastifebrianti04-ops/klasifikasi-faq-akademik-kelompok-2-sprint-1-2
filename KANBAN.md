
# Papan Kanban Sprint 1 — Kelompok 2 (MK230)

Papan Kanban ini menggunakan lima kolom wajib:
Backlog, To Do, In Progress, Review, dan Done.

## Ringkasan Kolom

### Backlog
- Belum ada kartu pekerjaan baru.

### To Do
- Melengkapi identitas anggota tim dan lembar bukti Sprint 1.
- Menyiapkan screenshot terminal untuk U1–U3 dan status git.
- Menyiapkan bahan dan alur demo mentoring selama 3–5 menit.
- Memastikan lembar Definition of Done (DoD) siap diverifikasi dan ditandatangani ketua tim.

### In Progress
- Verifikasi akses repositori dan sinkronisasi git clone/git pull seluruh anggota.
- Verifikasi keamanan kredensial dan memastikan .env tidak masuk ke riwayat Git.
- Menyelesaikan bukti instalasi dependensi dan pengujian lokal.

### Review
- Meninjau kesesuaian SYSTEM_PROMPT dengan guardrails Kelompok 2.
- Meninjau hasil tiga kasus uji U1, U2, dan U3 melalui API LLM nyata.
- Meninjau instruksi instalasi dan penggunaan pada README.md.
- Meninjau hasil parsing, validasi JSON, dan unit test lokal.

### Done
- Konteks proyek telah disesuaikan menjadi klasifikasi FAQ dan pengarahan layanan akademik.
- Skema JSON empat kunci wajib telah ditetapkan pada core.py.
- Fungsi inti klasifikasi telah disiapkan dan dipisahkan dari antarmuka CLI.

## 10 Kartu Kerja Sprint 1

| No | Kartu Kerja | Status Saat Ini | Bukti yang Dibutuhkan |
|---|---|---|---|
| 1 | Repository tim dan akses anggota | In Progress | URL repository aktif dan bukti seluruh anggota berhasil clone/pull |
| 2 | Virtual environment dan dependensi | Done* | .venv aktif dan instalasi requirements.txt berhasil |
| 3 | .gitignore dan .env.example | Review | File template aman dan .env terabaikan oleh Git |
| 4 | Keamanan kredensial | In Progress | Bukti .env tidak masuk Git maupun riwayat commit |
| 5 | Kontrak fungsi core.py | Done | Fungsi klasifikasi dapat diimpor tanpa menjalankan CLI |
| 6 | SYSTEM_PROMPT Kelompok 2 | Review | Prompt memuat skema, klasifikasi topik, anti-karangan, dan human-in-the-loop |
| 7 | Integrasi API nyata dan timeout | Review | Pemanggilan API nyata berhasil serta timeout dan error handling tersedia |
| 8 | Parsing serta validasi JSON | Review* | Empat kunci wajib tervalidasi dan unit test berhasil dijalankan |
| 9 | README dan tiga kasus pengujian | Review | U1, U2, U3 terdokumentasi dengan hasil aktual dan screenshot |
| 10 | Review DoD dan persiapan demo | To Do | DoD diverifikasi dan ditandatangani ketua tim serta demo siap |

Catatan:
- Status Done hanya diberikan setelah seluruh bukti pekerjaan diperiksa.
- Kartu bertanda * perlu dikonfirmasi kembali berdasarkan hasil verifikasi aktual.
- Perubahan status kartu harus mencerminkan bukti pekerjaan, bukan hanya pekerjaan yang sudah dimulai.
---

# Papan Kanban Sprint 2 — Kelompok 2 (MK230)

Sprint 2 berfokus pada integrasi logika inti `core.py` dengan antarmuka web menggunakan Streamlit. Logika klasifikasi dan pemanggilan API tetap berada di `core.py`, sedangkan `app.py` bertanggung jawab terhadap antarmuka pengguna.

## Ringkasan Kolom Sprint 2

### Backlog
- Belum ada kartu pekerjaan tambahan yang dicatat.

### To Do
- Melengkapi dan menandatangani lembar Definition of Done (DoD) Sprint 2.
- Menyiapkan screenshot aplikasi berhasil dijalankan dan screenshot peringatan input kosong.
- Menyiapkan bahan dan alur demonstrasi Sprint 2.

### In Progress
- Memverifikasi kembali kelulusan pengujian Sprint 1 U1–U3.
- Memeriksa keamanan kredensial dan memastikan `.env` tidak masuk ke repository Git maupun riwayat commit.
- Melakukan pengujian penanganan kesalahan ketika API gagal.
- Memeriksa perilaku `st.session_state` ketika Streamlit melakukan rerun.

### Review
- Meninjau pemisahan tanggung jawab antara `core.py` dan `app.py`.
- Meninjau penanganan proses loading dan pesan kesalahan pada antarmuka.
- Meninjau pemetaan unit tujuan berdasarkan fakultas atau program studi mahasiswa.
- Memverifikasi dokumentasi hasil pengujian Sprint 2.
- Memeriksa kembali kesesuaian README dengan persyaratan Sprint 1 dan Sprint 2.

### Done
- Dependensi Streamlit ditambahkan ke `requirements.txt` dan berhasil diinstal.
- Aplikasi `app.py` berhasil mengimpor fungsi `klasifikasi_pertanyaan()` dari `core.py`.
- Aplikasi Streamlit berhasil dijalankan pada localhost.
- Tampilan judul, deskripsi, sidebar, input pertanyaan, dan tombol Arahkan Layanan berhasil dibuat.
- Empat atribut hasil klasifikasi berhasil ditampilkan.
- Validasi input kosong berhasil menampilkan peringatan.
- Pengujian klasifikasi dengan fakultas diketahui berhasil merekomendasikan unit FTI.
- Pengujian klasifikasi tanpa informasi fakultas berhasil menghasilkan unit tujuan Tidak Diketahui.
- README.md diperbarui untuk menjelaskan penggunaan aplikasi Streamlit.
- Catatan pengujian Sprint 2 ditambahkan ke `catatan_uji.md`.
- Peer review internal telah dilaksanakan bersama anggota kelompok dan tabel Bagian C telah diisi.
- Repository GitHub untuk pengumpulan Sprint 2 telah dibuat dan dapat diakses oleh anggota kelompok.

## 10 Kartu Kerja Sprint 2

| No | Kartu Kerja | Status Saat Ini | Bukti yang Dibutuhkan |
|---|---|---|---|
| 1 | Penambahan dependensi Streamlit | Done | Streamlit berhasil diinstal dan versinya terverifikasi |
| 2 | Integrasi fungsi core.py ke app.py | Done | Aplikasi berhasil memanggil fungsi klasifikasi dari core.py |
| 3 | Pembuatan layout antarmuka Streamlit | Done | Screenshot halaman aplikasi |
| 4 | Tampilan empat atribut klasifikasi | Done | Screenshot hasil klasifikasi |
| 5 | Validasi input kosong | Done | Bukti peringatan input kosong |
| 6 | Loading, session state, dan error handling | Review | Pemeriksaan kode dan pengujian perilaku rerun serta kegagalan API |
| 7 | Pemetaan unit tujuan berdasarkan fakultas | Done | Hasil uji fakultas diketahui dan tidak diketahui |
| 8 | Dokumentasi README dan catatan pengujian | Done | README.md dan catatan_uji.md |
| 9 | Verifikasi prasyarat Sprint 1 dan keamanan Git | In Progress | Bukti U1–U3, unit test, `.env` aman, dan status Git |
| 10 | Peer review, DoD, dan persiapan demonstrasi | In Progress | Form peer review, DoD bertanda tangan, dan bahan demo |

## Catatan Status Sprint 2

- Status Done menunjukkan pekerjaan implementasi atau pengujian awal telah berhasil dilakukan.
- Status Review berarti pekerjaan telah dibuat tetapi masih memerlukan pemeriksaan atau pengujian lanjutan.
- Status In Progress berarti masih ada bukti atau verifikasi yang harus diselesaikan.
- Status To Do berarti pekerjaan belum dilaksanakan.
- Sprint 2 belum dinyatakan selesai secara keseluruhan sebelum seluruh persyaratan DoD dan bukti pengumpulan diverifikasi.
