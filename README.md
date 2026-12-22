# Simulasi Evakuasi Tsunami Krui: Model Multi-Agen Berbasis GIS (NetLogo)

**Summary (EN).** A NetLogo 7.0.3 agent-based model of near-field tsunami evacuation in Krui, Lampung. 17,788 residents evacuate on foot, by motorcycle, or by car to the nearest shelter along a GIS-derived road network. The model estimates how many residents reach a shelter within a 25-minute golden time under different mode shares and pre-evacuation delays. **It does not model the tsunami itself** (no wave propagation, arrival time, or inundation); the golden time is an input assumption.

## 1. Untuk apa model ini?
Model ini menjawab satu pertanyaan: **berapa banyak penduduk Krui yang sempat mencapai shelter dalam golden time 25 menit**, bila komposisi moda transportasi (jalan kaki, sepeda motor, mobil) dan tunda awal evakuasi berbeda-beda.

NetLogo dipakai untuk mensimulasikan setiap penduduk sebagai **agen**. Pada tiap detik simulasi, agen berjalan atau berkendara menyusuri jaringan jalan hasil data GIS menuju shelter. Dari 450 simulasi (3 skenario moda × 5 tunda awal × 30 repetisi) dihitung tingkat evakuasi, waktu capai 50/90/95% populasi, dan tunda kritis. Lokasi jiwa yang gagal evakuasi diekspor sebagai CSV untuk dipetakan di ArcGIS Pro atau QGIS.

### Ruang lingkup: apa yang TIDAK dimodelkan
> **Pemodelan hidrodinamika tsunami tidak digunakan dalam penelitian ini.** Model ini tidak menghitung perambatan gelombang, waktu tiba tsunami, tinggi atau kedalaman genangan, maupun jalan yang tergenang atau rusak.
> - Golden time 25 menit adalah **masukan asumsi**, bukan hasil simulasi tsunami.
> - Evakuasi dianggap berhasil bila agen mencapai persimpangan shelter sebelum golden time, tanpa mempertimbangkan apakah jalur itu benar-benar tergenang.
> - Shelter dianggap aman dan berkapasitas tak terbatas. Rute bersifat statis (tanpa penghitungan ulang).
> - Penggabungan dengan model genangan tsunami (misalnya model numerik seperti COMCOT) merupakan pengembangan lanjutan, bukan bagian dari repositori ini.

Keterbatasan lain: kecepatan sepeda motor belum dikalibrasi, sepeda motor dan pejalan kaki tidak dipengaruhi kemacetan, shelter dipilih menurut jarak lurus terdekat, dan penumpang kendaraan dikelompokkan menurut urutan kedatangan (bukan rumah tangga).

## 2. Kebutuhan dan struktur folder
- NetLogo **7.0.3** (format `.nlogox`) dengan ekstensi `gis` bawaan.
- ArcGIS Pro atau QGIS hanya untuk membuat peta dari CSV keluaran (opsional).

```
krui-tsunami-evacuation-mabs/
├── README.md  LICENSE  CITATION.cff  CHANGELOG.md  DATA.md  requirements.txt
├── docs/        PARAMETERS.md  KNOWN_ISSUES.md  VALIDATION.md
├── analysis/    summarize_delay_results.py   <- ringkasan statistik dari CSV hasil
├── results/     BehaviorSpace_450_runs.csv, Excel kompilasi
└── model/
    ├── Evacuation_Krui.nlogox
    ├── road_network/            <- SHP jalan (+ .prj, .dbf, .shx)
    ├── population_distribution/ <- SHP titik populasi
    ├── shelter_locations/       <- SHP titik shelter
    └── output/
        ├── congestion/          <- CSV kemacetan per ruas (tidak ikut git)
        └── failed/              <- CSV lokasi jiwa gagal (tidak ikut git)
```
Tiga folder shapefile **harus berada di samping file `.nlogox`** karena model membacanya dengan path relatif. Folder `output/` harus sudah ada sebelum simulasi dijalankan.

