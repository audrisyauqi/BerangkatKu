from uuid import uuid4
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator
from typing import Literal

from app.models import RencanaBerangkat
from app.kalkulator import hitung_perbandingan

app = FastAPI(
    title="BerangkatKu API",
    description="REST API perencanaan waktu keberangkatan mahasiswa.",
    version="1.0.0",
)

app.mount(
    "/frontend",
    StaticFiles(directory="frontend", html=True),
    name="frontend"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

rencana_tersimpan: list = []
rencana_dict: dict = {}


class RencanaRequest(BaseModel):
    jam_kuliah: str
    jarak_km: float = Field(gt=0, le=100)
    waktu_parkir_antre_menit: int = Field(ge=0, le=180)
    jenis_hari: Literal["normal", "ujian", "presentasi"]
    kondisi_jalan: Literal["normal", "hujan_macet"]

    @field_validator("jam_kuliah")
    @classmethod
    def validasi_jam(cls, value):
        from datetime import datetime
        try:
            datetime.strptime(value, "%H:%M")
        except ValueError:
            raise ValueError("Jam kuliah harus berformat HH:MM yang valid.")
        return value


@app.exception_handler(Exception)
async def internal_error_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "detail": "Terjadi kesalahan internal pada server.",
            "status": "Internal Server Error",
        },
    )


@app.get("/")
def root():
    return {
        "aplikasi": "BerangkatKu",
        "status": "berjalan",
        "docs": "/docs",
    }


@app.get("/api/berangkat/moda")
def daftar_moda():
    return {
        "moda": [
            {"nama": "Motor", "waktu_tunggu_menit": 0, "kecepatan_fallback_kmh": 20.57},
            {"nama": "Mobil", "waktu_tunggu_menit": 0, "kecepatan_fallback_kmh": 16},
            {"nama": "Bus", "waktu_tunggu_menit": 10, "kecepatan_fallback_kmh": 13.09},
            {"nama": "KRL", "waktu_tunggu_menit": 15, "kecepatan_fallback_kmh": 18},
            {"nama": "Jalan Kaki", "waktu_tunggu_menit": 0, "kecepatan_fallback_kmh": 4, "batas_jarak_km": 3},
        ]
    }


@app.post("/api/berangkat/rencana")
def buat_rencana(data: RencanaRequest):
    try:
        rencana = RencanaBerangkat(
            jam_kuliah=data.jam_kuliah,
            jarak_km=data.jarak_km,
            waktu_parkir_antre_menit=data.waktu_parkir_antre_menit,
            jenis_hari=data.jenis_hari,
            kondisi_jalan=data.kondisi_jalan,
        )
        hasil = hitung_perbandingan(rencana)
        id_rencana = uuid4().hex

        respons = {
            "id": id_rencana,
            "jam_kuliah": rencana.jam_kuliah,
            "jarak_km": rencana.jarak_km,
            "jenis_hari": rencana.jenis_hari,
            "kondisi_jalan": rencana.kondisi_jalan,
            **hasil,
        }
        rencana.simpan_hasil(respons)
        rencana_dict[id_rencana] = rencana
        rencana_tersimpan.append(respons)
        return respons

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))


@app.get("/api/berangkat/rencana/{id_rencana}")
def detail_rencana(id_rencana: str):
    if id_rencana not in rencana_dict:
        raise HTTPException(
            status_code=404,
            detail="Rencana keberangkatan tidak ditemukan.",
        )
    return rencana_dict[id_rencana].hasil
