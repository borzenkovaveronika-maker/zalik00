import streamlit as st
from storage import load_tasks, save_tasks

st.set_page_config(page_title="Менеджер завдань", page_icon="✅", layout="wide")

if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

st.title("📋 Список завдань")

with st.sidebar:
    st.header("🔍 Фільтри")
    status_filter = st.radio("Статус виконання:", ["Усі", "Активні", "Виконані"])
    priority_filter = st.multiselect(
        "Пріоритет:",
        ["Низький", "Середній", "Високий"],
        default=["Низький", "Середній", "Високий"]
    )
    search_query = st.text_input("Пошук за назвою:")

tasks = st.session_state.tasks
total_count = len(tasks)
completed_count = sum(1 for t in tasks if t["completed"])
active_count = total_count - completed_count

col1, col2, col3 = st.columns(3)
col1.metric("Усього завдань", total_count)
col2.metric("Активні", active_count)
col3.metric("Виконані", completed_count)

st.divider()

filtered_tasks = []
for task in tasks:
    if status_filter == "Активні" and task["completed"]:
        continue
    if status_filter == "Виконані" and not task["completed"]:
        continue
    if task["priority"] not in priority_filter:
        continue
    if search_query.strip().lower() not in task["title"].lower():
        continue
    filtered_tasks.append(task)

if not filtered_tasks:
    st.info("Завдань не знайдено. Перейдіть на сторінку «Додати завдання» у меню зліва.")
else:
    for task in filtered_tasks:
        with st.container(border=True):
            c1, c2, c3 = st.columns([0.08, 0.72, 0.20])
            
            is_done = c1.checkbox(
                "Виконано",
                value=task["completed"],
                key=f"chk_{task['id']}",
                label_visibility="collapsed"
            )
            if is_done != task["completed"]:
                task["completed"] = is_done
                save_tasks(st.session_state.tasks)
                st.rerun()

            title_display = f"~~{task['title']}~~" if task["completed"] else f"**{task['title']}**"
            c2.markdown(f"### {title_display}")
            if task["description"]:
                c2.caption(task["description"])

            priority_colors = {"Високий": "🔴", "Середній": "🟡", "Низький": "🟢"}
            icon = priority_colors.get(task["priority"], "⚪")
            c3.markdown(f"**Пріоритет:** {icon} {task['priority']}")
            c3.markdown(f"**Дедлайн:** 📅 `{task['due_date']}`")