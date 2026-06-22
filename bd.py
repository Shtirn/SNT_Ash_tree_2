import streamlit as st
import pandas as pd
import sqlite3
import json
from datetime import datetime
import folium
from streamlit_folium import st_folium


# ==================== ИНИЦИАЛИЗАЦИЯ БАЗЫ ДАННЫХ ====================
def init_db():
    conn = sqlite3.connect('snt.db')
    c = conn.cursor()
    
    # Таблица чата
    c.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            text TEXT,
            timestamp TEXT
        )
    ''')
    
    # Таблица голосований
    c.execute('''
        CREATE TABLE IF NOT EXISTS polls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT,
            options TEXT,
            created_by TEXT,
            created_at TEXT,
            is_active INTEGER DEFAULT 1
        )
    ''')
    
    # Таблица голосов
    c.execute('''
        CREATE TABLE IF NOT EXISTS votes (
            poll_id INTEGER,
            username TEXT,
            option_index INTEGER,
            voted_at TEXT,
            PRIMARY KEY (poll_id, username)
        )
    ''')
    
    conn.commit()
    conn.close()