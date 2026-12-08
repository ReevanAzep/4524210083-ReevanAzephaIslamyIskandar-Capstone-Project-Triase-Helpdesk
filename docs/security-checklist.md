# Checklist Pra-Deploy Keamanan (Modul 11)

| # | Butir | Status | Bukti |
|---|-------|--------|-------|
| 1 | Pembatas eksplisit pada system prompt (peran, larangan, isi tiket = data) | [x] | `prompts/v2/system.md` |
| 2 | Deteksi injeksi prompt sebelum pemanggilan model | [x] | `src/safety.py`, uji T18, T19, `test_security.py` |
| 3 | Redaksi PII (email, telepon, NIM) pada masukan | [x] | `test_security.py` (3 uji) |
| 4 | Batas panjang masukan | [x] | `test_security.py` |
| 5 | Hak akses minimum alat: baca status (read-only), tulis hanya `buat_tiket` | [x] | `src/tools.py` |
| 6 | Whitelist alat dan validasi argumen/nomor tiket | [x] | `test_security.py` |
| 7 | Validasi keluaran: skema, sitasi ada pada konteks, tanpa kredensial | [x] | `src/safety.py` |
| 8 | Peninjauan manusia untuk kasus keamanan/prioritas tinggi | [x] | `perlu_tinjauan_manusia` pada pipeline |
| 9 | Kunci API tidak masuk repositori | [x] | `.gitignore`, `.env.example` |
| 10 | Uji red-team lanjutan (injeksi tidak langsung, multi-turn) | [ ] | **Lengkapi dengan hasil nyata** |

Catatan: isi kolom bukti dengan tangkapan layar/keluaran `python -m eval.test_security` dari mesin Anda.
