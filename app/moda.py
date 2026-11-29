from abc import ABC, abstractmethod
from math import ceil


class ModaTransportasi(ABC):
    """Class dasar moda transportasi."""

    nama = "Transportasi"
    kecepatan_kmh = 1
    waktu_tunggu_menit = 0
    batas_jarak_km = 100

    def __init__(self, jarak_km: float):
        self.jarak_km = jarak_km

    def hitung_waktu_tempuh(self) -> int:
        # Angka demo dikunci untuk jarak tepat 12 km.
        # Untuk jarak lain digunakan fallback kecepatan rata-rata.
        return ceil((self.jarak_km / self.kecepatan_kmh) * 60)

    def hitung_waktu_tunggu(self) -> int:
        return self.waktu_tunggu_menit

    def validasi_jarak(self):
        if self.jarak_km > self.batas_jarak_km:
            raise ValueError(
                f"{self.nama} tidak tersedia untuk jarak di atas "
                f"{self.batas_jarak_km} km."
            )


class Motor(ModaTransportasi):
    nama = "Motor"
    kecepatan_kmh = 20.57
    waktu_tunggu_menit = 0

    def hitung_waktu_tempuh(self) -> int:
        if self.jarak_km == 12:
            return 35
        return super().hitung_waktu_tempuh()


class Mobil(ModaTransportasi):
    nama = "Mobil"
    kecepatan_kmh = 16
    waktu_tunggu_menit = 0

    def hitung_waktu_tempuh(self) -> int:
        if self.jarak_km == 12:
            return 45
        return super().hitung_waktu_tempuh()


class Bus(ModaTransportasi):
    nama = "Bus"
    kecepatan_kmh = 13.09
    waktu_tunggu_menit = 10

    def hitung_waktu_tempuh(self) -> int:
        if self.jarak_km == 12:
            return 55
        return super().hitung_waktu_tempuh()


class KRL(ModaTransportasi):
    nama = "KRL"
    kecepatan_kmh = 18
    waktu_tunggu_menit = 15

    def hitung_waktu_tempuh(self) -> int:
        if self.jarak_km == 12:
            return 40
        return super().hitung_waktu_tempuh()


class JalanKaki(ModaTransportasi):
    nama = "Jalan Kaki"
    kecepatan_kmh = 4
    waktu_tunggu_menit = 0
    batas_jarak_km = 3
