import tkinter as tk
from tkinter import messagebox, filedialog
from storage import load_tasks
from printer import PrinterService


class TodoGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Менеджер завдань (GUI)")
        self.root.geometry("500x400")
        self.printer = PrinterService()

        # Пункт меню: Файл -> Друк у PDF...
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Друк у PDF...", command=self.export_to_pdf)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.root.quit)
        menubar.add_cascade(label="Файл", menu=file_menu)
        self.root.config(menu=menubar)

        self.listbox = tk.Listbox(self.root, font=("Arial", 12))
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.refresh_list()

        # Окрема кнопка на панелі
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.print_btn = tk.Button(
            btn_frame,
            text="🖨️ Експорт у PDF",
            command=self.export_to_pdf,
            bg="#2b6cb0",
            fg="white",
            padx=12,
            pady=6
        )
        self.print_btn.pack(side=tk.RIGHT)

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for task in load_tasks():
            status = "[✓]" if task["completed"] else "[ ]"
            self.listbox.insert(tk.END, f"{status} #{task['id']} {task['title']} ({task['priority']})")

    def export_to_pdf(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF файли", "*.pdf")],
            initialfile="tasks_gui.pdf",
            title="Зберегти звіт у PDF"
        )
        if not file_path:
            return
        try:
            saved_path = self.printer.generate_pdf(output_path=file_path)
            messagebox.showinfo("Успіх", f"PDF-файл успішно збережено:\n{saved_path}")
        except Exception as e:
            messagebox.showerror("Помилка", f"Не вдалося створити PDF:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoGUI(root)
    root.mainloop()