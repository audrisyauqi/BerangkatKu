from datetime import datetime, timedelta
from app.moda import Motor, Mobil, Bus, KRL, JalanKaki


def hitung_buffer(jenis_hari: str, kondisi_jalan: str) -> int:
    """Menghitung buffer berdasarkan jenis hari dan kondisi jalan."""
    buffer = 15 if jenis_hari in ("ujian", "presentasi") else 10

    if kondisi_jalan == "hujan_macet":
        buffer += 10

    return buffer


def tentukan_status(buffer_menit: int) -> str:
    if buffer_menit >= 15:
        return "Aman"
    elif buffer_menit >= 5:
        return "Waspada"
    return "Berisiko"


def hitung_jam_berangkat(jam_kuliah: str, total_durasi_menit: int) -> str:
    waktu_kuliah = datetime.strptime(jam_kuliah, "%H:%M")
    waktu_berangkat = waktu_kuliah - timedelta(minutes=total_durasi_menit)
    return waktu_berangkat.strftime("%H:%M")


def buat_daftar_moda(jarak_km: float):
    return [
        Motor(jarak_km),
        Mobil(jarak_km),
        Bus(jarak_km),
        KRL(jarak_km),
        JalanKaki(jarak_km),
    ]


def hitung_perbandingan(rencana):
    buffer = hitung_buffer(rencana.jenis_hari, rencana.kondisi_jalan)
    status = tentukan_status(buffer)
    hasil = []

    for moda in buat_daftar_moda(rencana.jarak_km):
        try:
            moda.validasi_jarak()
            waktu_tempuh = moda.hitung_waktu_tempuh()
            waktu_tunggu = moda.hitung_waktu_tunggu()
            total = (
                waktu_tempuh
                + waktu_tunggu
                + rencana.waktu_parkir_antre_menit
                + buffer
            )
            hasil.append({
                "moda": moda.nama,
                "waktu_tempuh_menit": waktu_tempuh,
                "waktu_tunggu_menit": waktu_tunggu,
                "parkir_antre_menit": rencana.waktu_parkir_antre_menit,
                "buffer_menit": buffer,
                "total_durasi_menit": total,
                "jam_berangkat": hitung_jam_berangkat(
                    rencana.jam_kuliah, total
                ),
                "status": status,
                "tersedia": True,
            })
        except ValueError as error:
            hasil.append({
                "moda": moda.nama,
                "tersedia": False,
                "alasan": str(error),
            })

    tersedia = [item for item in hasil if item["tersedia"]]
    if not tersedia:
        raise ValueError("Tidak ada moda transportasi yang tersedia.")

    rekomendasi = min(
        tersedia, key=lambda item: item["total_durasi_menit"]
    ).copy()
    rekomendasi["label"] = "Teraman / Paling Efisien"

    return {
        "buffer_menit": buffer,
        "perbandingan": hasil,
        "rekomendasi": rekomendasi,
    }
