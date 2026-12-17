import os

import pandas as pd
import altair as alt
import streamlit as st

# ==========================================
# KONFIGURASI HALAMAN (harus paling atas)
# ==========================================
st.set_page_config(
    page_title="Audit System",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================
# PASTIKAN TEMA TERANG AKTIF
# Tabel hitam & angka tidak terlihat terjadi kalau Streamlit memakai tema gelap.
# File .streamlit/config.toml dibuat otomatis di folder tempat aplikasi dijalankan.
# ==========================================
def _tema_gelap():
    try:
        return st.context.theme.type == "dark"
    except Exception:
        return st.get_option("theme.base") != "light"


if _tema_gelap():
    _dir = os.path.join(os.getcwd(), ".streamlit")
    _file = os.path.join(_dir, "config.toml")
    try:
        os.makedirs(_dir, exist_ok=True)
        if not os.path.exists(_file):
            with open(_file, "w", encoding="utf-8") as f:
                f.write(
                    '[theme]\nbase = "light"\nprimaryColor = "#3986EF"\n'
                    'backgroundColor = "#F3F5F9"\nsecondaryBackgroundColor = "#FFFFFF"\n'
                    'textColor = "#17243A"\nfont = "sans serif"\n'
                )
    except OSError:
        pass
    st.warning(
        "Tampilan masih tema gelap. Klik titik tiga di kanan atas, pilih Settings, "
        "lalu Theme: Light."
    )

# ==========================================
# IMPORT PROGRAM AUDIT (Bagas ada di file ini, lihat bagian bawah)
# ==========================================
from programs.ema_hanief_melanie import tampilkan_program_ema_hanief_melanie
from programs.nicolas_cahya_pramudia import tampilkan_program_nicolas_cahya_pramudia
from programs.muhammad_rifky_prayoga import tampilkan_program_muhammad_rifky_prayoga


# ==========================================================
# PROGRAM BAGAS KURNIAWAN
# Penilaian kapabilitas COBIT 2019 DSS05 (Managed Security Services)
# ==========================================================
PRAKTIK = [
    ("DSS05.01", "Melindungi sistem dari malware",
     "Antivirus, pembaruan sistem, dan pencegahan perangkat lunak berbahaya pada server dan komputer panitia PPDB."),
    ("DSS05.02", "Mengelola keamanan jaringan dan konektivitas",
     "Firewall, pembatasan akses jaringan, dan pengamanan koneksi ke aplikasi PPDB."),
    ("DSS05.03", "Mengelola keamanan perangkat endpoint",
     "Pengamanan komputer panitia dan perangkat lain yang dipakai mengakses data pendaftar."),
    ("DSS05.04", "Mengelola identitas dan akses logis pengguna",
     "Akun individual, hak akses sesuai peran, kebijakan kata sandi, dan peninjauan akses berkala."),
    ("DSS05.05", "Mengelola akses fisik ke aset TI",
     "Pengamanan ruang server dan media penyimpanan data pendaftar."),
    ("DSS05.06", "Mengelola dokumen sensitif dan perangkat keluaran",
     "Penanganan berkas pendaftar, dokumen cetak, dan data pribadi siswa."),
    ("DSS05.07", "Memantau keamanan sistem",
     "Pencatatan log, pemantauan insiden, dan tindak lanjut kejadian keamanan."),
]

LEVEL = {
    0: "Incomplete", 1: "Performed", 2: "Managed",
    3: "Established", 4: "Predictable", 5: "Optimizing",
}

# Nilai awal = data simulasi (ubah sesuai temuan audit)
NILAI_AWAL = {
    "DSS05.01": 3, "DSS05.02": 3, "DSS05.03": 2, "DSS05.04": 2,
    "DSS05.05": 1, "DSS05.06": 2, "DSS05.07": 2,
}

REKOMENDASI = {
    "DSS05.01": "Pasang dan perbarui antivirus secara otomatis, serta jadwalkan pemindaian malware berkala pada server dan komputer panitia.",
    "DSS05.02": "Terapkan firewall dengan aturan akses tertulis, aktifkan HTTPS, dan batasi akses administrasi hanya dari jaringan yang dipercaya.",
    "DSS05.03": "Tetapkan standar keamanan perangkat panitia: enkripsi disk, kunci layar otomatis, dan pembaruan sistem operasi rutin.",
    "DSS05.04": "Batasi hak akses sesuai peran, wajibkan kata sandi kuat, nonaktifkan akun yang tidak dipakai, dan tinjau hak akses tiap periode PPDB.",
    "DSS05.05": "Batasi akses ruang server dengan kunci atau daftar hadir, dan simpan media cadangan di tempat terkunci.",
    "DSS05.06": "Atur penyimpanan dan pemusnahan berkas pendaftar, serta batasi siapa yang boleh mencetak atau menyalin data pribadi siswa.",
    "DSS05.07": "Aktifkan pencatatan log akses, tinjau log secara berkala, dan siapkan prosedur penanganan insiden keamanan.",
}


def _reset_nilai():
    for kode, nilai in NILAI_AWAL.items():
        st.session_state[f"bagas_{kode}"] = nilai


def _status(gap):
    if gap == 0:
        return "Sesuai target"
    if gap == 1:
        return "Perlu ditingkatkan"
    return "Prioritas perbaikan"


def tampilkan_program_bagas_kurniawan():
    c1, c2, c3 = st.columns(3)
    c1.metric("Objek Audit", "Sistem PPDB SMP")
    c2.metric("Kerangka Kerja", "COBIT 2019")
    c3.metric("Domain", "DSS05")
    st.caption(
        "DSS05 (Managed Security Services) menilai bagaimana organisasi mengelola layanan keamanan "
        "melalui 7 praktik manajemen. Setiap praktik dinilai dengan level kapabilitas 0 sampai 5."
    )

    tab_nilai, tab_hasil, tab_rekom = st.tabs(["Penilaian", "Hasil dan Grafik", "Rekomendasi"])

    # ---------- TAB 1: INPUT ----------
    with tab_nilai:
        st.markdown("### Penilaian Kapabilitas")
        st.caption(
            "Nilai awal berisi data simulasi. Ubah sesuai hasil wawancara, observasi, dan bukti audit."
        )

        kt, kr = st.columns([3, 1])
        target = kt.slider("Target level kapabilitas", 1, 5, 3, key="bagas_target",
                           help="Level yang diharapkan dicapai oleh organisasi.")
        kr.write("")
        kr.write("")
        kr.button("Reset ke data simulasi", on_click=_reset_nilai, key="bagas_reset")

        kiri, kanan = st.columns(2, gap="large")
        for i, (kode, nama, desk) in enumerate(PRAKTIK):
            kolom = kiri if i % 2 == 0 else kanan
            with kolom:
                with st.container(border=True):
                    nilai = st.slider(
                        f"{kode}  {nama}", 0, 5, NILAI_AWAL[kode],
                        key=f"bagas_{kode}", help=desk,
                    )
                    st.caption(f"Level {nilai} ({LEVEL[nilai]}). {desk}")

    # ---------- HITUNG ----------
    baris = []
    for kode, nama, _ in PRAKTIK:
        level = st.session_state.get(f"bagas_{kode}", NILAI_AWAL[kode])
        gap = max(target - level, 0)
        baris.append({
            "Kode": kode, "Praktik": nama, "Level saat ini": level,
            "Target": target, "Gap": gap, "Status": _status(gap),
        })
    df = pd.DataFrame(baris)
    rata = df["Level saat ini"].mean()
    belum = int((df["Gap"] > 0).sum())

    # ---------- TAB 2: HASIL ----------
    with tab_hasil:
        st.markdown("### Ringkasan Hasil")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Level rata-rata", f"{rata:.1f}", LEVEL[int(round(rata))], delta_color="off")
        m2.metric("Target level", target)
        m3.metric("Rata-rata gap", f"{df['Gap'].mean():.1f}")
        m4.metric("Praktik belum sesuai", f"{belum} dari {len(df)}")

        st.markdown("### Level Kapabilitas per Praktik")
        dasar = alt.Chart(df).encode(y=alt.Y("Kode:N", sort=None, title=None))
        batang = dasar.mark_bar(color="#3986EF", cornerRadiusEnd=5, size=22).encode(
            x=alt.X("Level saat ini:Q", scale=alt.Scale(domain=[0, 5]), title="Level kapabilitas (0 sampai 5)"),
            tooltip=["Kode", "Praktik", "Level saat ini", "Target", "Gap", "Status"],
        )
        label = dasar.mark_text(align="left", dx=6, color="#17243A").encode(
            x="Level saat ini:Q", text="Level saat ini:Q"
        )
        garis = alt.Chart(pd.DataFrame({"t": [target]})).mark_rule(
            color="#E5A23B", strokeDash=[6, 4], size=2
        ).encode(x="t:Q")
        st.altair_chart((batang + label + garis).properties(height=300))
        st.caption("Garis putus-putus oranye menunjukkan target level kapabilitas.")

        st.markdown("### Tabel Gap Analysis")
        st.dataframe(df, hide_index=True)

        st.download_button(
            "Unduh hasil (CSV)", df.to_csv(index=False).encode("utf-8"),
            file_name="hasil_dss05_ppdb_smp.csv", mime="text/csv", key="bagas_unduh",
        )

    # ---------- TAB 3: REKOMENDASI ----------
    with tab_rekom:
        st.markdown("### Rekomendasi Perbaikan")
        perlu = df[df["Gap"] > 0].sort_values("Gap", ascending=False)
        if perlu.empty:
            st.success("Semua praktik sudah mencapai target level kapabilitas.")
        else:
            st.caption("Diurutkan dari gap terbesar.")
            for _, r in perlu.iterrows():
                with st.container(border=True):
                    st.markdown(
                        f"**{r['Kode']}  {r['Praktik']}**  \n"
                        f"Level {r['Level saat ini']} menuju target {r['Target']} "
                        f"(gap {r['Gap']}, {r['Status'].lower()})"
                    )
                    st.write(REKOMENDASI[r["Kode"]])


# ==========================================
# DATA PROGRAM (edit teks di sini saja)
# ==========================================
PROGRAMS = [
    {
        "key": "bagas",
        "menu": "Bagas Kurniawan",
        "nim": "202453113",
        "judul": "Evaluasi Keamanan Sistem Informasi PPDB SMP",
        "deskripsi": "Evaluasi keamanan sistem informasi PPDB SMP menggunakan domain DSS05 COBIT 2019.",
        "domain": 1,
        "warna": "#3986EF",
        "fungsi": tampilkan_program_bagas_kurniawan,
    },
    {
        "key": "ema",
        "menu": "Ema Hanief Melanie",
        "nim": "202453108",
        "judul": "Audit Sistem Informasi Perusahaan Kosmetik",
        "deskripsi": "Audit sistem informasi perusahaan kosmetik menggunakan domain EDM01, EDM02, dan EDM03.",
        "domain": 3,
        "warna": "#A477E8",
        "fungsi": tampilkan_program_ema_hanief_melanie,
    },
    {
        "key": "nico",
        "menu": "Nicolas Cahya Pramudia",
        "nim": "202453108",
        "judul": "Evaluasi Sistem Informasi Akademik (SIAKAD)",
        "deskripsi": "Evaluasi SIAKAD Universitas Muria Kudus menggunakan COBIT 5 dengan domain DSS01, DSS02, dan MEA01.",
        "domain": 3,
        "warna": "#E5A23B",
        "fungsi": tampilkan_program_nicolas_cahya_pramudia,
    },
    {
        "key": "rifky",
        "menu": "Muhammad Rifky Prayoga",
        "nim": "202453105",
        "judul": "Program Audit Sistem Informasi",
        "deskripsi": "Program audit sistem informasi yang dikembangkan oleh Muhammad Rifky Prayoga.",
        "domain": 0,
        "warna": "#20A58B",
        "fungsi": tampilkan_program_muhammad_rifky_prayoga,
    },
]
PROG = {p["key"]: p for p in PROGRAMS}
TOTAL_DOMAIN = sum(p["domain"] for p in PROGRAMS)
WARNA_UTAMA = "#17243A"

# ==========================================
# STATE NAVIGASI
# ==========================================
if "halaman" not in st.session_state:
    st.session_state.halaman = "beranda"


def pindah(halaman):
    st.session_state.halaman = halaman


# ==========================================
# CSS
# ==========================================
css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, .stApp, button, input, textarea, select, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}
.stApp { background-color: #F3F5F9; color: #17243A; font-size: 16px; }
.block-container { padding: 2rem 2.5rem 3rem 2.5rem !important; max-width: 1180px; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stDeployButton"], [data-testid="stAppDeployButton"],
[data-testid="stToolbarActions"], footer { display: none !important; }
[data-testid="stExpandSidebarButton"], [data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"] { display: flex !important; visibility: visible !important; opacity: 1 !important; }

/* ---------- TEKS (ukuran normal) ---------- */
.stMarkdown p, .stMarkdown li { font-size: 1rem; line-height: 1.65; color: #2D3748; }
label, label p, [data-testid="stWidgetLabel"] p {
    font-size: .95rem !important; font-weight: 600 !important; color: #17243A !important;
}
h1 { font-size: 1.9rem !important; font-weight: 700 !important; color: #17243A; }
h2 { font-size: 1.5rem !important; font-weight: 700 !important; color: #17243A; }
h3 { font-size: 1.2rem !important; font-weight: 600 !important; color: #17243A; }
hr { border: none !important; border-top: 1px solid #DDE2EA !important; background: none !important; opacity: 1 !important; }

/* ---------- KARTU METRIK (warna teks dipaksa agar selalu terlihat) ---------- */
[data-testid="stMetric"] {
    background: #FFFFFF; border: 1px solid #E6EAF0; border-radius: 14px; padding: 16px 18px;
}
[data-testid="stMetricValue"], [data-testid="stMetricValue"] * {
    font-size: 1.8rem !important; font-weight: 700 !important; color: #17243A !important;
}
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] * {
    font-size: .9rem !important; font-weight: 500 !important; color: #667085 !important;
}
[data-testid="stMetricDelta"], [data-testid="stMetricDelta"] * { color: #667085 !important; }
div[data-testid="stVerticalBlockBorderWrapper"] { border-radius: 14px; }

/* ---------- SIDEBAR ---------- */
section[data-testid="stSidebar"] {
    background: #FFFFFF; border-right: 1px solid #E6EAF0;
}
section[data-testid="stSidebar"][aria-expanded="true"] { width: 270px !important; min-width: 270px !important; }
section[data-testid="stSidebar"] > div { padding-top: .5rem; }
section[data-testid="stSidebar"] [data-testid="stElementContainer"],
section[data-testid="stSidebar"] .stButton { width: 100% !important; }

section[data-testid="stSidebar"] .stButton button {
    width: 100%; min-height: 44px; padding: 0 14px;
    background: transparent; border: none; border-radius: 10px; box-shadow: none;
    justify-content: flex-start; transition: background .15s;
}
section[data-testid="stSidebar"] .stButton button > div { width: 100%; justify-content: flex-start; }
section[data-testid="stSidebar"] .stButton button [data-testid="stMarkdownContainer"] { width: 100%; text-align: left; }
section[data-testid="stSidebar"] .stButton button p {
    display: flex; align-items: center; gap: 12px; margin: 0;
    font-size: .98rem !important; font-weight: 500; color: #475467 !important; text-align: left;
}
section[data-testid="stSidebar"] .stButton button p::before {
    content: ""; flex: 0 0 9px; height: 9px; border-radius: 50%; background: var(--dot, #17243A);
}
section[data-testid="stSidebar"] .stButton button:hover { background: #F2F4F7; }
section[data-testid="stSidebar"] .stButton button:focus { box-shadow: none; outline: none; }
section[data-testid="stSidebar"] .stButton { margin-bottom: 2px; }

.brand { display: flex; align-items: center; gap: 12px; padding: 14px 6px 6px 6px; }
.brand-logo {
    width: 38px; height: 38px; border-radius: 11px; background: #17243A; color: white;
    display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 1.05rem;
}
.brand-name { font-weight: 700; font-size: 1.1rem; color: #17243A; line-height: 1.2; }
.brand-sub { font-size: .78rem; color: #98A2B3; }
.sidebar-caption { color: #98A2B3; font-size: .78rem; font-weight: 600; letter-spacing: .08em; margin: 22px 0 8px 6px; }
.sidebar-foot { margin: 36px 6px 0 6px; padding-top: 14px; border-top: 1px solid #EAECF0; color: #98A2B3; font-size: .8rem; line-height: 1.7; }

/* ---------- HALAMAN ---------- */
.main-title { color: #17243A; font-size: 1.9rem; font-weight: 700; margin-bottom: 2px; }
.main-subtitle { color: #667085; font-size: 1rem; margin-bottom: 1.4rem; }
.section-title { color: #17243A; font-size: 1.2rem; font-weight: 600; margin: 26px 0 14px 0; }

.stat-card {
    background: white; border: 1px solid #E6EAF0; border-radius: 16px; padding: 18px 20px;
}
.stat-card.dark { background: linear-gradient(135deg, #17243A 0%, #2A4468 100%); border: none; }
.stat-label { color: #667085; font-size: .9rem; font-weight: 500; }
.stat-number { color: #17243A; font-size: 2rem; font-weight: 700; margin-top: 4px; line-height: 1.2; }
.stat-card.dark .stat-label { color: #C9D6E8; }
.stat-card.dark .stat-number { color: white; }

.info-banner {
    background: white; border: 1px solid #E6EAF0; border-radius: 16px;
    padding: 18px 22px; color: #475467; margin-bottom: 18px; font-size: 1rem; line-height: 1.65;
}
.info-banner b { color: #17243A; }

.program-card {
    background: white; border: 1px solid #E6EAF0; border-radius: 16px;
    padding: 20px 22px; min-height: 130px; margin-bottom: 8px;
}
.program-card h4 { color: #17243A; font-size: 1.05rem; font-weight: 600; margin: 0 0 6px 0; }
.program-card p { color: #667085; font-size: .93rem; line-height: 1.6; margin: 0; }

.page-header {
    background: white; padding: 18px 24px; border-radius: 16px;
    border: 1px solid #E6EAF0; margin-bottom: 18px;
}
.page-header .t { font-size: 1.4rem; font-weight: 700; color: #17243A; margin: 0; }
.page-header .s { font-size: .95rem; color: #667085; margin: 2px 0 0 0; }
.nim {
    display: inline-block; margin-left: 8px; padding: 2px 9px; border-radius: 999px;
    background: #F2F4F7; color: #667085; font-size: .78rem; font-weight: 600;
    letter-spacing: .02em; vertical-align: middle;
}
</style>
"""

# warna per anggota
for p in PROGRAMS:
    k, c = p["key"], p["warna"]
    css += f"""
<style>
.st-key-nav_{k} {{ --dot: {c}; }}
section[data-testid="stSidebar"] .st-key-nav_{k} button[data-testid="stBaseButton-primary"] {{ background: {c}1F; }}
section[data-testid="stSidebar"] .st-key-nav_{k} button[data-testid="stBaseButton-primary"] p {{ color: {c} !important; font-weight: 600; }}
.st-key-open_{k} button {{ background: {c}; border: none; border-radius: 9px; min-height: 38px; padding: 0 18px; }}
.st-key-open_{k} button p {{ color: #fff !important; font-weight: 600; font-size: .92rem !important; }}
.st-key-open_{k} button:hover {{ filter: brightness(1.08); }}
.kartu-{k} {{ border-top: 4px solid {c}; }}
</style>
"""
css += f"""
<style>
.st-key-nav_beranda {{ --dot: {WARNA_UTAMA}; }}
section[data-testid="stSidebar"] .st-key-nav_beranda button[data-testid="stBaseButton-primary"] {{ background: #EAEFF6; }}
section[data-testid="stSidebar"] .st-key-nav_beranda button[data-testid="stBaseButton-primary"] p {{ color: {WARNA_UTAMA} !important; font-weight: 600; }}
</style>
"""
st.markdown(css, unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-logo">A</div>
            <div>
                <div class="brand-name">Audit System</div>
                <div class="brand-sub">Sistem Informasi</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    aktif = st.session_state.halaman

    st.markdown('<div class="sidebar-caption">MENU</div>', unsafe_allow_html=True)
    st.button("Beranda", key="nav_beranda", on_click=pindah, args=("beranda",),
              type="primary" if aktif == "beranda" else "secondary")

    st.markdown('<div class="sidebar-caption">MENU PROGRAM</div>', unsafe_allow_html=True)
    for p in PROGRAMS:
        st.button(p["menu"], key=f'nav_{p["key"]}', on_click=pindah, args=(p["key"],),
                  type="primary" if aktif == p["key"] else "secondary")

    st.markdown(
        '<div class="sidebar-foot"><b>UAS Audit Sistem Informasi</b><br>Kelompok, 4 anggota</div>',
        unsafe_allow_html=True,
    )


# ==========================================
# HALAMAN BERANDA
# ==========================================
def halaman_beranda():
    st.markdown(
        '<div class="main-title">Dashboard</div>'
        '<div class="main-subtitle">Platform integrasi program Audit Sistem Informasi.</div>',
        unsafe_allow_html=True,
    )

    kolom = st.columns(4, gap="medium")
    data = [
        ("Anggota Kelompok", f"{len(PROGRAMS):02d}", "dark"),
        ("Program Terintegrasi", f"{len(PROGRAMS):02d}", ""),
        ("Domain Audit", f"{TOTAL_DOMAIN:02d}", ""),
        ("Kerangka Kerja", "COBIT", ""),
    ]
    for col, (label, nilai, gaya) in zip(kolom, data):
        col.markdown(
            f'<div class="stat-card {gaya}"><div class="stat-label">{label}</div>'
            f'<div class="stat-number">{nilai}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-title">Program Audit</div>', unsafe_allow_html=True)

    for baris in (PROGRAMS[:2], PROGRAMS[2:]):
        kolom = st.columns(2, gap="medium")
        for col, p in zip(kolom, baris):
            with col:
                st.markdown(
                    f"""
                    <div class="program-card kartu-{p['key']}">
                        <h4>{p['menu']} <span class="nim">{p['nim']}</span></h4>
                        <p>{p['deskripsi']}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.button("Buka program", key=f"open_{p['key']}",
                          on_click=pindah, args=(p["key"],))
        st.write("")


# ==========================================
# HALAMAN PROGRAM
# ==========================================
class SidebarKeTengah:
    """Mengalihkan st.sidebar milik program ke halaman tengah.
    - Kotak input hanya dibuat kalau program memang memakai sidebar.
    - Judul/heading di sidebar (header, subheader, title, markdown '#...') dibuang."""

    def __init__(self, slot):
        self._slot = slot
        self._box = None

    def _kotak(self):
        if self._box is None:
            self._box = self._slot.container(border=True)
        return self._box

    def __getattr__(self, nama):
        if nama in ("header", "subheader", "title"):
            return lambda *a, **k: None
        if nama in ("markdown", "write"):
            def _md(*a, **k):
                if a and isinstance(a[0], str) and a[0].lstrip().startswith("#"):
                    return None
                return getattr(self._kotak(), nama)(*a, **k)
            return _md
        return getattr(self._kotak(), nama)

    def __enter__(self):
        return self._kotak().__enter__()

    def __exit__(self, *args):
        return self._kotak().__exit__(*args)


def halaman_program(p):
    st.markdown(
        f"""
        <div class="page-header" style="border-left: 6px solid {p['warna']};">
            <div class="t">{p['menu']} <span class="nim">{p['nim']}</span></div>
            <div class="s">{p['judul']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    sidebar_asli = st.sidebar
    st.sidebar = SidebarKeTengah(st.container())
    try:
        p["fungsi"]()
    except Exception as e:
        st.error(f"Terjadi error pada program {p['menu']}: {e}")
        st.exception(e)
    finally:
        st.sidebar = sidebar_asli


# ==========================================
# ROUTER
# ==========================================
h = st.session_state.halaman
if h == "beranda":
    halaman_beranda()
else:
    halaman_program(PROG[h])