import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Form Pendaftaran Seminar Teknologi",
    page_icon="🎓",
    layout="centered",
)


st.title("Form Pendaftaran Seminar Teknologi")
st.write(
    "Silakan lengkapi formulir di bawah ini dengan data yang benar untuk mendaftar Seminar Teknologi Kampus."
)

# session staet
if "peserta" not in st.session_state:
    st.session_state["peserta"] = []

# form daftar
with st.form("form_pendaftaran"):
    nama = st.text_input("Nama lengkap")
    nim = st.text_input("NIM", max_chars=10, help="Masukkan 10 digit angka.")
    email = st.text_input("Email")
    program_studi = st.selectbox(
        "Program studi",
        [
            "Sistem Informasi",
            "Teknik Informatika",
            "Manajemen Informatika",
        ],
    )
    semester = st.number_input(
        "Semester",
        min_value=1,
        max_value=14,
        value=1,
        step=1,
    )
    jenis_kelamin = st.radio(
        "Jenis kelamin",
        ["Laki-laki", "Perempuan"],
        horizontal=True,
    )
    sesi = st.multiselect(
        "Sesi yang diikuti",
        [
            "Sesi 1: AI untuk Pemula",
            "Sesi 2: Web Development",
            "Sesi 3: Data Science",
        ],
    )
    alasan = st.text_area("Alasan mengikuti(*)")
    pernyataan = st.checkbox("Saya menyatakan bahwa data yang saya isi adalah benar.")

    submitted = st.form_submit_button("Daftar")


if submitted:
    errors = []

    nama_bersih = nama.strip()
    nim_bersih = nim.strip()
    email_bersih = email.strip()

    if not nama_bersih:
        errors.append("Nama lengkap wajib diisi.")

    if not (nim_bersih.isdigit() and len(nim_bersih) == 10):
        errors.append("NIM wajib terdiri dari 10 digit angka.")

    if "@" not in email_bersih or "." not in email_bersih:
        errors.append("Email harus mengandung karakter '@' dan '.'.")

    if len(sesi) < 1:
        errors.append("Pilih minimal 1 sesi yang diikuti.")

    if not pernyataan:
        errors.append("Anda wajib mencentang pernyataan bahwa data benar.")

    if errors:
        for pesan_error in errors:
            st.error(pesan_error)
    else:
        st.session_state["peserta"].append(
            {
                "Nama Lengkap": nama_bersih,
                "NIM": nim_bersih,
                "Email": email_bersih,
                "Program Studi": program_studi,
                "Semester": int(semester),
                "Jenis Kelamin": jenis_kelamin,
                "Sesi yang Diikuti": ", ".join(sesi),
                "Alasan Mengikuti": alasan.strip(),
            }
        )
        st.success(f"Terima kasih, {nama_bersih}! Pendaftaran berhasil.")


st.subheader("Daftar Peserta")

if len(st.session_state["peserta"]) > 0:
    df_peserta = pd.DataFrame(st.session_state["peserta"])

    st.metric(label="Jumlah Pendaftar", value=len(df_peserta))
    st.dataframe(df_peserta, use_container_width=True)

else:
    st.info("Belum ada peserta yang mendaftar.")