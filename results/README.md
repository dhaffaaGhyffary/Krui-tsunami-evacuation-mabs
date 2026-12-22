# Hasil simulasi

| Berkas | Isi |
|---|---|
| `BehaviorSpace_450_runs.csv` | Keluaran akhir 450 simulasi (3 skenario × 5 tunda × 30 repetisi), satu baris per run. T50/T90/T95 = −1 berarti tidak tercapai dalam 25 menit. |
| `Kompilasi_Hasil_Simulasi_Delay_Evakuasi_Krui.xlsx` | Ringkasan berumus (rata-rata, SD, CI 95%, per moda, waktu capai, selisih skenario, tunda kritis) dan grafik Excel G1–G5. |
| `summary_by_scenario_delay.csv`, `critical_delay.csv` | Dibuat oleh `analysis/summarize_delay_results.py` (tidak disimpan di repo; jalankan skrip untuk membuatnya). |

Mereproduksi ringkasan:
```
pip install -r requirements.txt
python analysis/summarize_delay_results.py results/BehaviorSpace_450_runs.csv
```
Kolom: `skenario` (S1 pejalan 100%; S2 pejalan 50% dan motor 50%; S3 pejalan 40%, motor 40%, mobil 20%), `tunda_awal_menit` (0, 2, 5, 10, 15), `tingkat_evakuasi_pct` (÷ 17.788), `jiwa_tanpa_rute_unrouted`, laju per moda, dan `peak_congestion` (indikator tanpa satuan).
