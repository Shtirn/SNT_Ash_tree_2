import streamlit as st
import sqlite3
from datetime import datetime

# ==================== ФУНКЦИИ ЧАТА ====================
def save_message(username, text):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "INSERT INTO messages (username, text, timestamp) VALUES (?, ?, ?)",
        (username, text, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()
    conn.close()

def get_messages(limit=100):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "SELECT username, text, timestamp FROM messages ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    messages = c.fetchall()
    conn.close()
    return list(reversed(messages))

def run_chat():
    st.subheader("💬 Общий чат СНТ")
    
    # Отображение сообщений
    messages = get_messages(50)
    for username, text, timestamp in messages:
        with st.chat_message("user" if username != "Система" else "assistant"):
            st.write(f"**{username}** *({timestamp})*")
            st.write(text)
    
    # Поле ввода
    prompt = st.chat_input("Напишите сообщение...")
    if prompt:
        save_message(st.session_state.username, prompt)
        st.rerun()
    
    # Очистка чата (только председатель)
    if st.session_state.username == "Председатель":
        if st.button("🗑️ Очистить чат (для правления)"):
            conn = sqlite3.connect('snt.db')
            c = conn.cursor()
            c.execute("DELETE FROM messages")
            conn.commit()
            conn.close()
            st.success("Чат очищен!")
            st.rerun()