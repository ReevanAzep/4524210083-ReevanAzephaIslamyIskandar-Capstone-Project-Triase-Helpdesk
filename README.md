# Capstone: Asisten Triase Helpdesk TI Kampus

Asisten yang mengklasifikasikan tiket helpdesk TI kampus, menjawab dari basis pengetahuan (KB) dengan sitasi, memeriksa status tiket lewat alat, dan selalu meneruskan kasus berisiko ke staf manusia. **Seluruh data bersifat sintetis.**

> Kasus ini adalah contoh awal. Ganti dengan kasus yang telah disetujui dosen (Tahap Nol) bila berbeda, lalu sesuaikan `docs/` dan `data/`.

## Teknik lanjutan yang dipakai
| Teknik | Kebutuhan | Bila dihapus |
|---|---|---|
| Few-shot terkurasi (`prompts/v2/classify.md`) | R2 konsistensi format | Kategori tidak konsisten, JSON kadang rusak (ukur: v1 vs v2) |
| RAG BM25 (`src/retriever.py`) | R1 akurasi fakta, R5 sitasi | Model mengarang prosedur kampus, tanpa sitasi |
| Function calling (`src/tools.py`) | R7 tindakan pada sistem lain | Status tiket harus ditebak |
| Prompt chaining/templating (`src/pipeline.py`, `src/prompts.py`) | R2, R4 | Satu prompt besar, sulit diuji per langkah |

## Menjalankan dari nol
Prasyarat: Python 3.10+.
```bash
git clone <url-repo> && cd capstone-triase-helpdesk
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # isi ANTHROPIC_API_KEY untuk mode nyata
python -m src.main "Wifi Kampus-Secure tidak bisa connect padahal sinyal penuh"
python -m src.main "Cek status tiket TKT-1001"
```
Tanpa kunci API, program berjalan di **mode MOCK** (aturan sederhana) hanya untuk memastikan alur berjalan. **Hasil evaluasi untuk laporan wajib dari mode API.**

## Evaluasi dan pengujian
```bash
python -m eval.run_eval v1     # hasil -> eval/results/v1_<mode>_*.{csv,json}
python -m eval.run_eval v2
python -m eval.test_security   # bukti checklist keamanan
```
Bandingkan `eval/results/v1_api_metrics.json` dengan `v2_api_metrics.json` untuk menjawab "bagaimana Anda tahu hasilnya membaik".

## Struktur
`prompts/` (v1 dan v2 dipertahankan, lihat CHANGELOG) · `src/` · `data/` (KB dan tiket sintetis) · `eval/` · `docs/` · `demo/`

## Penanganan kegagalan
Keluaran tidak valid dicoba ulang sekali, lalu gagal aman ke staf manusia. Injeksi prompt diblokir sebelum model dipanggil. Sitasi yang tidak ada pada konteks ditolak.
