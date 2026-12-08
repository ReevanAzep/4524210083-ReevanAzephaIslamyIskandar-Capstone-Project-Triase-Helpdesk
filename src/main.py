import argparse, json, sys
from .pipeline import handle

def main():
    ap = argparse.ArgumentParser(description="Asisten triase helpdesk TI kampus")
    ap.add_argument("tiket", nargs="?", help="Isi tiket. Kosongkan untuk membaca dari stdin.")
    a = ap.parse_args()
    text = a.tiket or sys.stdin.read()
    print(json.dumps(handle(text), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