## 3. Masukan (input)
### 3.1 Data GIS (3 shapefile)
| Folder / berkas | Geometri | Isi | Atribut yang dibaca model |
|---|---|---|---|
| `road_network/road_network.shp` | Garis | Jaringan jalan | **`DIRECTION`** (wajib): `two-way` untuk jalan dua arah; `north`, `east`, `south`, atau `west` untuk jalan satu arah |
| `population_distribution/population_distribution.shp` | Titik | Penduduk, **1 titik = 1 jiwa** (titik diperbanyak di GIS sebelum dimasukkan; total 17.788) | Tidak ada |
| `shelter_locations/shelter_locations.shp` | Titik | Lokasi shelter; tiap titik dipasang ke persimpangan terdekat dalam radius 20 patch | Tidak ada (kapasitas tidak dipakai) |

Syarat: ketiganya memakai **sistem koordinat terproyeksi dalam meter** yang sama (berkas `road_network.prj` dipakai sebagai acuan; pada data Krui dan Kota Agung: WGS 1984 UTM Zona 48S, EPSG:32748 [konfirmasi dari `.prj`]). Cakupan dunia model ditentukan oleh gabungan jaringan jalan dan titik populasi, jadi shelter di luar cakupan itu tidak terbaca. Rincian: lihat `DATA.md`.

### 3.2 Parameter di antarmuka NetLogo
| Parameter | Nilai bawaan | Satuan | Arti |
|---|---|---|---|
| `Persen_Pejalan`, `Persen_Motor` | 40, 40 | % | Peluang moda tiap penduduk; sisanya (100 − keduanya) = mobil |
| `Tunda_Awal_Pejalan`, `Tunda_Awal_Kendaraan` | 5 | menit | Tunda awal *d* sebelum penduduk mulai bergerak |
| `Sebaran_Tunda_Pejalan`, `Sebaran_Tunda_Kendaraan` | 1,0 | menit | Parameter skala σ sebaran Rayleigh (rata-rata ≈ 1,25 menit) |
| `immediate_evacuation` | off | saklar | on = tunda nol bagi semua penduduk |
| `Kecepatan_Pejalan`, `Variasi_Kecepatan_Pejalan` | 4,0 dan 0,65 | ft/s | Rata-rata dan simpangan baku kecepatan jalan |
| `Kecepatan_Motor` | 25 | ft/s | Kecepatan sepeda motor (konstan) |
| `Kecepatan_Maks_Mobil`, `Akselerasi_Mobil`, `Sensitivitas_Mobil` | 20; 5; 0,14 | mph; ft/s²; mi²/jam | Parameter mobil (car-following model General Motors) |

Konstanta di kode (`setup-init-val`): golden time `golden_time_sec = 1500` (25 menit), 1 tick = 1 detik, penumpang 2 per motor dan 4 per mobil, bobot motor 0,5 pada indikator kemacetan. Nilai bawaan antarmuka tidak sama dengan nilai eksperimen. **Eksperimen BehaviorSpace mengatur sendiri semua parameter penting di perintah *setup*-nya.**

### 3.3 Urutan menjalankan manual
1. Buka `Evacuation_Krui.nlogox`.
2. Atur slider dan saklar sesuai skenario. Untuk hasil identik dengan eksperimen, ketik di Command Center `random-seed 1` sebelum langkah 3.
3. Tekan **READ (1/2)** (membaca GIS, membangun jaringan dan shelter), lalu **Read (2/2)** (membuat penduduk dan menghitung rute A\*).
4. Tekan **GO**. Simulasi berhenti sendiri pada 25 menit atau bila semua agen selamat.
5. Tombol *Initialize* (mengatur nilai awal) bersifat opsional karena READ (1/2) sudah memanggilnya. *Break Links* hanya alat uji manual dan tidak dipakai di eksperimen.

