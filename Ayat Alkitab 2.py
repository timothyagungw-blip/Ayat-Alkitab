import pandas as pd
import streamlit as st

st.set_page_config(page_title="Ayat Alkitab Pilihan", page_icon="📖")
st.title("📖 Ayat Alkitab Natal dari Keluarga Besar Moesono")
st.write("Vellysa@2026")
st.write("Pilih kategorimu dan dapatkan satu ayat Alkitab spesial:")

# Ganti SHEET_ID dan gid masing-masing ya gaes
SHEET_ID = "1n0rXtoiccaj_QQx7k_S6Rh0eCR8j78XEkqcEN4kyyNc"
GID_MAP = {
    "Yunior": "0",          # Sheet1
    "SMP": "1833611255",    # Sheet2
    "SMA": "1041894239",    # Sheet3
    "Senior": "972234991",  # Sheet4
}

@st.cache_data(ttl=60)
def ambil_ayat(gid):
    url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={gid}"
    df = pd.read_csv(url)
    return df.iloc[:, 0].dropna().tolist()

nama = st.text_input("Siapa namamu?")
kategori = st.selectbox("Kategori", list(GID_MAP.keys()))

if st.button("Ambil Ayat ✨"):
    if not nama.strip():
        st.warning("Isi namamu dulu ya!")
    else:
        daftar_ayat = ambil_ayat(GID_MAP[kategori])
        if daftar_ayat:
            ayat_terpilih = pd.Series(daftar_ayat).sample(1).iloc[0]
            st.success(f"Halo *{nama.strip()}* ({kategori}), ini ayat untukmu:")
            st.info(f"“{ayat_terpilih}”")
            st.balloons()
        else:
            st.error("Belum ada ayat di sheet kategori ini.")
