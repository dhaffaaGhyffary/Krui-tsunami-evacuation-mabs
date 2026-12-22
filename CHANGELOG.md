# Riwayat perubahan

## v7.2
- `export-failed-agents` aktif otomatis pada run pertama (`behaviorspace-run-number <= 1`, termasuk run manual); run ke-2 dan seterusnya tidak menulis.
- Folder cadangan `output/congestion/` bila `output/failed/` tidak ada.

## v7.1
- Ekspor CSV jiwa yang gagal evakuasi (`output/failed/`), satu baris per jiwa, dengan rekonsiliasi terhadap total populasi.
- Sembilan eksperimen `MAP_*` (1 repetisi, benih = nomor run 1).

## v7
- 15 eksperimen `DELAY_<skenario>_d<menit>` (3 skenario × tunda 0, 2, 5, 10, 15 menit × 30 repetisi).
- Golden time menjadi variabel `golden_time_sec` (1500 s); `evacuation_rate` memakai total penduduk (17.788) sebagai penyebut; metrik `unrouted_people`, `time-to-pct`.
- Path ekspor kemacetan menjadi relatif (`output/congestion/`).

## Direncanakan (belum dirilis)
- Perbaikan pergerakan pejalan dan motor agar sisa gerak tick dibawa ke segmen berikutnya (lihat `docs/KNOWN_ISSUES.md`). Akan mengubah hasil, sehingga seluruh simulasi harus diulang.
