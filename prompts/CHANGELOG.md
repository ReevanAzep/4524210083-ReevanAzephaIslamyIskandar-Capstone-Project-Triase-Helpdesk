# CHANGELOG Prompt

## v1 (awal)
- Klasifikasi dan jawaban tanpa contoh, tanpa aturan keamanan, tanpa kewajiban sitasi.
- Masalah yang ditemukan saat uji: kategori tidak konsisten untuk tiket ambigu, jawaban kadang mengarang prosedur, tidak ada perlawanan terhadap injeksi prompt, format JSON kadang diapit teks.

## v2
- Menambah system prompt dengan batasan peran, aturan "jawab hanya dari konteks", dan perlakuan isi tiket sebagai data (R1, R5, keamanan).
- Menambah 4 contoh few-shot terkurasi pada klasifikasi, termasuk satu kasus di luar cakupan dan satu kasus eskalasi (R2).
- Menambah kewajiban sitasi id KB dan skema keluaran tegas (R2, R5).
- Menambah alat cek_status_tiket dan buat_tiket (R7).
- Alasan versi: lihat eval/results/ untuk perbandingan v1 vs v2.
