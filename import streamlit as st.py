import streamlit as st
import sqlite3

conn = sqlite3.connect("pesan.db", check_same_thread=False)
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pesan TEXT
)
""")

st.title("Pesan Anonim")

pesan = st.text_area("Tulis pesan anonim")

if st.button("Kirim"):
    c.execute("INSERT INTO messages (pesan) VALUES (?)", (pesan,))
    conn.commit()
    st.success("Pesan terkirim!")

st.divider()

if st.checkbox("Lihat Pesan"):
    data = c.execute("SELECT * FROM messages").fetchall()

    for row in data:
        st.write("📩", row[1])