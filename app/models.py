from datetime import datetime
from typing import Optional


class RencanaBerangkat:
    """Menyimpan data dan hasil satu rencana keberangkatan."""

    def __init__(self, jam_kuliah: str, jarak_km: float,
                 waktu_parkir_antre_menit: int, jenis_hari: str,
                 kondisi_jalan: str):
        self.__jam_kuliah = self._validasi_jam(jam_kuliah)
        self.__jarak_km = self._validasi_jarak(jarak_km)
        self.__waktu_parkir_antre_menit = self._validasi_parkir(
            waktu_parkir_antre_menit
        )
        self.__jenis_hari = self._validasi_pilihan(
            jenis_hari, ["normal", "ujian", "presentasi"], "jenis_hari"
        )
        self.__kondisi_jalan = self._validasi_pilihan(
            kondisi_jalan, ["normal", "hujan_macet"], "kondisi_jalan"
        )
        self.__hasil = None

    @staticmethod
    def _validasi_jam(value: str) -> str:
        try:
            datetime.strptime(value, "%H:%M")
        except (TypeError, ValueError):
            raise ValueError("Jam kuliah harus menggunakan format HH:MM yang valid.")
        return value

    @staticmethod
    def _validasi_jarak(value: float) -> float:
        if value <= 0 or value > 100:
            raise ValueError("Jarak harus lebih dari 0 km dan maksimal 100 km.")
        return float(value)

    @staticmethod
    def _validasi_parkir(value: int) -> int:
        if value < 0 or value > 180:
            raise ValueError("Waktu parkir/antre harus antara 0 sampai 180 menit.")
        return int(value)

    @staticmethod
    def _validasi_pilihan(value: str, pilihan: list, nama: str) -> str:
        if value not in pilihan:
            raise ValueError(f"{nama} harus salah satu dari: {', '.join(pilihan)}.")
        return value

    @property
    def jam_kuliah(self):
        return self.__jam_kuliah

    @property
    def jarak_km(self):
        return self.__jarak_km

    @property
    def waktu_parkir_antre_menit(self):
        return self.__waktu_parkir_antre_menit

    @property
    def jenis_hari(self):
        return self.__jenis_hari

    @property
    def kondisi_jalan(self):
        return self.__kondisi_jalan

    @property
    def hasil(self):
        return self.__hasil

    def simpan_hasil(self, hasil: dict):
        self.__hasil = hasil
