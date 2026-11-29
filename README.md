# 🚌 BerangkatKu

BerangkatKu adalah aplikasi web perencanaan waktu keberangkatan mahasiswa. Aplikasi menghitung mundur dari jadwal kuliah untuk memperkirakan waktu berangkat berdasarkan jarak, moda transportasi, waktu tunggu, parkir/antre, dan buffer.

## Fitur
- Menghitung waktu berangkat ideal dari jam kuliah.
- Membandingkan Motor, Mobil, Bus, KRL, dan Jalan Kaki.
- Memberikan rekomendasi moda dengan total durasi paling kecil.
- Menentukan status Aman, Waspada, atau Berisiko berdasarkan buffer.
- Menyediakan REST API dan Swagger UI.
- Menjalankan frontend dan backend melalui Docker.

## Teknologi
Python 3.10, FastAPI, Pydantic, Uvicorn, HTML, CSS, JavaScript, Bootstrap 5, Docker, Git, dan GitHub.

## Menjalankan secara lokal
```bash
python -m venv venv
```
Aktifkan pada Windows PowerShell:
```powershell
.\venv\Scripts\Activate.ps1
```
Instal dependensi:
```bash
pip install -r requirements.txt
```
Jalankan server:
```bash
python -m uvicorn app.main:app --reload
```
Buka:
- Dashboard: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

## Contoh perhitungan demo yang dikunci
Input: kuliah 08:00, jarak 12 km, parkir/antre 10 menit, hari ujian, kondisi jalan normal. Buffer 15 menit.

| Moda | Tempuh | Tunggu | Parkir | Buffer | Total | Berangkat |
|---|---:|---:|---:|---:|---:|---|
| Motor | 35 | 0 | 10 | 15 | 60 | 07:00 |
| Mobil | 45 | 0 | 10 | 15 | 70 | 06:50 |
| Bus | 55 | 10 | 10 | 15 | 90 | 06:30 |
| KRL | 40 | 15 | 10 | 15 | 80 | 06:40 |
| Jalan Kaki | - | - | - | - | Tidak tersedia | Jarak > 3 km |

Motor menjadi rekomendasi karena total durasinya paling kecil, yaitu 60 menit. Angka tempuh Motor, Mobil, Bus, dan KRL untuk jarak tepat 12 km adalah angka demonstrasi. Untuk jarak lain digunakan estimasi berdasarkan kecepatan rata-rata tiap moda. Jalan kaki hanya tersedia hingga 3 km.

## Aturan perhitungan
Total durasi = waktu tempuh + waktu tunggu + parkir/antre + buffer.
- Hari normal: 10 menit.
- Ujian/presentasi: 15 menit.
- Hujan atau macet: tambahan 10 menit.
- Aman: buffer >= 15 menit.
- Waspada: buffer 5–14 menit.
- Berisiko: buffer < 5 menit.

Catatan: status mengikuti nilai buffer yang dimasukkan ke perhitungan. Pada satu rencana, nilai buffer sama untuk semua moda.

## Endpoint API
| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/` | Status aplikasi |
| GET | `/api/berangkat/moda` | Daftar moda |
| POST | `/api/berangkat/rencana` | Membuat dan menghitung rencana |
| GET | `/api/berangkat/rencana/{id}` | Mengambil detail rencana |

Contoh request:
```json
{
  "jam_kuliah": "08:00",
  "jarak_km": 12,
  "waktu_parkir_antre_menit": 10,
  "jenis_hari": "ujian",
  "kondisi_jalan": "normal"
}
```

## Docker
Build image:
```bash
docker build -t berangkatku .
```
Jalankan container:
```bash
docker run -d --name berangkatku-container -p 8000:8000 berangkatku
```
Akses:
- Dashboard: http://localhost:8000
- Swagger UI: http://localhost:8000/docs

Periksa container:
```bash
docker ps
```
Lihat log:
```bash
docker logs --tail 30 berangkatku-container
```
Hentikan dan hapus:
```bash
docker stop berangkatku-container
docker rm berangkatku-container
```

## Unit Testing
```bash
python -m unittest discover -s tests -v
```

## Catatan
BerangkatKu merupakan alat bantu estimasi waktu, bukan informasi lalu lintas real-time. Kondisi jalan dipilih manual oleh pengguna. Data rencana disimpan di memori aplikasi dan akan hilang ketika server dimulai ulang.
