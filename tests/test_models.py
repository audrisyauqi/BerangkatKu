import unittest
from app.models import RencanaBerangkat


class TestModelBerangkatKu(unittest.TestCase):
    def test_data_rencana_valid(self):
        rencana = RencanaBerangkat("08:00", 12, 10, "ujian", "normal")
        self.assertEqual(rencana.jam_kuliah, "08:00")
        self.assertEqual(rencana.jarak_km, 12.0)

    def test_jarak_nol_ditolak(self):
        with self.assertRaises(ValueError):
            RencanaBerangkat("08:00", 0, 10, "ujian", "normal")

    def test_jam_tidak_valid_ditolak(self):
        with self.assertRaises(ValueError):
            RencanaBerangkat("25:99", 12, 10, "ujian", "normal")

    def test_encapsulation_property(self):
        rencana = RencanaBerangkat("08:00", 12, 10, "ujian", "normal")
        rencana.__jam_kuliah = "10:00"
        self.assertEqual(rencana.jam_kuliah, "08:00")


if __name__ == "__main__":
    unittest.main()
