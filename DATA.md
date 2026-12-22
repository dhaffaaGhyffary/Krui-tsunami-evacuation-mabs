# Data masukan

Model membaca tiga shapefile dari folder di samping file `.nlogox` (`model/`). Data **belum disertakan** di repositori sampai hak distribusi ulangnya dipastikan.

| Folder | Berkas | Geometri | Atribut |
|---|---|---|---|
| `road_network/` | `road_network.shp`, `.prj`, `.dbf`, `.shx` | Garis | `DIRECTION` = `two-way` / `north` / `east` / `south` / `west` |
| `population_distribution/` | `population_distribution.shp` (+ pelengkap) | Titik | Tidak dibaca. 1 titik = 1 jiwa (17.788 titik) |
| `shelter_locations/` | `shelter_locations.shp` (+ pelengkap) | Titik | Tidak dibaca. 8 titik evakuasi [konfirmasi dari keluaran model]; kapasitas diabaikan |

Persyaratan:
- Sistem koordinat terproyeksi dalam meter yang sama untuk ketiganya: **WGS 1984 UTM Zona 48S (EPSG:32748)** [konfirmasi dari `road_network.prj`].
- Jalan satu arah: `north`/`east`/`south`/`west` berarti ruas dibuat hanya pada arah yang berselisih ≤ 90° dengan arah tersebut.
- Titik populasi yang diperbanyak (beberapa jiwa pada koordinat sama) boleh; total titik = total populasi.
- Shelter dipasang ke persimpangan terdekat dalam radius 20 patch.

Data pendukung peta (bukan masukan model, tidak disertakan):
- Raster indeks bahaya tsunami InaRISK (BNPB), hanya untuk konteks.
- Batas wilayah dari Peta Rupa Bumi Indonesia (BIG).
- Citra dasar peta Esri World Imagery (tidak didistribusikan ulang).

Lengkapi sebelum repo dipublikasikan:
- Sumber, tahun, dan lisensi tiap lapisan: [ISI]
- Prosedur pembuatan titik populasi (sumber jumlah penduduk, cara perbanyakan di QGIS): [ISI]
- Jumlah persimpangan dan ruas hasil pembacaan model (lihat panel Output): [ISI]
- Pastikan titik populasi tidak membuka data pribadi tingkat rumah tangga.
