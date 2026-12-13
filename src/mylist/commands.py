import copy
from dataclasses import dataclass, field

from mylist import formatter, storage, tasks, validators
from mylist.errors import ValidationError

from mylist.validators import validate_keyword, validate_task_number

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


def handle_edit(args: list[str], state: AppState) -> None:
    """edit <nomor> "<judul_baru>" - mengubah judul (atau prioritas/tenggat) tugas."""
    ensure_storage_ready(state)

    spec = {
        "--title": ("title", True),
        "-t": ("title", True),
        "--priority": ("priority", True),
        "-p": ("priority", True),
        "--due": ("due", True),
        "-d": ("due", True),
    }
    positional, flags = _parse_flags(args, spec)
    if not positional:
        raise ValidationError(
            'Nomor tugas wajib diisi. Format: edit <nomor> "<judul_baru>"'
        )
    if len(positional) > 2:
        raise ValidationError(
            'Terlalu banyak argumen. Apit judul yang mengandung spasi dengan tanda kutip ganda (").'
        )

    number = validators.validate_task_number(positional[0], len(state.tasks))

    if len(positional) == 2 and "title" in flags:
        raise ValidationError(
            "Judul cukup diberikan sekali, baik sebagai argumen maupun melalui --title (-t)."
        )

    title: str | None = (
        positional[1]
        if len(positional) == 2
        else (str(flags["title"]) if "title" in flags else None)
    )
    priority: str | None = str(flags["priority"]) if "priority" in flags else None
    due_date: str | None = str(flags["due"]) if "due" in flags else None

    working = copy.deepcopy(state.tasks)
    updated = tasks.edit_task(
        working,
        number,
        title=title,
        priority=priority,
        due_date=due_date,
    )
    storage.save_tasks(working)
    state.tasks = working
    print(
        formatter.msg_ok(
            f'Tugas nomor {number} berhasil diperbarui: "{updated["title"]}"'
        )
    )


def handle_done(args: list[str], state: AppState) -> None:
    """done <nomor> - menandai tugas sebagai selesai."""
    ensure_storage_ready(state)

    if not args:
        raise ValidationError("Nomor tugas wajib diisi. Format: done <nomor>")
    if len(args) > 1:
        raise ValidationError("Terlalu banyak argumen. Format: done <nomor>")

    number = validators.validate_task_number(args[0], len(state.tasks))

    working = copy.deepcopy(state.tasks)
    changed = tasks.mark_done(working, number)
    if changed:
        storage.save_tasks(working)
        state.tasks = working
        print(
            formatter.msg_ok(
                f'Tugas nomor {number} ("{working[number - 1]["title"]}") '
                "ditandai sebagai selesai."
            )
        )
    else:
        print(
            formatter.msg_info(
                f"Tugas nomor {number} sudah berstatus selesai."
            )
        )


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


def handle_filter(args: list[str], state: AppState) -> None:
    """filter [--status <status>] [--priority <prioritas>] - menyaring daftar tugas."""
    spec = {
        "--status": ("status", True),
        "-s": ("status", True),
        "--priority": ("priority", True),
        "-p": ("priority", True),
    }
    positional, flags = _parse_flags(args, spec)
    if positional:
        raise ValidationError(
            "Format: filter [--status <belum selesai|selesai>] [--priority <prioritas>]"
        )
    if "status" not in flags and "priority" not in flags:
        raise ValidationError(
            "Minimal satu filter wajib diberikan: --status atau --priority."
        )

    ensure_storage_ready(state)
    if not state.tasks:
        print(formatter.msg_info("Daftar tugas masih kosong."))
        return

    status = str(flags["status"]) if "status" in flags else None
    priority = str(flags["priority"]) if "priority" in flags else None
    rows = tasks.filter_tasks(state.tasks, status=status, priority=priority)
    if not rows:
        print(formatter.msg_info("Tidak ada tugas yang cocok dengan filter."))
        return
    print(formatter.format_tasks_table(rows))


FORCE_FLAGS = ("--force", "-f")


def handle_delete(args: list[str], state: AppState) -> None:
    """delete <nomor> [--force] - menghapus tugas berdasarkan nomor (alias: del, rm)."""
    ensure_storage_ready(state)

    force = False
    positional: list[str] = []
    for arg in args:
        if arg.lower() in FORCE_FLAGS:
            force = True
        elif arg.startswith("-") and not arg.lstrip("-").isdigit():
            raise ValidationError(f"Opsi '{arg}' tidak dikenal. Format: delete <nomor> [--force]")
        else:
            positional.append(arg)
    if len(positional) != 1:
        raise ValidationError("Format: delete <nomor> [--force]")

    number = validate_task_number(positional[0], len(state.tasks))
    title = state.tasks[number - 1]["title"]

    if not force and not _confirm(f'Apakah Anda yakin ingin menghapus tugas "{title}"? (y/n): '):
        print(formatter.msg_info("Penghapusan tugas dibatalkan."))
        return

    working = copy.deepcopy(state.tasks)   
    tasks.delete_task(working, number)
    storage.save_tasks(working)            
    state.tasks = working
    print(formatter.msg_ok(f"Tugas nomor {number} berhasil dihapus."))


def _confirm(prompt_text: str) -> bool:
    """Menanyakan y/n sampai jawabannya valid. EOF (Ctrl+D/Ctrl+Z) dianggap 'tidak'."""
    while True:
        try:
            answer = input(prompt_text).strip().lower()
        except EOFError:
            print()
            return False
        if answer in ("y", "ya"):
            return True
        if answer in ("n", "tidak"):
            return False
        print(formatter.msg_error("Jawab dengan 'y' atau 'n'."))
