import streamlit as st
from datetime import date
from storage import load_tasks, add_task

st.set_page_config(page_title="Додати завдання", page_icon="➕")

if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

st.title("➕ Додати нове завдання")

with st.form("add_task_form"):
    title = st.text_input("Назва завдання *", placeholder="Наприклад: Здати лабораторну роботу")
    description = st.text_area("Опис завдання", placeholder="Деталі або нотатки...")
    
    col1, col2 = st.columns(2)
    with col1:
        priority = st.selectbox("Пріоритет", ["Низький", "Середній", "Високий"], index=1)
    with col2:
        due_date = st.date_input("Термін виконання", min_value=date.today())

    submitted = st.form_submit_button("Зберегти завдання", type="primary")

    if submitted:
        errors = []
        if not title or not title.strip():
            errors.append("Назва завдання не може бути порожньою.")
        elif len(title.strip()) < 3:
            errors.append("Назва повинна містити щонайменше 3 символи.")
        elif len(title.strip()) > 100:
            errors.append("Назва занадто довга (максимум 100 символів).")
            
        if len(description) > 500:
            errors.append("Опис не може перевищувати 500 символів.")

        if any(t["title"].lower() == title.strip().lower() and not t["completed"] for t in st.session_state.tasks):
            errors.append("Активне завдання з такою назвою вже існує.")

        if errors:
            for err in errors:
                st.error(f"⚠️ {err}")
        else:
            st.session_state.tasks = add_task(
                st.session_state.tasks,
                title=title,
                description=description,
                priority=priority,
                due_date=str(due_date)
            )
            st.success(f"✅ Завдання «{title.strip()}» успішно додано!")