"""Modul penyimpanan data tugas ke file JSON lokal (data/tasks.json)."""

import json
import os
from pathlib import Path
from typing import Any, TypedDict

from mylist.errors import StorageError

REQUIRED_TASK_FIELDS: tuple[str, ...] = (
    "title",
    "priority",
    "due_date",
    "status",
    "created_at",
)


class TaskRecord(TypedDict):
    """Struktur data satu objek tugas sesuai dokumen desain."""

    title: str
    priority: str
    due_date: str
    status: str
    created_at: str


def get_data_path() -> Path:
    """Mengembalikan path data/tasks.json pada root project secara portabel."""
    return Path(__file__).resolve().parents[2] / "data" / "tasks.json"


def _validate_structure(data: Any, *, on_load: bool = True) -> None:
    """Memastikan data berupa list of dict dengan 5 atribut wajib bertipe str."""
    if not isinstance(data, list):
        raise StorageError(
            "Struktur data penyimpanan tidak valid: root JSON harus berupa array/list.",
            on_load=on_load,
        )

    for index, item in enumerate(data):
        if not isinstance(item, dict):
            raise StorageError(
                f"Struktur data tugas ke-{index + 1} tidak valid: harus berupa objek JSON.",
                on_load=on_load,
            )
        missing = [field for field in REQUIRED_TASK_FIELDS if field not in item]
        if missing:
            raise StorageError(
                f"Struktur data tugas ke-{index + 1} tidak lengkap: "
                f"atribut {', '.join(missing)} tidak ditemukan.",
                on_load=on_load,
            )
        invalid_types = [
            field for field in REQUIRED_TASK_FIELDS if not isinstance(item[field], str)
        ]
        if invalid_types:
            raise StorageError(
                f"Struktur data tugas ke-{index + 1} tidak valid: "
                f"atribut {', '.join(invalid_types)} harus bertipe string.",
                on_load=on_load,
            )


def load_tasks(path: Path | None = None) -> list[dict[str, str]]:
    """Memuat daftar tugas dari file JSON.

    Jika file belum ada, direktori dan file baru berisi [] akan dibuat otomatis.
    Jika file rusak atau gagal dibaca, melempar StorageError(on_load=True)
    tanpa menimpa file yang sudah ada.
    """
    target = path if path is not None else get_data_path()

    if not target.exists():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("w", encoding="utf-8") as file:
                json.dump([], file, indent=2, ensure_ascii=False)
                file.write("\n")
        except OSError as exc:
            raise StorageError(
                f"Gagal membuat file penyimpanan '{target}': {exc}",
                on_load=True,
            ) from exc
        return []

    try:
        with target.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise StorageError(
            f"File penyimpanan '{target}' rusak atau format JSON tidak valid. "
            "Periksa atau perbaiki file tersebut sebelum melakukan perubahan.",
            on_load=True,
        ) from exc
    except OSError as exc:
        raise StorageError(
            f"Gagal membaca file penyimpanan '{target}': {exc}",
            on_load=True,
        ) from exc

    _validate_structure(data, on_load=True)
    return data


def save_tasks(tasks: list[dict[str, str]], path: Path | None = None) -> None:
    """Menyimpan seluruh daftar tugas ke file JSON secara atomik."""
    _validate_structure(tasks, on_load=False)
    target = path if path is not None else get_data_path()

    if target.exists():
        load_tasks(target)

    tmp_path = target.with_name(f"{target.name}.tmp")

    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        with tmp_path.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=2, ensure_ascii=False)
            file.write("\n")
            file.flush()
            os.fsync(file.fileno())
        tmp_path.replace(target)
    except (OSError, TypeError, ValueError) as exc:
        try:
            if tmp_path.exists():
                tmp_path.unlink()
        except OSError:
            pass
        raise StorageError(
            f"Gagal menyimpan data tugas ke '{target}': {exc}",
            on_load=False,
        ) from exc
