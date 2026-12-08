# Perkiraan Biaya Bulanan dan Rancangan Keandalan (Modul 13)

## Asumsi terbuka (ubah sesuai ukuran nyata)
| Asumsi | Nilai |
|---|---|
| Tiket per bulan | 3.000 |
| Panggilan per tiket | 2 (klasifikasi + jawaban) |
| Token masuk per tiket | ~1.800 (system 300, few-shot 400, konteks RAG 800, tiket 300) |
| Token keluar per tiket | ~250 |
| Harga input / output per 1 juta token | **isi dari halaman harga resmi model yang dipakai** |
| Tingkat coba ulang | 10% |

## Rumus
`biaya = tiket × 1,1 × (token_masuk × harga_in + token_keluar × harga_out) / 1.000.000`

Total token/bulan: masuk ≈ 3.000 × 1.800 × 1,1 ≈ 5,9 juta; keluar ≈ 3.000 × 250 × 1,1 ≈ 0,83 juta. Kalikan dengan harga untuk memperoleh biaya. Hitung skenario ×3 trafik dan dengan model lebih kecil untuk klasifikasi.

## Mekanisme keandalan (R4)
- `temperature = 0` pada semua panggilan.
- Skema keluaran + validasi + coba ulang satu kali.
- Gagal aman ke staf manusia.
- Alasan: keragaman antar-panggilan pada kasus keamanan tidak dapat diterima; ukur dengan menjalankan set uji 3× dan hitung persentase keluaran identik (isi pada laporan).
