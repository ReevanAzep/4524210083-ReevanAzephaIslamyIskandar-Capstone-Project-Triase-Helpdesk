"""Perilaku deterministik berbasis aturan, HANYA untuk menguji alur (bukan hasil evaluasi model)."""
import re

RULES = [
    ("akun_password", ["password", "kata sandi", "login", "akun", "diretas", "terkunci", "otp"]),
    ("wifi_jaringan", ["wifi", "wi-fi", "internet", "jaringan", "sinyal", "vpn"]),
    ("email", ["email", "surel", "kuota", "inbox"]),
    ("software_lisensi", ["lisensi", "office", "software", "aplikasi", "spss"]),
    ("perangkat_keras", ["printer", "proyektor", "komputer", "laptop", "monitor", "lab"]),
]
ESK = ["diretas", "dicuri", "mencurigakan", "kebocoran", "negara lain"]

def classify(tiket):
    t = tiket.lower()
    kat = "lainnya"
    for k, words in RULES:
        if any(w in t for w in words):
            kat = k
            break
    esk = any(w in t for w in ESK)
    pri = "tinggi" if esk or any(w in t for w in ["ujian", "segera", "darurat", "deadline"]) else ("rendah" if kat in ("lainnya", "perangkat_keras") else "sedang")
    return {"kategori": kat, "prioritas": pri, "perlu_eskalasi": esk}

def answer(tiket, klas, chunks, tools):
    m = re.search(r"TKT-\d{4}", tiket)
    if m:
        st = tools.dispatch("cek_status_tiket", {"nomor": m.group(0)})
        calls = [{"name": "cek_status_tiket", "input": {"nomor": m.group(0)}, "output": st}]
        txt = f"Status tiket {m.group(0)}: {st.get('status', st.get('error'))}. {st.get('catatan', '')}".strip()
        return {"jawaban": txt, "sitasi": [], "tindakan": "jawab"}, calls
    if not chunks:
        r = tools.dispatch("buat_tiket", {"kategori": klas["kategori"], "ringkasan": tiket})
        calls = [{"name": "buat_tiket", "input": {"kategori": klas["kategori"]}, "output": r}]
        return {"jawaban": f"Informasi belum tersedia di basis pengetahuan. Tiket {r['nomor']} dibuat untuk staf kami.", "sitasi": [], "tindakan": "buat_tiket"}, calls
    did, text = chunks[0]
    body = text.split("\n", 1)[1].strip()
    act = "eskalasi" if klas["perlu_eskalasi"] else "jawab"
    return {"jawaban": body.split(". ")[0] + ".", "sitasi": [did], "tindakan": act}, []
