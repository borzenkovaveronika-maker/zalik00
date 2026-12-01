import os
import streamlit as st
from storage import load_tasks
from printer import PrinterService

st.set_page_config(page_title="Друк у PDF", page_icon="🖨️")

if "tasks" not in st.session_state:
    st.session_state.tasks = load_tasks()

st.title("🖨️ Експорт завдань у PDF")
st.write("Сформуйте PDF-документ зі списком усіх завдань, їхніми статусами та QR-кодом.")

tasks = st.session_state.tasks
st.info(f"Поточна кількість завдань у базі: **{len(tasks)}**")

filename = st.text_input("Назва вихідного PDF-файлу:", value="tasks_report.pdf")

if st.button("📄 Сформувати PDF", type="primary"):
    if not filename.strip().endswith(".pdf"):
        filename = filename.strip() + ".pdf"

    try:
        printer = PrinterService()
        saved_path = printer.generate_pdf(output_path=filename, tasks=tasks)
        st.success(f"✅ PDF-файл успішно збережено: `{saved_path}`")

        with open(saved_path, "rb") as pdf_file:
            st.download_button(
                label="⬇️ Завантажити PDF-файл",
                data=pdf_file,
                file_name=os.path.basename(saved_path),
                mime="application/pdf"
            )
    except Exception as e:
        st.error(f"Помилка при створенні PDF: {e}")