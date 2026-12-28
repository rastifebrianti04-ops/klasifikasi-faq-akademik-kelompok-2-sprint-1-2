
import streamlit as st
from core import klasifikasi_pertanyaan


# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================

st.set_page_config(
    page_title="Klasifikasi FAQ Akademik",
    page_icon="🎓",
    layout="centered"
)


# ==========================================
# 2. JUDUL DAN DESKRIPSI
# ==========================================

st.title("🎓 Klasifikasi FAQ & Pengarahan Layanan Akademik")

st.write(
    "Sistem ini membantu mengklasifikasikan pertanyaan mahasiswa "
    "berdasarkan topik layanan, kebutuhan utama, kelengkapan informasi, "
    "dan unit tujuan."
)


# ==========================================
# 3. PETUNJUK PADA SIDEBAR
# ==========================================

with st.sidebar:
    st.header("Petunjuk Penggunaan")

    st.write(
        "1. Masukkan pertanyaan mengenai layanan akademik.\n\n"
        "2. Klik tombol Arahkan Layanan.\n\n"
        "3. Tunggu sistem memproses pertanyaan.\n\n"
        "4. Periksa hasil klasifikasi yang ditampilkan."
    )

    st.divider()

    st.subheader("Lingkup Sistem")

    st.write(
        "Sistem membantu mengidentifikasi kebutuhan mahasiswa "
        "dan memberikan rekomendasi unit layanan akademik."
    )

    st.info(
        "Hasil pengarahan merupakan rekomendasi sistem. "
        "Keputusan layanan tetap dikonfirmasi oleh petugas akademik."
    )


# ==========================================
# 4. INISIALISASI SESSION STATE
# ==========================================

if "pertanyaan" not in st.session_state:
    st.session_state["pertanyaan"] = ""

if "hasil_klasifikasi" not in st.session_state:
    st.session_state["hasil_klasifikasi"] = None

if "pesan_error" not in st.session_state:
    st.session_state["pesan_error"] = None

if "pertanyaan_terakhir" not in st.session_state:
    st.session_state["pertanyaan_terakhir"] = ""


# ==========================================
# 5. CONTOH PERTANYAAN
# ==========================================

st.subheader("Masukkan Pertanyaan")

if st.button("Gunakan Contoh Pertanyaan"):
    st.session_state["pertanyaan"] = (
        "Saya ingin mengubah KRS karena salah memilih mata kuliah. "
        "Bagaimana prosedur yang harus saya lakukan?"
    )


# ==========================================
# 6. FORM INPUT DAN TOMBOL PROSES
# ==========================================

with st.form("form_klasifikasi"):

    pertanyaan = st.text_area(
        "Tuliskan pertanyaan layanan akademik Anda:",
        key="pertanyaan",
        height=150,
        placeholder=(
            "Contoh: Saya ingin mengetahui prosedur "
            "perubahan KRS..."
        )
    )

    tombol_proses = st.form_submit_button(
        "Arahkan Layanan",
        type="primary",
        use_container_width=True
    )


# ==========================================
# 7. PROSES KLASIFIKASI
# ==========================================

if tombol_proses:

    # Hapus hasil sebelumnya agar tidak menampilkan hasil lama
    st.session_state["hasil_klasifikasi"] = None
    st.session_state["pesan_error"] = None
    st.session_state["pertanyaan_terakhir"] = ""

    # Validasi input kosong
    if not pertanyaan.strip():

        st.session_state["pesan_error"] = "kosong"

    else:

        try:
            with st.spinner("Sedang menganalisis pertanyaan..."):

                hasil = klasifikasi_pertanyaan(
                    pertanyaan.strip()
                )

            st.session_state["hasil_klasifikasi"] = hasil
            st.session_state["pertanyaan_terakhir"] = (
                pertanyaan.strip()
            )

        except Exception:
            st.session_state["pesan_error"] = "proses_gagal"


# ==========================================
# 8. MENAMPILKAN PESAN VALIDASI DAN ERROR
# ==========================================

if st.session_state["pesan_error"] == "kosong":

    st.warning(
        "Pertanyaan belum diisi. Silakan tuliskan "
        "pertanyaan layanan akademik terlebih dahulu."
    )

elif st.session_state["pesan_error"] == "proses_gagal":

    st.error(
        "Maaf, sistem gagal memproses pertanyaan. "
        "Silakan periksa koneksi internet dan konfigurasi API, "
        "kemudian coba kembali."
    )


# ==========================================
# 9. MENAMPILKAN HASIL KLASIFIKASI
# ==========================================

hasil = st.session_state["hasil_klasifikasi"]

if hasil is not None:

    st.divider()

    st.subheader("Hasil Klasifikasi FAQ")

    st.caption(
        "Pertanyaan yang dianalisis: "
        + st.session_state["pertanyaan_terakhir"]
    )

    kolom_kiri, kolom_kanan = st.columns(2)

    with kolom_kiri:

        with st.container(border=True):
            st.markdown("**Topik Layanan**")
            st.write(hasil["topik_layanan"])

        with st.container(border=True):
            st.markdown("**Kelengkapan Informasi**")
            st.write(hasil["kelengkapan_informasi"])

    with kolom_kanan:

        with st.container(border=True):
            st.markdown("**Kebutuhan Utama**")
            st.write(hasil["kebutuhan_utama"])

        with st.container(border=True):
            st.markdown("**Unit Tujuan**")
            st.write(hasil["unit_tujuan"])

    # Data JSON mentah hanya ditampilkan ketika dibutuhkan
    with st.expander("Lihat Hasil dalam Format JSON"):

        st.json(hasil)

    st.info(
        "Catatan: hasil ini merupakan rekomendasi klasifikasi "
        "dan pengarahan layanan. Petugas akademik tetap "
        "memiliki kewenangan untuk mengonfirmasi unit tujuan."
    )