## 4. Keluaran (output)
### 4.1 Di layar NetLogo
- **Monitor:** waktu (menit), terevakuasi, belum terevakuasi, tingkat evakuasi (%), laju per moda, jumlah agen.
- **Grafik:** *Evacuation Progress*, *Evacuation Time Histogram*, *Road Congestion*.
- **Panel Output:** laporan akhir (terevakuasi, belum terevakuasi, **jiwa tanpa rute**, masih di lapangan) dan baris **"Cek rekonsiliasi"** (jumlah baris CSV jiwa gagal harus = total populasi − terevakuasi).

### 4.2 Tabel BehaviorSpace (format *Table*) — satu baris per simulasi
| Kolom | Arti |
|---|---|
| `ticks * tick_to_sec / 60` | Menit simulasi saat berhenti (25) |
| `evacuation_rate` | Jiwa terevakuasi ÷ 17.788 × 100 (%) |
| `total_people` | Total populasi (17.788) |
| `(count pedestrians ...) + 2*(...) + 4*(...)` | Jiwa terevakuasi (pejalan + 2 × motor + 4 × mobil) |
| `count pedestrians / motorcycles / cars with [evacuated?]` | Jumlah **agen** (bukan jiwa) yang selamat per moda |
| `pedestrian-evac-rate`, `motorcycle-evac-rate`, `car-evac-rate` | Laju selamat per moda (%) dari agen moda itu yang terbentuk |
| `peak_congestion` | Kendaraan-ekuivalen maksimum pada satu ruas (tanpa satuan, bukan persen; tidak memengaruhi kecepatan) |
| `unrouted_people` | Jiwa yang titik asalnya tak punya rute ke shelter |
| `time-to-pct 50 / 90 / 95` | Menit saat 50/90/95% populasi terevakuasi; **−1 = tidak tercapai** dalam 25 menit (jangan dirata-ratakan) |
| `Persen_Pejalan`, `Persen_Motor`, `Tunda_Awal_Pejalan` | Parameter run, agar tiap baris mandiri |

### 4.3 CSV kemacetan per ruas (setiap run) — `output/congestion/`
Nama: `congestion_map_krui_ped{P}_moto{M}_tau{T}_run{N}.csv`. Kolom: `road_id`, `world_x`, `world_y` (titik tengah ruas), `traffic_max` (puncak kendaraan-ekuivalen), `crowd_max` (puncak pejalan). Koordinat dalam sistem koordinat `road_network.prj`. Untuk peta, impor sebagai titik XY.

### 4.4 CSV jiwa yang gagal evakuasi (untuk peta) — `output/failed/`
Nama: `failed_agents_krui_ped{P}_moto{M}_tau{T}_run{N}.csv`. **Satu baris = satu jiwa** yang belum terevakuasi saat simulasi berhenti.

| Kolom | Arti |
|---|---|
| `run`, `skenario`, `tunda_awal_menit` | Identitas run |
| `moda` | `pejalan`, `motor`, `mobil`, atau `penduduk` (belum sampai persimpangan) |
| `status` | `di_jalan`, `belum_bergerak`, `jalan_ke_persimpangan`, `tanpa_rute`, `kelompok_tanpa_rute`, `menunggu_kelompok` |
| `home_x`, `home_y` | Lokasi rumah (untuk peta asal penduduk yang gagal) |
| `akhir_x`, `akhir_y` | Posisi terakhir saat berhenti |

- Tertulis otomatis pada **run pertama** tiap eksperimen (`behaviorspace-run-number` ≤ 1, termasuk run manual yang bernomor 0). Run ke-2 dan seterusnya tidak menulis supaya ukuran file terkendali. Aktifkan paksa dengan `set export_failed? true`.
- Bila folder `output/failed/` tidak ada, file ditulis ke `output/congestion/` dan lokasinya dicetak di panel Output.
- **Sistem koordinat** sama dengan `road_network.prj`. Di ArcGIS Pro pakai *XY Table To Point* dengan sistem koordinat yang diimpor dari layer jalan (WGS 1984 UTM Zona 48S; jangan memilih GCS WGS 1984). Banyak jiwa memiliki koordinat rumah yang sama, jadi peta lebih baik dibuat dengan heksagon atau kerapatan, bukan titik biasa.

