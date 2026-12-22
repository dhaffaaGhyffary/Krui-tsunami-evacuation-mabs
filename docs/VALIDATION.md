# Validasi dan uji kewajaran

> Status: **draf**. Satu uji lapang sudah dilakukan; penyebab selisih belum dipastikan.

## Uji waktu tempuh pejalan (satu jejak lapang)
| | Lapang (Strava) | Model v7.2 |
|---|---|---|
| Jarak | 1,01 km | [ISI: panjang jalur A\* di model] |
| Waktu | 14:19 (859 s, waktu bergerak) | 1.078 s (evakuasi segera ON, 1 penduduk) |
| Kecepatan | ≈ 1,176 m/s | 3,8 ft/s = 1,158 m/s (variasi 0) |
| Selisih waktu | – | +219 s (+25%) |

Jejak GPS tidak diunggah demi privasi.

### Langkah penelusuran
1. Hitung rute terpendek di jaringan jalan model (Network Analyst) antara titik awal dan tujuan yang sama. Hasil ≈ 1,0 km menunjuk pada pembulatan waktu di simpul (isu 1); ≈ 1,25 km menunjuk pada jaringan jalan yang tidak memuat jalur yang dilalui.
2. Jalankan ulang dengan kecepatan dua kali lipat (7,6 ft/s): panjang jalur ≈ 2 × 1,158 × (T₁ − T₂) m, dan kerugian pembulatan ≈ T₁ − panjang ÷ 1,158 s. Perhitungan kasar.

### Hasil dan keputusan
[ISI: hasil tes 1 dan 2, keputusan perbaikan, dan galat relatif setelah perbaikan = (T_model − T_lapang) ÷ T_lapang.]

## Catatan
- Satu jejak hanya uji kewajaran, belum validasi. Sebutkan cakupan yang tervalidasi (kecepatan dan waktu tempuh pejalan), bukan seluruh model.
- Tunda awal, pilihan moda, dan perilaku massal belum divalidasi.
