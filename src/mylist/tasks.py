"""Modul logika inti pengelolaan daftar tugas (tanpa I/O terminal/file)."""

from datetime import datetime

from mylist.validators import validate_due_date, validate_priority, validate_title


def _now_timestamp() -> str:
    """Mengembalikan waktu saat ini berformat YYYY-MM-DD HH:MM:SS."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def add_task(
    tasks: list[dict[str, str]],
    title: str,
    priority: str,
    due_date: str,
) -> dict[str, str]:
    """Memvalidasi input, membuat tugas baru, dan menambahkannya ke akhir daftar."""
    clean_title = validate_title(title)
    clean_priority = validate_priority(priority)
    clean_due_date = validate_due_date(due_date)

    new_task: dict[str, str] = {
        "title": clean_title,
        "priority": clean_priority,
        "due_date": clean_due_date,
        "status": "belum selesai",
        "created_at": _now_timestamp(),
    }
    tasks.append(new_task)
    return new_task


def get_all_tasks(tasks: list[dict[str, str]]) -> list[tuple[int, dict[str, str]]]:
    """Mengembalikan daftar tugas berpasangan dengan nomor urut mulai dari 1."""
    return [(index, task) for index, task in enumerate(tasks, start=1)]

def search_tasks(tasks: list[dict], keyword: str) -> list[tuple[int, dict]]:
    """Mencari tugas yang judulnya mengandung keyword (case-insensitive, substring).

    Nomor yang dikembalikan adalah nomor asli tugas pada daftar lengkap.
    """
    needle = keyword.casefold()
    return [(number, task) for number, task in get_all_tasks(tasks)
            if needle in task["title"].casefold()]

def delete_task(tasks: list[dict], number: int) -> dict:
    """Menghapus tugas pada indeks nomor - 1 dan mengembalikan tugas yang dihapus.

    Nomor tugas lain otomatis tersusun ulang karena nomor dihitung dari indeks.
    """
    return tasks.pop(number - 1)

