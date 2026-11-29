import unittest
from app.models import RencanaBerangkat
from app.kalkulator import hitung_buffer, hitung_perbandingan, tentukan_status


class TestKalkulatorBerangkatKu(unittest.TestCase):
    def setUp(self):
        self.rencana = RencanaBerangkat(
            "08:00", 12, 10, "ujian", "normal"
        )

    def test_buffer_ujian(self):
        self.assertEqual(hitung_buffer("ujian", "normal"), 15)

    def test_buffer_hujan_macet(self):
        self.assertEqual(hitung_buffer("normal", "hujan_macet"), 20)

    def test_status_buffer(self):
        self.assertEqual(tentukan_status(15), "Aman")
        self.assertEqual(tentukan_status(10), "Waspada")
        self.assertEqual(tentukan_status(4), "Berisiko")

    def test_contoh_demo_motor_bus_krl(self):
        hasil = hitung_perbandingan(self.rencana)
        tersedia = {x["moda"]: x for x in hasil["perbandingan"] if x["tersedia"]}
        self.assertEqual(tersedia["Motor"]["total_durasi_menit"], 60)
        self.assertEqual(tersedia["Motor"]["jam_berangkat"], "07:00")
        self.assertEqual(tersedia["Bus"]["total_durasi_menit"], 90)
        self.assertEqual(tersedia["Bus"]["jam_berangkat"], "06:30")
        self.assertEqual(tersedia["KRL"]["total_durasi_menit"], 80)
        self.assertEqual(tersedia["KRL"]["jam_berangkat"], "06:40")
        self.assertEqual(hasil["rekomendasi"]["moda"], "Motor")

    def test_jalan_kaki_tidak_tersedia_untuk_12_km(self):
        hasil = hitung_perbandingan(self.rencana)
        jalan = next(x for x in hasil["perbandingan"] if x["moda"] == "Jalan Kaki")
        self.assertFalse(jalan["tersedia"])


if __name__ == "__main__":
    unittest.main()
