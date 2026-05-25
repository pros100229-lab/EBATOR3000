import streamlit as st
import sqlite3

st.set_page_config(layout="centered")

def init_db():
    return sqlite3.connect('Factory')

conn = init_db()

if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.role = None

if not st.session_state.logged_in:
    st.title("Вход")
    
    with st.form("login_form"):
        username = st.text_input("Логин")
        password = st.text_input("Пароль", type="password")
        submit = st.form_submit_button("Войти")
        
        if submit:
            c = conn.cursor()
            c.execute("SELECT role FROM users WHERE username=? AND password=?", (username, password))
            result = c.fetchone()
            
            if result:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.role = result[0]
                st.success("Вы авторизовались!")
                st.rerun()
            else:
                st.error("Неверный логин или пароль")

else:
    col1, col2 = st.columns([4, 1])
    with col1:
        st.title(f"{st.session_state.username} ({st.session_state.role})")
    with col2:
        if st.button("Выход"):
            st.session_state.logged_in = False
            st.rerun()
    
    st.divider()
    
    if st.session_state.role == "admin":
        st.subheader("Администратор")
        
        tab1, tab2 = st.tabs(["Пользователи", "Статистика"])
        
        with tab1:
            st.write("Список пользователей:")
            c = conn.cursor()
            c.execute("SELECT username, role FROM users")
            users = c.fetchall()
            for user, role in users:
                col1, col2, col3 = st.columns([2, 1, 1])
                with col1:
                    st.text(f"{user}")
                with col2:
                    st.text(role)
              
        
        with tab2:
            c = conn.cursor()
            c.execute("SELECT COUNT(*) FROM users")
            count = c.fetchone()[0]
            st.metric("Всего пользователей", count)
    
    else:
        st.subheader("Личный кабинет")
        st.write(f"Добро пожаловать, **{st.session_state.username}**!")
        st.write("Это пространство для обычных пользователей.")
        st.write(f"Статус: {st.session_state.role}")


##Запуск: в терминале написать pip install streamlit, затем в терминале написать streamlit run main.py
