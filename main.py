import streamlit as st

st.title("Aplikasi Sederhana 🚀")

menu = st.sidebar.selectbox("Pilih Fitur", ["Kalkulator", "Konversi Suhu", "Fibonacci"])

# 1. Kalkulator
if menu == "Kalkulator":
    st.subheader("🧮 Kalkulator")
    a = st.number_input("Angka pertama", value=0.0)
    b = st.number_input("Angka kedua", value=0.0)
    op = st.selectbox("Operator", ["+", "-", "*", "/"])
    if st.button("Hitung"):
        try:
            hasil = eval(f"{a}{op}{b}")
            st.success(f"Hasil = {hasil}")
        except ZeroDivisionError:
            st.error("Error: Tidak bisa dibagi 0!")

# 2. Konversi Suhu
elif menu == "Konversi Suhu":
    st.subheader("🌡️ Konversi Suhu")
    x = st.number_input("Masukkan nilai suhu", value=0.0)
    asal = st.selectbox("Dari", ["Celcius", "Reamur", "Fahrenheit"])
    tujuan = st.selectbox("Ke", ["Celcius", "Reamur", "Fahrenheit"])

    def to_celcius(v, satuan):
        return v if satuan=="Celcius" else v*5/4 if satuan=="Reamur" else (v-32)*5/9

    def from_celcius(c, satuan):
        return c if satuan=="Celcius" else c*4/5 if satuan=="Reamur" else c*9/5+32

    if st.button("Konversi"):
        hasil = from_celcius(to_celcius(x, asal), tujuan)
        st.success(f"Hasil = {hasil:.2f} {tujuan}")


# 3. Fibonacci
else:
    st.subheader("🔢 Deret Fibonacci")
    n = st.number_input("Masukkan n", min_value=1, step=1)
    if st.button("Generate"):
        a, b, deret = 0, 1, []
        for _ in range(int(n)):
            deret.append(a)
            a, b = b, a+b
        st.write("Deret:", deret)
