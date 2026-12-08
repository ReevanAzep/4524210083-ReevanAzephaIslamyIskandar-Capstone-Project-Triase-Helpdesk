# Laporan Teknis: Asisten Triase Helpdesk TI Kampus

## 1. Ringkasan eksekutif
(1 halaman: masalah, solusi, hasil utama dengan angka dari `eval/results/`.)

## 2. Masalah dan konteks
Mahasiswa dan staf Helpdesk TI terdampak. Tiket berulang (reset kata sandi, Wi-Fi, email) menumpuk, respons lambat di luar jam layanan 08.00-16.00. Saat ini dijawab manual oleh staf.

## 3. Kebutuhan
R1 akurasi fakta atas informasi internal; R2 konsistensi format; R5 sitasi dapat ditelusuri; R7 membaca/menulis data tiket; R4 keandalan.

## 4. Rancangan solusi
Teknik terpilih: few-shot (R2), RAG (R1, R5), function calling (R7), prompt chaining (R2, R4). Setiap teknik: apa yang terjadi bila dihapus (lihat README, lengkapi dengan angka ablasi).
**Sengaja tidak dipakai:** Chain-of-Thought/ToT (kasus pendek, menambah latensi dan biaya tanpa kebutuhan R3); Multimodal (tiket berupa teks); Persona (tidak ada kebutuhan gaya khusus di luar sopan-santun).

## 5. Implementasi
Arsitektur: sanitasi → deteksi injeksi → klasifikasi (few-shot) → RAG BM25 → jawaban + alat → validasi → tinjauan manusia. Prompt utama: `prompts/v2/`. Penanganan kegagalan: coba ulang, gagal aman.

## 6. Evaluasi
Set uji 24 kasus (`eval/testset.csv`). Metrik objektif: akurasi kategori, recall eskalasi keamanan, retrieval hit, validitas sitasi, format valid, kebocoran PII. Rubrik subjektif (1-5): ketepatan, kesopanan, kejelasan, dinilai oleh Anda pada 10 sampel. Tabel v1 vs v2 dan analisis kesalahan: (isi dari hasil mode API).

## 7. Keamanan, etika, dan biaya
Lihat `security-checklist.md`, `bias-audit.md`, `cost-estimate.md`.

## 8. Keterbatasan
Set uji kecil dan ditulis sendiri; KB sintetis kecil; BM25 leksikal lemah pada parafrasa; mode MOCK bukan bukti kinerja model; audit bias terbatas pada beberapa atribut; tidak diuji pada pengguna nyata.

## 9. Rencana kelanjutan
Retrieval hibrida (embedding), set uji lebih besar, pemantauan produksi, tata kelola prompt (versi, review, regresi).
