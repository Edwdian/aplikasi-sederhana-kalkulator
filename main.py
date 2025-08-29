import streamlit as st

st.title("Aplikasi Sederhana 🚀")

menu = st.sidebar.selectbox("Pilih Fitur", ["Kalkulator", "Konversi Suhu", "Fibonacci"])


# 1. KALKULATOR
if menu == "Kalkulator":
    st.subheader("🧮 Kalkulator")

    # Input angka
    a = st.number_input("Masukkan angka pertama", value=0.0)
    b = st.number_input("Masukkan angka kedua", value=0.0)

    # Pilih operasi
    operasi = st.selectbox("Pilih operasi", ["+", "-", "*", "/"])

    if st.button("Hitung"):
        if operasi == "+":
            hasil = a + b
        elif operasi == "-":
            hasil = a - b
        elif operasi == "*":
            hasil = a * b
        elif operasi == "/":
            if b == 0:
                st.error("Tidak bisa dibagi dengan 0!")
                hasil = None
            else:
                hasil = a / b
        
        if hasil is not None:
            st.success(f"Hasil: {hasil}")


# 2. KONVERSI SUHU
elif menu == "Konversi Suhu":
    st.subheader("🌡️ Konversi Suhu")

    # Input suhu
    suhu = st.number_input("Masukkan nilai suhu", value=0.0)

    # Pilih satuan asal dan tujuan
    asal = st.selectbox("Dari", ["Celcius", "Reamur", "Fahrenheit"])
    tujuan = st.selectbox("Ke", ["Celcius", "Reamur", "Fahrenheit"])

    if st.button("Konversi"):
        # Ubah ke Celcius dulu
        if asal == "Celcius":
            c = suhu
        elif asal == "Reamur":
            c = suhu * 5/4
        elif asal == "Fahrenheit":
            c = (suhu - 32) * 5/9

        # Ubah dari Celcius ke tujuan
        if tujuan == "Celcius":
            hasil = c
        elif tujuan == "Reamur":
            hasil = c * 4/5
        elif tujuan == "Fahrenheit":
            hasil = (c * 9/5) + 32

        st.success(f"Hasil: {hasil:.2f} {tujuan}")


# 3. FIBONACCI
else:
    st.subheader("🔢 Deret Fibonacci")

    n = st.number_input("Masukkan jumlah bilangan (n)", min_value=1, step=1)

    if st.button("Generate"):
        a, b = 0, 1
        deret = []

        for _ in range(int(n)):
            deret.append(a)
            a, b = b, a + b

        st.write("Deret Fibonacci:", deret)
