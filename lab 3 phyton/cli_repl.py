from printer import PrinterService

def run_repl():
    printer = PrinterService()
    print("=== To-Do REPL ===")
    print("Доступні команди: print [ім'я_файлу.pdf], exit")

    while True:
        raw = input(">>> ").strip()
        if not raw:
            continue
        parts = raw.split(maxsplit=1)
        cmd = parts[0].lower()

        if cmd == "exit":
            print("Вихід із REPL.")
            break
        elif cmd == "print":
            output_file = parts[1] if len(parts) > 1 else "tasks_repl.pdf"
            if not output_file.endswith(".pdf"):
                output_file += ".pdf"
            path = printer.generate_pdf(output_path=output_file)
            print(f"[OK] PDF збережено: {path}")
        else:
            print(f"Невідома команда: {cmd}")

if __name__ == "__main__":
    run_repl()