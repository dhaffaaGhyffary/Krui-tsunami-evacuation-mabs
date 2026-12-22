# Isu yang diketahui dan keterbatasan model

| # | Isu | Dampak | Status |
|---|-----|--------|--------|
| 1 | **Sisa gerak tick dibuang di setiap simpul.** Pejalan dan sepeda motor yang tiba di sebuah simpul berhenti sampai akhir tick; pergerakan ke simpul berikutnya baru dimulai di tick berikutnya. | Kecepatan efektif lebih rendah daripada kecepatan nominal; besarnya bergantung pada kerapatan titik pada data jalan. Pada uji satu jejak lapang, waktu model 1.078 s vs 859 s pada Strava (+25%). | Dugaan, sedang diuji (lihat `docs/VALIDATION.md`). Bila terkonfirmasi, perbaikan akan mengubah semua hasil. |
| 2 | **Penumpang kendaraan dikelompokkan menurut urutan kedatangan global**, bukan rumah tangga (2 jiwa per motor, 4 per mobil). | Jumlah jiwa tanpa rute pada peta berbeda antarskenario (mis. 232, 239, 208), padahal jumlah titik asal tanpa rute (`unrouted_people`) selalu 232. | Diketahui. |
| 3 | **Shelter dipilih berdasarkan jarak lurus terdekat**, tanpa pilihan cadangan. Bila shelter itu tak terjangkau lewat jaringan jalan, titik asal dihitung "tanpa rute". | Dapat menaikkan jumlah jiwa tanpa rute; kapasitas shelter diabaikan. | Diketahui; perbaikan (shelter kedua) belum dibuat. |
| 4 | **Sepeda motor dan pejalan tidak dipengaruhi kemacetan.** Hanya mobil memakai car-following (GM). `peak_congestion` hanya indikator. | Hasil sepeda motor merupakan batas atas. | Diketahui. |
| 5 | **Tsunami tidak dimodelkan** (tanpa gelombang, waktu tiba, genangan). Golden time 25 menit adalah asumsi. | Jalan tergenang atau rusak tidak diperhitungkan. | Di luar ruang lingkup. |
| 6 | Eksperimen `KRUI_S1–S5` lama tidak mengatur tunda secara eksplisit. | Jangan dipakai untuk hasil. | Dipertahankan untuk riwayat. |
| 7 | CSV jiwa gagal hanya ditulis pada run pertama tiap eksperimen. | Untuk peta, bukan untuk statistik. | Disengaja. |
