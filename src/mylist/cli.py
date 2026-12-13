"""Interface CLI: prompt loop, parsing baris input, dan dispatcher perintah."""

import shlex

from mylist import formatter, storage
from mylist.commands import (
    AppState,
    handle_add,
    handle_delete,
    handle_done,
    handle_edit,
    handle_exit,
    handle_filter,
    handle_help,
    handle_list,
    handle_search,
)
from mylist.errors import MyListError, StorageError, ValidationError

PROMPT = "mylist> "


COMMANDS = {
    "add": handle_add,
    "list": handle_list, "ls": handle_list,
    "edit": handle_edit,
    "done": handle_done,
    "search": handle_search, "find": handle_search,
    "filter": handle_filter,
    "delete": handle_delete, "del": handle_delete, "rm": handle_delete,
    "help": handle_help, "?": handle_help,
    "exit": handle_exit, "quit": handle_exit,
}


def parse_line(line: str) -> list[str]:
    """Memecah baris input; teks berkutip ganda tetap utuh sebagai satu token."""
    try:
        return shlex.split(line)
    except ValueError:
        raise ValidationError("Tanda kutip tidak seimbang. Periksa kembali perintah Anda.")


def dispatch(tokens: list[str], state: AppState) -> bool:
    """Menjalankan handler sesuai perintah. Mengembalikan False bila aplikasi harus berhenti."""
    if not tokens:
        return True

    name, args = tokens[0].lower(), tokens[1:]
    handler = COMMANDS.get(name)
    if handler is None:
        print(formatter.msg_error(
            f"Perintah '{tokens[0]}' tidak dikenal. Ketik 'help' untuk melihat daftar perintah."
        ))
        return True

    result = handler(args, state)
    return result is None


def handle_errors(exc: BaseException) -> None:
    """Mencetak pesan sesuai jenis exception tanpa menghentikan aplikasi."""
    if isinstance(exc, StorageError) and exc.on_load:
        print(formatter.msg_warning(exc.message))
    elif isinstance(exc, MyListError):
        print(formatter.msg_error(exc.message))
    elif isinstance(exc, KeyboardInterrupt):
        print()  # Ctrl+C: batalkan baris saat ini, kembali ke prompt
    else:
        print(formatter.msg_error(f"Terjadi kesalahan tak terduga: {exc}"))


def run() -> int:
    """Menjalankan loop interaktif `mylist> ` dan mengembalikan exit code."""
    state = AppState()
    try:
        state.tasks = storage.load_tasks()
    except StorageError as exc:
        state.storage_ok = False
        handle_errors(exc)

    print("Selamat datang di MyList.CLI. Ketik 'help' untuk melihat daftar perintah.")
    while True:
        try:
            line = input(PROMPT)
        except EOFError:  # Ctrl+D / Ctrl+Z
            print()
            return handle_exit([], state)
        except KeyboardInterrupt as exc:
            handle_errors(exc)
            continue

        try:
            if not dispatch(parse_line(line), state):
                return 0
        except (MyListError, KeyboardInterrupt) as exc:
            handle_errors(exc)
        except Exception as exc:  # jaga agar aplikasi tidak crash (NFR3)
            handle_errors(exc)
