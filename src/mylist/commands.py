"""Handler untuk setiap perintah CLI.

Setiap handler memiliki signature seragam:
    handle_xxx(args: list[str], state: AppState) -> int | None
Handler yang mengembalikan int (exit code) memberi sinyal agar loop berhenti.

Handler perintah add, list, edit, done, delete, search, dan filter
ditambahkan pada issue implementasi fitur masing-masing.
"""

import copy
from dataclasses import dataclass, field

from mylist import formatter, storage, tasks
from mylist.errors import ValidationError

from mylist.validators import validate_keyword


@dataclass
class AppState:
    """State aplikasi selama sesi berjalan."""

    tasks: list[dict] = field(default_factory=list)
    storage_ok: bool = True


def ensure_storage_ready(state: AppState) -> None:
    """Memastikan storage siap dipakai; mencoba muat ulang jika sebelumnya gagal."""
    if state.storage_ok:
        return
    state.tasks = storage.load_tasks()
    state.storage_ok = True


def _parse_flags(
    args: list[str],
    spec: dict[str, tuple[str, bool]],
) -> tuple[list[str], dict[str, str | bool]]:
    """Mem-parse argumen posisional dan flag sesuai spec {flag: (nama, takes_value)}."""
    positional: list[str] = []
    parsed: dict[str, str | bool] = {}
    i = 0
    while i < len(args):
        token = args[i]
        if token.startswith("-"):
            if token not in spec:
                raise ValidationError(f"Opsi '{token}' tidak dikenal.")
            key, takes_value = spec[token]
            if takes_value:
                if i + 1 >= len(args):
                    raise ValidationError(f"Opsi '{token}' memerlukan nilai.")
                parsed[key] = args[i + 1]
                i += 2
            else:
                parsed[key] = True
                i += 1
        else:
            positional.append(token)
            i += 1
    return positional, parsed


def _prompt_add_interactive() -> tuple[str, str, str]:
    """Memandu pengguna mengisi judul, prioritas, dan tenggat waktu secara interaktif."""
    title = input("Judul tugas: ")
    priority = input("Prioritas (rendah/sedang/tinggi): ")
    due_date = input("Tenggat waktu (YYYY-MM-DD): ")
    return title, priority, due_date


def handle_add(args: list[str], state: AppState) -> None:
    """add "<judul>" --priority <prioritas> --due <YYYY-MM-DD> - menambah tugas baru."""
    ensure_storage_ready(state)

    if not args:
        title, priority, due_date = _prompt_add_interactive()
    else:
        spec = {
            "--priority": ("priority", True),
            "-p": ("priority", True),
            "--due": ("due", True),
            "-d": ("due", True),
        }
        positional, flags = _parse_flags(args, spec)
        if not positional:
            raise ValidationError(
                'Judul tugas wajib diisi. Format: add "<judul>" --priority <prioritas> --due <YYYY-MM-DD>'
            )
        if len(positional) > 1:
            raise ValidationError(
                'Terlalu banyak argumen. Apit judul yang mengandung spasi dengan tanda kutip ganda (").'
            )
        if "priority" not in flags or "due" not in flags:
            raise ValidationError(
                'Opsi --priority (-p) dan --due (-d) wajib diisi. '
                'Format: add "<judul>" --priority <prioritas> --due <YYYY-MM-DD>'
            )
        title = positional[0]
        priority = str(flags["priority"])
        due_date = str(flags["due"])

    working = copy.deepcopy(state.tasks)
    new_task = tasks.add_task(working, title, priority, due_date)
    storage.save_tasks(working)
    state.tasks = working
    print(
        formatter.msg_ok(
            f'Tugas berhasil ditambahkan: "{new_task["title"]}" '
            f'(Prioritas: {new_task["priority"]}, Tenggat: {new_task["due_date"]})'
        )
    )


def handle_list(args: list[str], state: AppState) -> None:
    """list / ls - menampilkan seluruh daftar tugas sesuai isi penyimpanan."""
    if args:
        raise ValidationError("Perintah 'list' tidak menerima argumen.")

    state.tasks = storage.load_tasks()
    state.storage_ok = True
    rows = tasks.get_all_tasks(state.tasks)
    print(formatter.format_tasks_table(rows))


def handle_help(args: list[str], state: AppState) -> None:
    """help [nama_perintah] - mencetak daftar perintah atau detail satu perintah."""
    if len(args) > 1:
        raise ValidationError("Format: help [nama_perintah]")
    print(formatter.format_help(args[0] if args else None))


def handle_exit(args: list[str], state: AppState) -> int:
    """exit / quit - mencetak pesan perpisahan dan memberi sinyal berhenti."""
    if args:
        raise ValidationError("Perintah 'exit' tidak menerima argumen.")
    print("Terima kasih telah menggunakan MyList.CLI. Sampai jumpa!")
    return 0

def handle_search(args: list[str], state: AppState) -> None:
    """search "<kata_kunci>" - mencari tugas berdasarkan judul (alias: find)."""
    if len(args) != 1:
        raise ValidationError(
            'Format: search "<kata_kunci>". Kata kunci lebih dari satu kata wajib diapit tanda kutip ganda.'
        )
    keyword = validate_keyword(args[0])
    ensure_storage_ready(state)

    if not state.tasks:
        print(formatter.msg_info("Daftar tugas masih kosong."))
        return

    rows = tasks.search_tasks(state.tasks, keyword)
    if not rows:
        print(formatter.msg_info(f'Tugas dengan kata kunci "{keyword}" tidak ditemukan.'))
        return
    print(formatter.format_tasks_table(rows))