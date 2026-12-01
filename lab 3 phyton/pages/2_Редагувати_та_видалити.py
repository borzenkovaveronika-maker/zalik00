import streamlit as st
from datetime import datetime
from storage import load_tasks, update_task, delete_task

st.set_page_config(page_title="Редагування завдань", page_icon="✏️")

if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

st.title("✏️ Редагування та видалення завдань")

tasks = st.session_state.tasks

if not tasks:
    st.warning("Список завдань порожній. Немає чого редагувати.")
    st.stop()

task_options = {f"#{t['id']} — {t['title']} ({'Виконано' if t['completed'] else 'Активне'})": t for t in tasks}
selected_label = st.selectbox("Оберіть завдання:", list(task_options.keys()))
selected_task = task_options[selected_label]

st.divider()

with st.form("edit_task_form"):
    new_title = st.text_input("Назва завдання *", value=selected_task["title"])
    new_desc = st.text_area("Опис", value=selected_task["description"])
    
    col1, col2, col3 = st.columns(3)
    with col1:
        priorities = ["Низький", "Середній", "Високий"]
        p_idx = priorities.index(selected_task["priority"]) if selected_task["priority"] in priorities else 1
        new_priority = st.selectbox("Пріоритет", priorities, index=p_idx)
    with col2:
        parsed_date = datetime.strptime(selected_task["due_date"], "%Y-%m-%d").date()
        new_date = st.date_input("Дедлайн", value=parsed_date)
    with col3:
        st.write("")
        st.write("")
        new_completed = st.checkbox("Виконано", value=selected_task["completed"])

    save_btn = st.form_submit_button("💾 Зберегти зміни", type="primary")

    if save_btn:
        if not new_title or len(new_title.strip()) < 3:
            st.error("⚠️ Назва завдання повинна містити щонайменше 3 символи.")
        else:
            st.session_state.tasks = update_task(
                st.session_state.tasks,
                task_id=selected_task["id"],
                title=new_title,
                description=new_desc,
                priority=new_priority,
                due_date=str(new_date),
                completed=new_completed
            )
            st.success("✅ Зміни збережено!")
            st.rerun()

st.subheader("🗑️ Видалення")
with st.expander("Видалити це завдання"):
    st.warning(f"Ви точно хочете видалити «{selected_task['title']}»?")
    if st.button("Так, видалити"):
        st.session_state.tasks = delete_task(st.session_state.tasks, selected_task["id"])
        st.success("Завдання видалено.")
        st.rerun()