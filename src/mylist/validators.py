"""Modul validasi dan normalisasi input pengguna."""

from datetime import datetime

from mylist.errors import ValidationError

VALID_PRIORITIES: tuple[str, ...] = ("rendah", "sedang", "tinggi")


def validate_title(title: str) -> str:
    """Memangkas spasi tepi judul dan menolak judul kosong atau hanya spasi."""
    cleaned = title.strip()
    if not cleaned:
        raise ValidationError("Judul tugas tidak boleh kosong.")
    return cleaned


def validate_priority(value: str) -> str:
    """Memvalidasi prioritas (rendah, sedang, tinggi) secara case-insensitive."""
    cleaned = value.strip().lower()
    if cleaned not in VALID_PRIORITIES:
        raise ValidationError(
            "Prioritas tidak valid. Gunakan: rendah, sedang, atau tinggi."
        )
    return cleaned


def validate_due_date(value: str) -> str:
    """Memvalidasi format tanggal YYYY-MM-DD dan keabsahan tanggal kalender."""
    cleaned = value.strip()
    try:
        parsed = datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as exc:
        raise ValidationError(
            "Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD."
        ) from exc

    if parsed.strftime("%Y-%m-%d") != cleaned:
        raise ValidationError(
            "Format atau tanggal tenggat waktu tidak valid. Gunakan format YYYY-MM-DD."
        )
    return cleaned

def validate_keyword(keyword: str) -> str:
    """Memastikan kata kunci tidak kosong; mengembalikan kata kunci tanpa spasi tepi."""
    keyword = keyword.strip()
    if not keyword:
        raise ValidationError("Kata kunci pencarian tidak boleh kosong.")
    return keyword
