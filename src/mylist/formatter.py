"""Pembentukan teks pesan dan bantuan. Modul ini hanya mengembalikan str."""

from collections.abc import Mapping, Sequence

from mylist.errors import ValidationError


def msg_ok(text: str) -> str:
    return "[OK] " + text


def msg_info(text: str) -> str:
    return "[INFO] " + text


def msg_error(text: str) -> str:
    return "[ERROR] " + text


def msg_warning(text: str) -> str:
    return "[WARNING] " + text


def format_tasks_table(
    rows: Sequence[tuple[int, Mapping[str, str]]],
    empty_message: str = "Daftar tugas masih kosong.",
) -> str:
    """Menyusun tabel ASCII daftar tugas atau pesan info jika kosong."""
    if not rows:
        return msg_info(empty_message)

    headers = ("No", "Judul", "Status", "Prioritas", "Tenggat")
    table_rows = [
        (
            str(number),
            task.get("title", ""),
            task.get("status", ""),
            task.get("priority", ""),
            task.get("due_date", ""),
        )
        for number, task in rows
    ]

    widths = [
        max(len(headers[col]), *(len(row[col]) for row in table_rows))
        for col in range(len(headers))
    ]
    border = "+" + "+".join("-" * (w + 2) for w in widths) + "+"

    def _format_row(values: tuple[str, ...]) -> str:
        cells = [f" {values[col]:<{widths[col]}} " for col in range(len(headers))]
        return "|" + "|".join(cells) + "|"

    lines = [border, _format_row(headers), border]
    lines.extend(_format_row(row) for row in table_rows)
    lines.append(border)
    return "\n".join(lines)


# (nama, alias, deskripsi singkat, format penggunaan)
HELP_ENTRIES: list[tuple[str, list[str], str, str]] = [
    ("add", [], "Menambahkan tugas baru",
     'add "<judul>" --priority <rendah|sedang|tinggi> --due <YYYY-MM-DD>'),
    ("list", ["ls"], "Menampilkan seluruh daftar tugas", "list"),
    ("edit", [], "Mengubah judul, prioritas, atau tenggat tugas",
     'edit <nomor> "<judul_baru>" | edit <nomor> [--title "<judul_baru>"] [--priority <prioritas>] [--due <YYYY-MM-DD>]'),
    ("done", [], "Menandai tugas sebagai selesai", "done <nomor>"),
    ("delete", ["del", "rm"], "Menghapus tugas dari daftar", "delete <nomor> [--force]"),
    ("search", ["find"], "Mencari tugas berdasarkan kata kunci judul", 'search "<kata_kunci>"'),
    ("filter", [], "Menyaring tugas berdasarkan status/prioritas",
     'filter [--status "<belum selesai|selesai>"] [--priority <prioritas>]'),
    ("help", ["?"], "Menampilkan bantuan ini", "help [nama_perintah]"),
    ("exit", ["quit"], "Keluar dari aplikasi", "exit"),
]


def format_help(command: str | None = None) -> str:
    """Menyusun teks bantuan seluruh perintah atau satu perintah tertentu."""
    if command is None:
        lines = ["Daftar Perintah MyList.CLI:"]
        for name, _aliases, desc, _usage in HELP_ENTRIES:
            lines.append(f"  {name:<8} {desc}")
        lines.append("")
        lines.append("Ketik 'help <nama_perintah>' untuk melihat format penggunaan.")
        return "\n".join(lines)

    key = command.lower()
    for name, aliases, desc, usage in HELP_ENTRIES:
        if key == name or key in aliases:
            lines = [f"{name} - {desc}", f"  Format : {usage}"]
            if aliases:
                lines.append(f"  Alias  : {', '.join(aliases)}")
            return "\n".join(lines)

    raise ValidationError(
        f"Perintah '{command}' tidak dikenal. Ketik 'help' untuk melihat daftar perintah."
    )
