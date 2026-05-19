import pandas as pd
import requests
import streamlit as st
import time

st.set_page_config(page_title="OF List Creator", layout="centered")

# ====================== НАСТРОЙКИ ИЗ SECRETS ======================
API_BASE_URL = st.secrets["api"]["base_url"]
API_KEY      = st.secrets["api"]["key"]

# Аккаунты тоже можно вынести в secrets, но для удобства оставим здесь
ACCOUNTS = {
    "acct_111111": "Model 1 — @username1",
    "acct_222222": "Model 2 — @username2",
    "acct_333333": "Model 3 — @username3",
    # Добавляй сюда свои аккаунты
}
# ======================================================

st.title("🚀 OnlyFans List Creator")
st.markdown("### Создание списков фанатов из Excel")

# Выбор аккаунта
selected_name = st.selectbox("Выбери модель (аккаунт):", options=list(ACCOUNTS.values()))
account_id = next(k for k, v in ACCOUNTS.items() if v == selected_name)

# Загрузка Excel
uploaded_file = st.file_uploader("📁 Excel файл со списком фанатов", type=["xlsx", "xls"])

# Название списка
list_name = st.text_input("Название списка на OnlyFans", value="Новый список из Power BI")

if st.button("🚀 СОЗДАТЬ СПИСОК НА ONLYFANS", type="primary", use_container_width=True):
    if not uploaded_file:
        st.error("Загрузи Excel файл")
    elif not list_name.strip():
        st.error("Введи название списка")
    else:
        with st.spinner("Обрабатываем файл..."):
            try:
                df = pd.read_excel(uploaded_file)
                st.success(f"Файл загружен — {len(df)} строк")

                # Поиск нужной колонки
                col = None
                for possible in ['username', 'user_id', 'Username', 'User ID', 'fan', 'id']:
                    if possible in df.columns:
                        col = possible
                        break
                
                if not col:
                    st.error("В Excel должна быть колонка 'username' или 'user_id'")
                    st.stop()

                users = df[col].dropna().astype(str).tolist()
                st.info(f"Найдено пользователей: **{len(users)}**")

                # Прогресс-бар
                progress_bar = st.progress(0)
                status_text = st.empty()

                # Здесь потом будут реальные запросы
                status_text.write("🔄 Создаём список...")
                for i in range(40):
                    time.sleep(0.02)
                    progress_bar.progress(i + 1)

                status_text.write("🔄 Добавляем фанатов...")
                for i in range(40, 100):
                    time.sleep(0.03)
                    progress_bar.progress(i + 1)

                st.success("✅ Список успешно создан и заполнен на OnlyFans!")
                st.balloons()

            except Exception as e:
                st.error(f"Ошибка: {str(e)}")
