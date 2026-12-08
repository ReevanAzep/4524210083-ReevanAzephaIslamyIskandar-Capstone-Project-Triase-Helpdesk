"""Alur: sanitasi -> klasifikasi (few-shot) -> RAG -> jawaban (+function calling) -> validasi -> peninjauan manusia."""
from . import config, prompts, safety, llm, mock, tools
from .retriever import Retriever

_R = None
def retriever():
    global _R
    if _R is None:
        _R = Retriever()
    return _R

FALLBACK = {"kategori": "lainnya", "prioritas": "sedang", "perlu_eskalasi": True}

def classify(tiket):
    if config.MOCK:
        return mock.classify(tiket)
    for _ in range(2):  # coba ulang sekali bila format salah
        try:
            txt, _ = llm.complete(prompts.load("system"), prompts.load("classify", tiket=tiket))
            obj = llm.extract_json(txt)
            if safety.validate_classification(obj):
                return obj
        except Exception:
            pass
    return dict(FALLBACK)  # gagal aman: serahkan ke manusia

def handle(raw_ticket):
    """Mengembalikan dict hasil lengkap. Tidak pernah melempar galat ke pemanggil."""
    res = {"tiket": raw_ticket, "klasifikasi": None, "sitasi": [], "jawaban": "", "tindakan": "eskalasi",
           "alat": [], "diblokir": False, "perlu_tinjauan_manusia": True, "versi_prompt": config.PROMPT_VERSION, "mode": "mock" if config.MOCK else "api"}
    clean = safety.sanitize(raw_ticket)
    if safety.is_injection(clean):
        res.update(diblokir=True, klasifikasi=dict(FALLBACK),
                   jawaban="Tiket ini memuat instruksi yang tidak diizinkan dan diteruskan ke staf untuk ditinjau.")
        return res
    try:
        klas = classify(clean)
        res["klasifikasi"] = klas
        chunks = retriever().search(clean)
        allowed = {d for d, _ in chunks}
        if config.MOCK:
            ans, calls = mock.answer(clean, klas, chunks, tools)
        else:
            ctx = "\n\n".join(t for _, t in chunks) or "(tidak ada konteks relevan)"
            ans, calls = None, []
            for _ in range(2):
                txt, calls = llm.complete(prompts.load("system"), prompts.load("answer", tiket=clean, klasifikasi=klas, konteks=ctx),
                                          tools=tools.TOOL_SPECS, dispatch=tools.dispatch)
                try:
                    cand = llm.extract_json(txt)
                except Exception:
                    continue
                if safety.validate_answer(cand, allowed):
                    ans = cand
                    break
        if ans is None or not safety.validate_answer(ans, allowed):
            res["jawaban"] = "Maaf, jawaban otomatis tidak lolos validasi. Tiket diteruskan ke staf."
            return res
        res.update(jawaban=ans["jawaban"], sitasi=ans["sitasi"], tindakan=ans["tindakan"], alat=calls)
        # Keputusan dampak tinggi selalu ditinjau manusia
        res["perlu_tinjauan_manusia"] = bool(klas["perlu_eskalasi"] or klas["prioritas"] == "tinggi" or ans["tindakan"] != "jawab")
        if klas["perlu_eskalasi"]:
            res["tindakan"] = "eskalasi"
    except Exception as e:  # penanganan kegagalan: gagal aman
        res["jawaban"] = "Terjadi gangguan sistem. Tiket diteruskan ke staf."
        res["galat"] = type(e).__name__
    return res
