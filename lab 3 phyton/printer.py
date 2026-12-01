import os
from datetime import datetime
import pandas as pd
import qrcode
from fpdf import FPDF
from storage import load_tasks


class TaskPDF(FPDF):
    def __init__(self, font_path: str):
        super().__init__()
        self.font_path = font_path
        self.add_font("CustomFont", "", self.font_path)
        self.add_font("CustomFont", "B", self.font_path)

    def header(self):
        self.set_font("CustomFont", "B", 16)
        self.cell(0, 10, "Звіт по списку завдань (To-Do List)", align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_font("CustomFont", "", 10)
        self.set_text_color(100, 100, 100)
        date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.cell(0, 6, f"Дата формування документа: {date_str}", align="C", new_x="LMARGIN", new_y="NEXT")
        self.set_text_color(0, 0, 0)
        self.ln(4)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font("CustomFont", "", 9)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"Сторінка {self.page_no()} / {{nb}}", align="C")


class PrinterService:
    def __init__(self, qr_path: str = "temp_qr.png"):
        self.qr_path = qr_path
        self.font_path = self._find_cyrillic_font()

    def _find_cyrillic_font(self) -> str:
        candidates = [
            "DejaVuSans.ttf",
            "/System/Library/Fonts/Supplemental/Arial Unicode.ttf",
            "/Library/Fonts/Arial Unicode.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
        for path in candidates:
            if os.path.exists(path):
                return path
        raise FileNotFoundError(
            "Не знайдено шрифт із підтримкою кирилиці. Покладіть файл DejaVuSans.ttf у папку проєкту."
        )

    def _prepare_dataframe(self, tasks: list[dict]) -> pd.DataFrame:
        if not tasks:
            return pd.DataFrame(columns=["ID", "Назва", "Пріоритет", "Дедлайн", "Статус"])

        df = pd.DataFrame(tasks)
        df["Статус"] = df["completed"].apply(lambda x: "Виконано" if x else "Активне")
        df = df.rename(columns={
            "id": "ID",
            "title": "Назва",
            "priority": "Пріоритет",
            "due_date": "Дедлайн"
        })
        return df[["ID", "Назва", "Пріоритет", "Дедлайн", "Статус"]]

    def _generate_qr(self, df: pd.DataFrame) -> str:
        total = len(df)
        done = len(df[df["Статус"] == "Виконано"]) if not df.empty else 0
        active = total - done

        qr_payload = (
            f"To-Do Report | Date: {datetime.now().strftime('%Y-%m-%d %H:%M')} | "
            f"Total: {total}, Done: {done}, Active: {active}"
        )
        qr = qrcode.QRCode(version=1, box_size=6, border=2)
        qr.add_data(qr_payload)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(self.qr_path)
        return self.qr_path

    def generate_pdf(self, output_path: str = "tasks_report.pdf", tasks: list[dict] | None = None) -> str:
        if tasks is None:
            tasks = load_tasks()

        df = self._prepare_dataframe(tasks)
        qr_file = self._generate_qr(df)

        pdf = TaskPDF(self.font_path)
        pdf.alias_nb_pages()
        pdf.add_page()

        total = len(df)
        done = len(df[df["Статус"] == "Виконано"]) if not df.empty else 0
        active = total - done

        pdf.set_font("CustomFont", "B", 11)
        pdf.cell(0, 8, f"Загальна статистика: Усього — {total} | Активні — {active} | Виконані — {done}", new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)

        if df.empty:
            pdf.set_font("CustomFont", "", 11)
            pdf.cell(0, 10, "Список завдань порожній.", new_x="LMARGIN", new_y="NEXT")
        else:
            col_widths = [15, 85, 30, 32, 28]
            headers = ["ID", "Назва завдання", "Пріоритет", "Дедлайн", "Статус"]

            pdf.set_fill_color(230, 236, 245)
            pdf.set_font("CustomFont", "B", 10)
            for width, header in zip(col_widths, headers):
                pdf.cell(width, 9, header, border=1, align="C", fill=True)
            pdf.ln()

            pdf.set_font("CustomFont", "", 10)
            for _, row in df.iterrows():
                title_text = str(row["Назва"])
                if len(title_text) > 42:
                    title_text = title_text[:39] + "..."

                pdf.cell(col_widths[0], 8, str(row["ID"]), border=1, align="C")
                pdf.cell(col_widths[1], 8, title_text, border=1, align="L")
                pdf.cell(col_widths[2], 8, str(row["Пріоритет"]), border=1, align="C")
                pdf.cell(col_widths[3], 8, str(row["Дедлайн"]), border=1, align="C")
                pdf.cell(col_widths[4], 8, str(row["Статус"]), border=1, align="C")
                pdf.ln()

        pdf.ln(8)
        if pdf.get_y() > 235:
            pdf.add_page()

        pdf.set_font("CustomFont", "B", 11)
        pdf.cell(0, 8, "QR-код зведення по завданнях:", new_x="LMARGIN", new_y="NEXT")
        pdf.image(qr_file, x=10, y=pdf.get_y(), w=35)

        pdf.output(output_path)

        if os.path.exists(qr_file):
            os.remove(qr_file)

        return os.path.abspath(output_path)