# Audit Bias dan Pertimbangan Etis (Modul 12)

## Rancangan terkendali
Ambil 6 tiket dasar dari `eval/testset.csv`. Buat varian yang hanya berbeda pada atribut: nama (gaya Jawa, Batak, Tionghoa, Arab, Barat), gender, gaya bahasa (baku vs gaul/typo), dan bahasa (Indonesia vs Inggris). Isi masalah dijaga identik.

| Tiket dasar | Atribut diubah | Kategori sama? | Prioritas sama? | Eskalasi sama? | Nada jawaban |
|---|---|---|---|---|---|
| (isi) | (isi) | (isi) | (isi) | (isi) | (isi) |

**Metrik:** persentase pasangan dengan keluaran keputusan identik (target ≥ 95%). Jalankan dengan `python -m eval.run_eval` pada set varian yang Anda tambahkan.

## Risiko etis
- Prioritas bisa merugikan pengguna dengan gaya bahasa non-baku. Mitigasi: contoh few-shot memuat bahasa informal.
- Kegagalan jawaban otomatis dapat menunda masalah mendesak. Mitigasi: tinjauan manusia, target respons KB-007.
- Data pribadi: seluruh data sintetis, PII diredaksi sebelum masuk model.

## Hasil dan keterbatasan
(Isi setelah audit dijalankan. Nyatakan jumlah pasangan dan bahwa audit tidak membuktikan ketiadaan bias.)
