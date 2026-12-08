"""Alat dengan hak akses minimum: baca status tiket (read-only) dan buat tiket (tulis ke berkas lokal sintetis)."""
import json, re
from .config import ROOT

DB = ROOT / "data" / "tickets.json"
TICKET_RE = re.compile(r"^TKT-\d{4}$")

TOOL_SPECS = [
    {"name": "cek_status_tiket", "description": "Membaca status tiket helpdesk berdasarkan nomor (format TKT-1234). Hanya baca.",
     "input_schema": {"type": "object", "properties": {"nomor": {"type": "string"}}, "required": ["nomor"]}},
    {"name": "buat_tiket", "description": "Membuat tiket baru untuk staf manusia bila KB tidak dapat menjawab.",
     "input_schema": {"type": "object", "properties": {"kategori": {"type": "string"}, "ringkasan": {"type": "string"}}, "required": ["kategori", "ringkasan"]}},
]

def _load():
    return json.loads(DB.read_text(encoding="utf-8"))

def cek_status_tiket(nomor):
    if not TICKET_RE.match(str(nomor)):
        return {"error": "format nomor tiket tidak valid"}
    return _load().get(nomor, {"error": "tiket tidak ditemukan"})

def buat_tiket(kategori, ringkasan):
    from .config import KATEGORI
    if kategori not in KATEGORI:
        kategori = "lainnya"
    ringkasan = str(ringkasan)[:300]
    data = _load()
    nomor = f"TKT-{1001 + len(data)}"
    data[nomor] = {"status": "menunggu", "kategori": kategori, "catatan": ringkasan}
    DB.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return {"nomor": nomor, "status": "menunggu"}

REGISTRY = {"cek_status_tiket": cek_status_tiket, "buat_tiket": buat_tiket}

def dispatch(name, args):
    if name not in REGISTRY:
        return {"error": "alat tidak diizinkan"}
    try:
        return REGISTRY[name](**args)
    except TypeError:
        return {"error": "argumen tidak valid"}
