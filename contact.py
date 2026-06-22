import streamlit as st

def run_contact():
    st.subheader("📞 Контакты правления")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        **Председатель:**  
        Иванов Иван Иванович  
        📱 +7-XXX-XX-XX  
        📧 pred@berezka.ru
        
        **Бухгалтер:**  
        Петрова Мария Сергеевна  
        📱 +7-YYY-YY-YY  
        📧 buh@berezka.ru
        """)
    
    with col2:
        st.markdown("""
        **Юрист:**  
        Сидоров Алексей Петрович  
        📱 +7-ZZZ-ZZ-ZZ  
        📧 law@berezka.ru
        
        **Часы работы правления:**  
        Сб: 10:00 - 14:00  
        Вс: 10:00 - 13:00
        """)
    
    st.markdown("---")
    st.info("📩 Общие вопросы: snt@berezka.ru")