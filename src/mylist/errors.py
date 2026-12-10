"""Definisi exception khusus aplikasi MyList.CLI."""


class MyListError(Exception):
    """Kelas dasar seluruh exception aplikasi."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


class ValidationError(MyListError):
    """Input pengguna tidak valid. Ditampilkan sebagai [ERROR] <message>."""


class TaskNotFoundError(MyListError):
    """Nomor tugas berada di luar rentang 1..jumlah tugas."""

    def __init__(self, number: int) -> None:
        super().__init__(f"Tugas dengan nomor {number} tidak ditemukan.")
        self.number = number


class StorageError(MyListError):
    """File JSON rusak, bukan list, atau OSError saat baca/tulis.

    `on_load=True` berarti gagal muat (ditampilkan sebagai [WARNING]),
    selain itu gagal simpan (ditampilkan sebagai [ERROR]).
    """

    def __init__(self, message: str, on_load: bool = False) -> None:
        super().__init__(message)
        self.on_load = on_load
