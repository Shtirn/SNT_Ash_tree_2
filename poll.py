import streamlit as st
import sqlite3
import json

from datetime import datetime

# ==================== ФУНКЦИИ ГОЛОСОВАНИЙ ====================
def create_poll(question, options, created_by):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "INSERT INTO polls (question, options, created_by, created_at) VALUES (?, ?, ?, ?)",
        (question, json.dumps(options), created_by, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    poll_id = c.lastrowid
    conn.commit()
    conn.close()
    return poll_id

def get_active_polls():
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "SELECT id, question, options, created_by, created_at FROM polls WHERE is_active=1 ORDER BY id DESC"
    )
    polls = c.fetchall()
    conn.close()
    return polls

def get_poll_results(poll_id):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "SELECT option_index, COUNT(*) FROM votes WHERE poll_id=? GROUP BY option_index",
        (poll_id,)
    )
    results = c.fetchall()
    conn.close()
    return dict(results)

def vote(poll_id, username, option_index):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    try:
        c.execute(
            "INSERT INTO votes (poll_id, username, option_index, voted_at) VALUES (?, ?, ?, ?)",
            (poll_id, username, option_index, datetime.now().strftime("%Y-%m-%d %H:%M"))
        )
        conn.commit()
        success = True
    except sqlite3.IntegrityError:
        success = False
    conn.close()
    return success

def get_user_vote(poll_id, username):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "SELECT option_index FROM votes WHERE poll_id=? AND username=?",
        (poll_id, username)
    )
    result = c.fetchone()
    conn.close()
    return result[0] if result else None

def close_poll(poll_id):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute("UPDATE polls SET is_active=0 WHERE id=?", (poll_id,))
    conn.commit()
    conn.close()

def get_archived_polls(limit=10):
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    c.execute(
        "SELECT id, question, created_at FROM polls WHERE is_active=0 ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    archived = c.fetchall()
    conn.close()
    return archived

def run_poll():
    st.subheader("🗳️ Голосования СНТ")
    
    # Создание голосования (только председатель)
    with st.expander("➕ Создать голосование (только для правления)"):
        if st.session_state.username == "Председатель":
            question = st.text_input("Вопрос для голосования")
            options_text = st.text_area(
                "Варианты ответов (каждый с новой строки)",
                "За\nПротив\nВоздержался"
            )
            if st.button("Создать голосование"):
                options = [opt.strip() for opt in options_text.split('\n') if opt.strip()]
                if question and len(options) >= 2:
                    poll_id = create_poll(question, options, "Председатель")
                    st.success(f"✅ Голосование создано! ID: {poll_id}")
                    st.rerun()
                else:
                    st.error("❌ Введите вопрос и минимум 2 варианта")
        else:
            st.warning("⚠️ Только председатель может создавать голосования")
    
    # Список активных голосований
    polls = get_active_polls()
    if not polls:
        st.info("Нет активных голосований")
    else:
        for poll in polls:
            poll_id, question, options_json, created_by, created_at = poll
            options = json.loads(options_json)
            
            with st.container(border=True):
                st.markdown(f"**{question}**")
                st.caption(f"Создал: {created_by} | {created_at}")
                
                user_vote = get_user_vote(poll_id, st.session_state.username)
                
                if user_vote is None:
                    cols = st.columns(len(options))
                    for i, option in enumerate(options):
                        if cols[i].button(f"{option}", key=f"vote_{poll_id}_{i}"):
                            if vote(poll_id, st.session_state.username, i):
                                st.success(f"✅ Вы проголосовали за: {option}")
                                st.rerun()
                            else:
                                st.error("❌ Ошибка или вы уже голосовали")
                else:
                    st.info(f"✅ Вы проголосовали: **{options[user_vote]}**")
                
                # Результаты
                results = get_poll_results(poll_id)
                total_votes = sum(results.values())
                
                if total_votes > 0:
                    st.write("📊 **Результаты:**")
                    for i, option in enumerate(options):
                        count = results.get(i, 0)
                        percent = (count / total_votes) * 100
                        st.progress(percent / 100, text=f"{option}: {count} голосов ({percent:.1f}%)")
                    st.caption(f"Всего проголосовало: {total_votes}")
                else:
                    st.caption("Пока нет голосов")
                
                # Закрыть голосование (только председатель)
                if st.session_state.username == "Председатель":
                    if st.button(f"🔒 Закрыть голосование", key=f"close_{poll_id}"):
                        close_poll(poll_id)
                        st.success("Голосование закрыто!")
                        st.rerun()
    
    # Архив голосований
    with st.expander("📜 Архив голосований"):
        archived = get_archived_polls()
        if archived:
            for poll_id, question, created_at in archived:
                st.write(f"• {question} *({created_at})*")
        else:
            st.write("Нет завершённых голосований")
