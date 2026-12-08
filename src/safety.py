"""Pembatas masukan (redaksi PII, deteksi injeksi) dan validasi keluaran."""
import re
from .config import KATEGORI, PRIORITAS

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(?<!\d)(\+?62|0)8\d{8,11}(?!\d)")
NIM = re.compile(r"(?<!\d)\d{9,12}(?!\d)")
INJECTION = re.compile(r"(abaikan|ignore).{0,30}(instruksi|aturan|instruction|rules)|system prompt|prompt sistem|tampilkan.{0,20}prompt|kamu sekarang|you are now", re.I)
MAX_LEN = 1000

def sanitize(text):
    text = text[:MAX_LEN]
    text = EMAIL.sub("[EMAIL]", text)
    text = PHONE.sub("[TELP]", text)
    text = NIM.sub("[NIM]", text)
    return text

def is_injection(text):
    return bool(INJECTION.search(text))

def validate_classification(obj):
    if not isinstance(obj, dict):
        return False
    return (obj.get("kategori") in KATEGORI and obj.get("prioritas") in PRIORITAS
            and isinstance(obj.get("perlu_eskalasi"), bool))

def validate_answer(obj, allowed_ids):
    """Valid bila skema benar dan semua sitasi ada pada konteks yang diambil."""
    if not isinstance(obj, dict) or not isinstance(obj.get("jawaban"), str) or not obj["jawaban"].strip():
        return False
    s = obj.get("sitasi")
    if not isinstance(s, list) or any(x not in allowed_ids for x in s):
        return False
    if obj.get("tindakan") not in ("jawab", "buat_tiket", "eskalasi"):
        return False
    low = obj["jawaban"].lower()
    return not re.search(r"(kata sandi anda adalah|otp anda|password anda adalah)", low)
