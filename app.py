import streamlit as st
from data import *

# Judul dashboard
def judul():
    st.title("Dashboard COVID-19")
    st.write("📊 Selamat Datang di Dashboard Interaktif untuk Menganalisis Data COVID-19 di Indonesia")

# Fungsi Footer dengan Nama dan NPM


# Sidebar Navigasi
st.sidebar.title("Navigasi")
menu = st.sidebar.radio("Pilih Halaman", ["Home", "Halaman Data"])

# Logika Halaman
if menu == "Home":
    judul()
    year = select_year()
    df = load_data()
    df_filtered = filter_data(df, year)
    kolom(df_filtered)
    pie_chart1(df_filtered)

elif menu == "Halaman Data":
    judul()
    year = select_year()
    df = load_data()
    df_filtered = filter_data(df, year)
    show_data(df_filtered)



