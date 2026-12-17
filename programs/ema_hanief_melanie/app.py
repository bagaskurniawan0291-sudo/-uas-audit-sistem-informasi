import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Evaluasi COBIT 2019",
    page_icon="💄",
    layout="wide"
)

# Judul aplikasi
st.title("💄 Evaluasi COBIT 2019")

# Subjudul
st.subheader(
    "Sistem Informasi Penjualan Kosmetik Berbasis Web"
)

# Deskripsi aplikasi
st.write(
    """
    Aplikasi ini digunakan untuk menampilkan hasil evaluasi
    tata kelola teknologi informasi menggunakan framework
    COBIT 2019.
    """
)

# Informasi aplikasi
st.info(
    "Selamat datang di aplikasi evaluasi COBIT 2019."
)
