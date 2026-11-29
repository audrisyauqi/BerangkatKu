# 🚌 BerangkatKu

**BerangkatKu** adalah aplikasi web perencanaan waktu keberangkatan mahasiswa. Aplikasi membantu mahasiswa memperkirakan waktu ideal untuk berangkat menuju kampus berdasarkan jam kuliah, jarak, moda transportasi, waktu tunggu, parkir/antre, dan buffer waktu.

## ✨ Fitur Utama

- Menghitung waktu keberangkatan berdasarkan jadwal kuliah.
- Membandingkan lima moda transportasi: Motor, Mobil, Bus, KRL, dan Jalan Kaki.
- Memberikan rekomendasi moda dengan total durasi perjalanan paling kecil.
- Menentukan status keberangkatan: Aman, Waspada, atau Berisiko.
- Menyediakan REST API menggunakan FastAPI.
- Menyediakan dokumentasi API melalui Swagger UI.
- Memiliki antarmuka web responsif.
- Mendukung deployment menggunakan Docker.

## 🛠️ Teknologi

- Python 3.10
- FastAPI
- Pydantic
- Uvicorn
- HTML5, CSS3, JavaScript
- Bootstrap 5
- Docker
- Git dan GitHub

## 📁 Struktur Proyek

```text
BerangkatKu/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── moda.py
│   ├── kalkulator.py
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── tests/
│   ├── test_kalkulator.py
│   └── test_models.py
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md
```

## 🧠 Konsep Pemrograman dan OOP

Aplikasi menerapkan konsep Object-Oriented Programming (OOP):

1. **Encapsulation:** kelas `RencanaBerangkat` menggunakan atribut privat dan property untuk mengatur akses data.
2. **Inheritance:** kelas Motor, Mobil, Bus, KRL, dan JalanKaki mewarisi kelas dasar `ModaTransportasi`.
3. **Polymorphism:** setiap moda transportasi memiliki implementasi perhitungan waktu tempuh masing-masing.

Konsep pemrograman dasar yang digunakan meliputi variabel, tipe data, operator, percabangan, perulangan, fungsi, list, dan dictionary.

## 🚀 Menjalankan Secara Lokal

### 1. Clone repository

```bash
git clone https://github.com/audrisyauqi/BerangkatKu.git
cd BerangkatKu
```

### 2. Membuat virtual environment

```bash
python -m venv venv
```

Aktifkan pada Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Instal dependensi

```bash
pip install -r requirements.txt
```

### 4. Jalankan aplikasi

```bash
uvicorn app.main:app --reload
```

### 5. Akses aplikasi

- Dashboard: http://127.0.0.1:8000/frontend/
- Swagger UI: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/

## 📊 Contoh Perhitungan

Skenario pengujian:
- Jam kuliah: 08:00
- Jarak: 12 km
- Parkir/antre: 10 menit
- Jenis hari: Ujian
- Kondisi jalan: Normal
- Buffer: 15 menit

| Moda | Tempuh | Tunggu | Parkir | Buffer | Total | Berangkat |
|---|---:|---:|---:|---:|---:|---|
| Motor | 35 | 0 | 10 | 15 | 60 | 07:00 |
| Mobil | 45 | 0 | 10 | 15 | 70 | 06:50 |
| Bus | 55 | 10 | 10 | 15 | 90 | 06:30 |
| KRL | 40 | 15 | 10 | 15 | 80 | 06:40 |
| Jalan Kaki | - | - | - | - | Tidak tersedia | Jarak > 3 km |

**Rekomendasi:** Motor, dengan total durasi 60 menit dan waktu keberangkatan pukul 07:00.

Catatan: angka waktu tempuh pada jarak tepat 12 km merupakan angka demonstrasi yang dikunci. Untuk jarak lain, sistem menggunakan estimasi berdasarkan kecepatan rata-rata masing-masing moda. Jalan kaki hanya tersedia untuk jarak maksimal 3 km.

## ⏱️ Aturan Perhitungan

Total durasi perjalanan:

`Waktu tempuh + Waktu tunggu + Parkir/antre + Buffer`

Ketentuan buffer:

- Hari normal: 10 menit.
- Hari ujian/presentasi: 15 menit.
- Hujan atau macet: tambahan 10 menit.

Kategori status:

- Aman: buffer ≥ 15 menit.
- Waspada: buffer 5–14 menit.
- Berisiko: buffer < 5 menit.

Status mengikuti nilai buffer yang digunakan dalam perhitungan. Karena buffer berlaku untuk satu rencana, nilainya sama untuk semua moda yang tersedia.

## 🔌 REST API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/` | Health check aplikasi |
| GET | `/api/berangkat/moda` | Mendapatkan daftar moda transportasi |
| POST | `/api/berangkat/rencana` | Membuat dan menghitung rencana keberangkatan |
| GET | `/api/berangkat/rencana/{id}` | Mengambil detail rencana berdasarkan ID |

Contoh request `POST /api/berangkat/rencana`:

```json
{
  "jam_kuliah": "08:00",
  "jarak_km": 12,
  "waktu_parkir_antre_menit": 10,
  "jenis_hari": "ujian",
  "kondisi_jalan": "normal"
}
```

Dokumentasi interaktif API tersedia melalui:

http://127.0.0.1:8000/docs

## 🐳 Menjalankan dengan Docker

### 1. Build Docker Image

```bash
docker build -t berangkatku .
```

### 2. Jalankan Container

```bash
docker run -d --name berangkatku-app -p 8000:8000 berangkatku
```

### 3. Akses aplikasi

- Dashboard: http://localhost:8000/frontend/
- Swagger UI: http://localhost:8000/docs
- Health check: http://localhost:8000/

### 4. Periksa Container

```bash
docker ps
```

### 5. Lihat log aplikasi

```bash
docker logs --tail 30 berangkatku-app
```

### 6. Menghentikan Container

```bash
docker stop berangkatku-app
```

### 7. Menghapus Container

```bash
docker rm berangkatku-app
```

## 🧪 Unit Testing

BerangkatKu menggunakan modul `unittest` untuk menguji fungsi perhitungan dan validasi data.

Jalankan pengujian:

```bash
python -m unittest discover -s tests -v
```

Hasil pengujian yang telah diperoleh:

**9 dari 9 unit test berhasil.**

## ⚠️ Batasan Sistem

- Aplikasi tidak menggunakan data lalu lintas real-time.
- Kondisi jalan dipilih secara manual oleh pengguna.
- Waktu perjalanan merupakan estimasi, bukan waktu aktual.
- Data rencana disimpan di memori aplikasi dan akan hilang ketika server dimulai ulang.
- Jalan kaki hanya tersedia untuk jarak maksimal 3 km.

## 👨‍💻 Repository

GitHub: https://github.com/audrisyauqi/BerangkatKu

---

**BerangkatKu — Rencanakan keberangkatanmu, datang tepat waktu!**