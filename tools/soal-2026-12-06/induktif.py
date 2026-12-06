"""Soal TIU Penalaran induktif."""
from itertools import product
from umum import soal

SOAL = []

SOAL.append(soal('TIU', 'Verbal', 'Penalaran induktif', 'mudah',
 'Kantor pelayanan cabang A, B, C, dan D menerapkan sistem antrean daring. Setelah tiga bulan, rata-rata waktu tunggu warga di keempat cabang itu turun 30–45 persen. Jumlah petugas dan jam layanan di keempat cabang tidak berubah selama periode tersebut.\n\nKesimpulan yang paling kuat berdasarkan informasi di atas adalah ...',
 ['Antrean daring pasti menurunkan waktu tunggu di semua kantor pelayanan di Indonesia',
  'Antrean daring kemungkinan besar berperan menurunkan waktu tunggu di cabang yang menerapkannya',
  'Waktu tunggu tidak dipengaruhi oleh jumlah petugas',
  'Warga lebih menyukai antrean daring daripada antrean manual',
  'Cabang yang tidak menerapkan antrean daring pasti memiliki waktu tunggu lebih lama'],
 'B',
 'Polanya konsisten di empat cabang, dan faktor lain (jumlah petugas, jam layanan) tidak berubah. Kesimpulan yang wajar adalah antrean daring kemungkinan besar berperan menurunkan waktu tunggu di cabang tersebut. Jawabannya B.\n'
 'A dan E memakai kata pasti dan memperluas ke semua kantor, padahal data hanya dari empat cabang. C tidak bisa disimpulkan karena jumlah petugas memang tidak diubah. D membahas kesukaan warga yang tidak ada datanya.\n'
 'Cara cepat: pada penalaran induktif, pilih kesimpulan yang sesuai cakupan data dan memakai kata berhati-hati seperti kemungkinan besar.'))

SOAL.append(soal('TIU', 'Verbal', 'Penalaran induktif', 'sedang',
 'Kota P dan kota Q memiliki jumlah penduduk, kepadatan lalu lintas, dan pola perjalanan warga yang hampir sama. Setelah kota P membangun jalur sepeda terpisah dari jalur kendaraan bermotor, jumlah kecelakaan pesepeda di kota P turun hampir setengahnya dalam dua tahun.\n\nJika kota Q membangun jalur sepeda serupa, kesimpulan yang paling tepat adalah ...',
 ['Kecelakaan pesepeda di kota Q pasti turun tepat setengahnya',
  'Kecelakaan pesepeda di kota Q kemungkinan juga berkurang',
  'Kecelakaan kendaraan bermotor di kota Q pasti ikut berkurang',
  'Warga kota Q akan lebih banyak bersepeda daripada warga kota P',
  'Jalur sepeda tidak berpengaruh di kota Q karena kotanya berbeda'],
 'B',
 'Ini penalaran analogi: karena P dan Q mirip pada hal-hal yang relevan, hasil di P kemungkinan juga terjadi di Q. Kesimpulan yang tepat tetap berhati-hati, yaitu kecelakaan pesepeda kemungkinan berkurang. Jawabannya B.\n'
 'A terlalu pasti dan terlalu rinci. C membahas kecelakaan kendaraan bermotor yang tidak ada datanya. D membandingkan jumlah pesepeda yang juga tidak ada datanya. E bertentangan dengan kemiripan kedua kota yang sudah disebutkan.\n'
 'Kata kunci analogi: kesimpulan berlaku sejauh kedua hal mirip pada faktor yang relevan.'))

# Metode kesamaan dan perbedaan: hanya pupuk X yang konsisten dengan tanaman layu.
petak = [
    ('1', {'air': 'banyak', 'pupuk X': 'ya', 'naungan': 'ya'}, 'layu'),
    ('2', {'air': 'sedikit', 'pupuk X': 'ya', 'naungan': 'tidak'}, 'layu'),
    ('3', {'air': 'banyak', 'pupuk X': 'tidak', 'naungan': 'ya'}, 'sehat'),
    ('4', {'air': 'sedikit', 'pupuk X': 'tidak', 'naungan': 'tidak'}, 'sehat'),
]
cocok = [f for f in ['air', 'pupuk X', 'naungan']
         if len({p[1][f] for p in petak if p[2] == 'layu'}) == 1
         and not any(p[1][f] == petak[0][1][f] for p in petak if p[2] == 'sehat')]
