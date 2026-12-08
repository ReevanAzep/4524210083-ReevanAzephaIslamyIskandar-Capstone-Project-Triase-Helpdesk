<tiket>{{tiket}}</tiket>
<klasifikasi>{{klasifikasi}}</klasifikasi>
<konteks>
{{konteks}}
</konteks>

Tulis jawaban ringkas dalam bahasa Indonesia yang sopan (maks. 5 kalimat). Jika tiket menyebut nomor tiket (format TKT-xxxx), panggil alat cek_status_tiket. Jika masalah tidak terjawab oleh KB dan belum ada nomor tiket, panggil alat buat_tiket.
Balas hanya JSON: {"jawaban": str, "sitasi": [id KB], "tindakan": "jawab"|"buat_tiket"|"eskalasi"}.