### 4.5 Hasil agregat
CSV BehaviorSpace diolah di luar model (Python dan Excel) menjadi rata-rata, simpangan baku, selang kepercayaan 95%, selisih skenario, dan tunda kritis. Simpan berkas hasil akhir di folder `results/`.

## 5. Eksperimen BehaviorSpace
| Eksperimen | Isi | Catatan |
|---|---|---|
| `DELAY_S{1,2,3}_..._d{0,2,5,10,15}` | 15 eksperimen: skenario × tunda awal, 30 repetisi (total 450 run) | Hasil utama naskah. Benih acak = nomor run. d = 0 menyalakan `immediate_evacuation` otomatis. |
| `MAP_S{1,2,3}_d{0,5,10}` | 9 eksperimen, 1 repetisi, mengekspor CSV jiwa gagal | Mereproduksi run 1 eksperimen `DELAY_*` yang sepadan |
| `KRUI_S1–S5` | Eksperimen lama | **Tidak dipakai untuk hasil**: tidak mengatur tunda secara eksplisit |

Skenario: **S1** pejalan 100%; **S2** pejalan 50% dan motor 50%; **S3** pejalan 40%, motor 40%, mobil 20%. Contoh headless:
`netlogo-headless.sh --model model/Evacuation_Krui.nlogox --experiment DELAY_S1_Pejalan100_d0 --table results/raw/S1_d0.csv`

## 6. Pemecahan masalah
- **"GAGAL simpan" di panel Output:** folder `output/congestion/` atau `output/failed/` belum ada; buat foldernya.
- **Titik muncul di tempat yang salah di GIS:** sistem koordinat tabel XY belum sama dengan `road_network.prj`.
- **Jumlah baris CSV jiwa gagal ≠ total − terevakuasi:** lihat baris "Cek rekonsiliasi" dan laporkan sebagai isu.
- **Hasil beda tipis dari tabel naskah:** pastikan `random-seed` dan nomor run sama (lihat 3.3).

## 7. Hasil simulasi dan analisis
`results/BehaviorSpace_450_runs.csv` berisi keluaran akhir 450 simulasi dan `results/Kompilasi_Hasil_Simulasi_Delay_Evakuasi_Krui.xlsx` ringkasan berumus beserta grafik Excel. Untuk mereproduksi ringkasan statistik (rata-rata, SD, CI 95%, waktu capai, tunda kritis):
```
pip install -r requirements.txt
python analysis/summarize_delay_results.py results/BehaviorSpace_450_runs.csv
```
Rincian berkas: `results/README.md`.

## 8. Isu yang diketahui dan validasi
Lihat `docs/KNOWN_ISSUES.md` (mis. pembulatan waktu di simpul pada pergerakan pejalan yang masih diuji, pengelompokan penumpang kendaraan, pilihan shelter tanpa cadangan) dan `docs/VALIDATION.md` (uji waktu tempuh dengan jejak lapang). Riwayat versi: `CHANGELOG.md`.

## 9. Sitasi dan lisensi
- **Kode:** MIT (lihat `LICENSE`). **Data dan hasil:** lihat `DATA.md`; lisensi data belum ditetapkan [ISI].
- Sitasi perangkat lunak: lihat `CITATION.cff`. Naskah: [ISI: judul, penulis, jurnal, DOI setelah terbit].
- Model diadaptasi dari kerangka ABM evakuasi tsunami multimoda (Wang dkk., 2016; Mostafizi dkk., 2019) dan Widiyanto dkk. (2021). [PERLU VERIFIKASI sitasi lengkap]
- Rencana: arsipkan rilis di Zenodo untuk DOI. Pemegang hak cipta pada `LICENSE` dan `CITATION.cff` perlu dikonfirmasi dengan co-author dan institusi.
