import streamlit as st
import pandas as pd
import sqlite3
import json
from datetime import datetime

import bd
import contact
import chat
import poll
import map_point

# ==================== НАСТРОЙКА СТРАНИЦЫ ====================
st.set_page_config(
    page_title="СНТ «Ясень-2»",
    page_icon="🌳",
    layout="wide"
)

bd.init_db()

# ==================== Общие функции ====================

def get_active_polls():
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "SELECT id, question, options, created_by, created_at FROM polls WHERE is_active=1 ORDER BY id DESC"
    )
    polls = c.fetchall()
    conn.close()
    return polls

# ==================== БОКОВОЕ МЕНЮ ====================
# Инициализация имени пользователя
if "username" not in st.session_state:
    st.session_state.username = "Дачник"

st.sidebar.title("🌳 СНТ «Ясень-2»")
st.sidebar.markdown("---")

# Выбор имени пользователя
username = st.sidebar.text_input(
    "Ваше имя",
    value=st.session_state.username,
    key="username_input"
)
st.session_state.username = username if username else "Дачник"

st.sidebar.markdown("---")
menu = st.sidebar.radio("Навигация", [
    "Главная",
    "Объявления",
    "Карта участков",
    "🗳️ Голосования",
    "Платежи",
    "💬 Чат дачников",
    "Контакты"
])

# ==================== СТРАНИЦА: ГЛАВНАЯ ====================
if menu == "Главная":
    st.title("🌳 СНТ «Ясень-2»")
    st.markdown(f"**Добро пожаловать, {st.session_state.username}!**")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Всего участков", "120")
    col2.metric("Задолженность", "45 000 ₽")
    
    # Количество активных голосований
    active_polls = get_active_polls()
    col3.metric("Активных голосований", len(active_polls))
    
    if len(active_polls) > 0:
        st.warning(f"📢 Активных голосований: {len(active_polls)}! Перейдите в раздел 'Голосования'")
    
    st.markdown("---")
    st.subheader("📅 Ближайшие события")
    events = [
        ("26 июня", "Субботник в 10:00"),
        ("30 июня", "Оплата членских взносов"),
    ]
    for date, event in events:
        st.info(f"**{date}** — {event}")

# ==================== СТРАНИЦА: ОБЪЯВЛЕНИЯ ====================
elif menu == "Объявления":
    st.subheader("📢 Актуальные объявления")
    
    news = [
        ("20.06.2026", "Субботник 26 июня в 10:00. Сбор у правления."),
        ("18.06.2026", "Отключение воды 22.06 с 9:00 до 17:00"),
        ("15.06.2026", "Собрание членов СНТ 5 июля в 11:00"),
    ]
    
    for date, text in news:
        with st.container(border=True):
            st.markdown(f"**{date}**")
            st.write(text)
    
    # Форма добавления объявления (только для председателя)
    if st.session_state.username == "Председатель":
        with st.expander("➕ Добавить объявление (только для правления)"):
            new_date = st.date_input("Дата", datetime.now())
            new_text = st.text_area("Текст объявления")
            if st.button("Опубликовать"):
                st.success(f"Объявление от {new_date} добавлено!")
                # В реальном проекте сохраняйте в БД

# ==================== СТРАНИЦА: КАРТА УЧАСТКОВ ====================
elif menu == "Карта участков":
    map_point.run_map_point()

# ==================== СТРАНИЦА: ГОЛОСОВАНИЯ ====================
elif menu == "🗳️ Голосования":
    poll.run_poll()

# ==================== СТРАНИЦА: ПЛАТЕЖИ ====================
elif menu == "Платежи":
    st.subheader("💰 Ведомость взносов")
    
    # Данные платежей (в реальности из БД)
    payments = pd.DataFrame({
        "Месяц": ["Июнь", "Июль", "Август", "Сентябрь"],
        "Собрано": [50000, 45000, 60000, 55000],
        "Долг": [5000, 10000, 5000, 8000]
    })
    
    col1, col2 = st.columns(2)
    with col1:
        st.bar_chart(payments.set_index("Месяц")["Собрано"])
    with col2:
        st.bar_chart(payments.set_index("Месяц")["Долг"])
    
    st.dataframe(payments, use_container_width=True)
    
    # Информация о задолженности
    total_debt = payments["Долг"].sum()
    st.metric("Общая задолженность", f"{total_debt} ₽")

# ==================== СТРАНИЦА: ЧАТ ====================
elif menu == "💬 Чат дачников":
    chat.run_chat()

# ==================== СТРАНИЦА: КОНТАКТЫ ====================
elif menu == "Контакты":
    contact.run_contact()

# ==================== ЗАПУСК ====================
if __name__ == "__main__":
    # Streamlit сам запускает скрипт
    pass