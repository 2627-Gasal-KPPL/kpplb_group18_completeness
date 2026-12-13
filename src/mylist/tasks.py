"""Modul logika inti pengelolaan daftar tugas (tanpa I/O terminal/file)."""

from datetime import datetime

from mylist.errors import TaskNotFoundError, ValidationError
from mylist.validators import (
    validate_due_date,
    validate_priority,
    validate_status,
    validate_title,
)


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


def list_tasks(tasks: list[dict[str, str]]) -> list[tuple[int, dict[str, str]]]:
    """Alias lama untuk get_all_tasks agar pemanggil tetap kompatibel."""
    return get_all_tasks(tasks)

def edit_task(
    tasks: list[dict[str, str]],
    number: int,
    title: str | None = None,
    priority: str | None = None,
    due_date: str | None = None,
) -> dict[str, str]:
    """Mengubah judul, prioritas, dan/atau tenggat waktu tugas berdasarkan nomor urut."""
    if number < 1 or number > len(tasks):
        raise TaskNotFoundError(number)

    if title is None and priority is None and due_date is None:
        raise ValidationError(
            "Tidak ada data yang diubah. Masukkan judul baru atau minimal satu opsi (--title, --priority, atau --due)."
        )

    updates: dict[str, str] = {}
    if title is not None:
        updates["title"] = validate_title(title)
    if priority is not None:
        updates["priority"] = validate_priority(priority)
    if due_date is not None:
        updates["due_date"] = validate_due_date(due_date)

    task = tasks[number - 1]
    task.update(updates)
    return task

def mark_done(tasks: list[dict[str, str]], number: int) -> bool:
    """Menandai tugas sebagai selesai dan mengembalikan apakah status berubah."""
    if number < 1 or number > len(tasks):
        raise TaskNotFoundError(number)

    task = tasks[number - 1]
    if task["status"] == "selesai":
        return False

    task["status"] = "selesai"
    return True

def search_tasks(tasks: list[dict], keyword: str) -> list[tuple[int, dict]]:
    """Mencari tugas yang judulnya mengandung keyword (case-insensitive, substring).

    Nomor yang dikembalikan adalah nomor asli tugas pada daftar lengkap.
    """
    needle = keyword.casefold()
    return [(number, task) for number, task in get_all_tasks(tasks)
            if needle in task["title"].casefold()]


def filter_tasks(
    tasks: list[dict[str, str]],
    status: str | None = None,
    priority: str | None = None,
) -> list[tuple[int, dict[str, str]]]:
    """Menyaring tugas berdasarkan status dan/atau prioritas (AND)."""
    if status is None and priority is None:
        raise ValidationError(
            "Minimal satu filter wajib diberikan: --status atau --priority."
        )

    clean_status = validate_status(status) if status is not None else None
    clean_priority = validate_priority(priority) if priority is not None else None

    return [
        (number, task)
        for number, task in get_all_tasks(tasks)
        if (clean_status is None or task["status"].casefold() == clean_status)
        and (clean_priority is None or task["priority"].casefold() == clean_priority)
    ]

def delete_task(tasks: list[dict], number: int) -> dict:
    """Menghapus tugas pada indeks nomor - 1 dan mengembalikan tugas yang dihapus.

    Nomor tugas lain otomatis tersusun ulang karena nomor dihitung dari indeks.
    """
    return tasks.pop(number - 1)

