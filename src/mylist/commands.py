"""Handler untuk setiap perintah CLI.

Setiap handler memiliki signature seragam:
    handle_xxx(args: list[str], state: AppState) -> int | None
Handler yang mengembalikan int (exit code) memberi sinyal agar loop berhenti.

Handler perintah add, list, edit, done, delete, search, dan filter
ditambahkan pada issue implementasi fitur masing-masing.
"""

from dataclasses import dataclass, field

from mylist import formatter, storage
from mylist.errors import ValidationError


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
