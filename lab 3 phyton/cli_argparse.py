import argparse
from printer import PrinterService

def main():
    parser = argparse.ArgumentParser(description="CLI для менеджера завдань (argparse)")
    subparsers = parser.add_subparsers(dest="command", required=True)
    print_parser = subparsers.add_parser("print", help="Зберегти список завдань у PDF")
    print_parser.add_argument("-o", "--output", default="tasks_argparse.pdf", help="Шлях до вихідного PDF-файлу")
    args = parser.parse_args()
    if args.command == "print":
        printer = PrinterService()
        path = printer.generate_pdf(output_path=args.output)
        print(f"[OK] PDF збережено: {path}")

if __name__ == "__main__":
    main()