assert cocok == ['pupuk X'], cocok
SOAL.append(soal('TIU', 'Verbal', 'Penalaran induktif', 'sedang',
 'Seorang penyuluh mengamati empat petak tanaman cabai:\n'
 '- Petak 1: disiram banyak, diberi pupuk X, diberi naungan. Hasil: layu.\n'
 '- Petak 2: disiram sedikit, diberi pupuk X, tanpa naungan. Hasil: layu.\n'
 '- Petak 3: disiram banyak, tanpa pupuk X, diberi naungan. Hasil: sehat.\n'
 '- Petak 4: disiram sedikit, tanpa pupuk X, tanpa naungan. Hasil: sehat.\n\n'
 'Dugaan penyebab tanaman layu yang paling didukung data adalah ...',
 ['Jumlah air siraman', 'Pemberian naungan', 'Pemberian pupuk X',
  'Kombinasi air banyak dan naungan', 'Tidak ada faktor yang dapat diduga'],
 'C',
 'Bandingkan petak yang layu (1 dan 2) dengan yang sehat (3 dan 4). Satu-satunya faktor yang selalu ada pada petak layu dan selalu tidak ada pada petak sehat adalah pupuk X. Jawabannya C.\n'
 'Air banyak dan air sedikit sama-sama muncul pada petak layu maupun sehat, begitu juga naungan, jadi keduanya bukan penyebab. Kombinasi air banyak dan naungan pada D juga muncul di petak 3 yang sehat.\n'
 'Cara cepat: cari faktor yang hadir di semua kasus dengan hasil tertentu dan tidak hadir di semua kasus sebaliknya.'))

SOAL.append(soal('TIU', 'Verbal', 'Penalaran induktif', 'sedang',
 'Sebuah survei menanyai 20 pegawai bagian keuangan di kantor pusat. Hasilnya, 17 orang lebih suka bekerja dari kantor pada pagi hari, dan 3 orang lebih suka bekerja dari rumah.\n\nKesimpulan yang PALING TIDAK didukung oleh data tersebut adalah ...',
 ['Sebagian besar responden lebih suka bekerja dari kantor pada pagi hari',
  'Ada responden yang lebih suka bekerja dari rumah',
  'Mayoritas pegawai di seluruh instansi lebih suka bekerja dari kantor',
  'Kurang dari seperlima responden memilih bekerja dari rumah',
  'Pilihan bekerja dari kantor lebih banyak dipilih responden bagian keuangan'],
 'C',
 'Survei hanya melibatkan 20 pegawai bagian keuangan di kantor pusat. Menyimpulkan kesukaan seluruh pegawai di seluruh instansi adalah generalisasi yang terlalu luas. Jawabannya C.\n'
 'A, B, dan E langsung sesuai data. D juga benar karena 3 dari 20 sama dengan 15 persen, kurang dari seperlima (20 persen).\n'
 'Cara cepat: kesimpulan yang tidak didukung biasanya memperluas sampel kecil ke populasi yang jauh lebih besar.'))

# Hari dengan antrean panjang: cari faktor yang konsisten.
hari = [
    ('Senin',  {'hujan': 'ya',    'loket': 2, 'sistem gangguan': 'ya'},    'panjang'),
    ('Selasa', {'hujan': 'tidak', 'loket': 3, 'sistem gangguan': 'tidak'}, 'normal'),
    ('Rabu',   {'hujan': 'tidak', 'loket': 2, 'sistem gangguan': 'ya'},    'panjang'),
    ('Kamis',  {'hujan': 'ya',    'loket': 3, 'sistem gangguan': 'tidak'}, 'normal'),
    ('Jumat',  {'hujan': 'tidak', 'loket': 3, 'sistem gangguan': 'ya'},    'panjang'),
]
pj = [h for h in hari if h[2] == 'panjang']
nm = [h for h in hari if h[2] == 'normal']
konsisten = [f for f in ['hujan', 'loket', 'sistem gangguan']
             if len({h[1][f] for h in pj}) == 1 and all(h[1][f] != pj[0][1][f] for h in nm)]
assert konsisten == ['sistem gangguan'], konsisten
SOAL.append(soal('TIU', 'Verbal', 'Penalaran induktif', 'sulit',
 'Catatan sebuah kantor layanan selama satu minggu:\n'
 '- Senin: hujan, 2 loket buka, sistem antrean mengalami gangguan. Antrean panjang.\n'
 '- Selasa: tidak hujan, 3 loket buka, sistem normal. Antrean normal.\n'
 '- Rabu: tidak hujan, 2 loket buka, sistem mengalami gangguan. Antrean panjang.\n'
 '- Kamis: hujan, 3 loket buka, sistem normal. Antrean normal.\n'
 '- Jumat: tidak hujan, 3 loket buka, sistem mengalami gangguan. Antrean panjang.\n\n'
 'Berdasarkan catatan tersebut, faktor yang paling mungkin menyebabkan antrean panjang adalah ...',
 ['Hujan', 'Jumlah loket yang buka hanya 2', 'Gangguan sistem antrean',
  'Gabungan hujan dan jumlah loket', 'Hari kerja di awal minggu'],
 'C',
 'Antrean panjang terjadi pada Senin, Rabu, dan Jumat. Ketiganya sama-sama mengalami gangguan sistem, sedangkan Selasa dan Kamis yang antreannya normal tidak mengalami gangguan. Jawabannya C.\n'
 'Hujan terjadi pada Senin (panjang) dan Kamis (normal), jadi tidak konsisten. Jumat antreannya panjang meski 3 loket buka, jadi jumlah loket juga tidak konsisten. Gabungan hujan dan loket hanya terjadi pada Senin. Jumat dan Rabu bukan awal minggu.\n'
 'Cara cepat: periksa setiap faktor terhadap semua hari, lalu coret faktor yang muncul juga pada hari dengan hasil normal.'))
