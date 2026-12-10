import sys

from mylist import cli


def main(argv: list[str]) -> int:
    if argv:
        print("Penggunaan: python src/main.py  (tanpa argumen; aplikasi berjalan interaktif)",
              file=sys.stderr)
        return 2
    try:
        return cli.run()
    except Exception as exc: 
        print(f"[ERROR] Kesalahan fatal: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
