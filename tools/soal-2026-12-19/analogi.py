"""Soal TIU Verbal Analogi. Setiap soal punya satu hubungan yang dirumuskan dalam pembahasan."""
from umum import soal


def an(tingkat, teks, opsi, kunci, bahas):
    return soal('TIU', 'Verbal', 'Analogi', tingkat, teks, opsi, kunci, bahas)


SOAL = [
an('mudah', 'FOTOGRAFER : KAMERA = ... : ...',
 ['Penulis : Buku', 'Dokter : Stetoskop', 'Petani : Sawah', 'Guru : Murid', 'Pilot : Bandara'],
 'B',
 'Hubungannya: profesi dengan alat utama yang dipakai untuk bekerja. Fotografer bekerja dengan kamera, dan dokter memeriksa pasien dengan stetoskop. Jawabannya B.\n'
 'A memasangkan profesi dengan hasil kerjanya. C dan E memasangkan profesi dengan tempat kerjanya. D memasangkan profesi dengan orang yang dilayani.\n'
 'Cara cepat: buat kalimat "X bekerja menggunakan Y", lalu uji ke setiap pilihan.'),

an('mudah', 'HUJAN : BANJIR = ... : ...',
 ['Banjir : Hujan', 'Awan : Langit', 'Kemarau : Kekeringan', 'Payung : Hujan', 'Salju : Musim dingin'],
 'C',
 'Hubungannya sebab-akibat: hujan yang berlebihan menyebabkan banjir. Kemarau yang panjang menyebabkan kekeringan. Jawabannya C.\n'
 'A membalik urutan sebab dan akibat. B menunjukkan letak. D menunjukkan alat pelindung. E menunjukkan waktu terjadinya, bukan akibat.\n'
 'Cara cepat: perhatikan urutan. Kalau soal berbentuk sebab : akibat, pilihan yang urutannya terbalik pasti salah.'),

an('mudah', 'KOMPOR : DAPUR = ... : ...',
 ['Kapal : Nakhoda', 'Pintu : Kunci', 'Ranjang : Kamar tidur', 'Papan tulis : Kapur', 'Sendok : Garpu'],
 'C',
 'Hubungannya: benda dengan ruangan tempat benda itu lazim berada. Kompor ada di dapur, dan ranjang ada di kamar tidur. Jawabannya C.\n'
 'A memasangkan kendaraan dengan pengemudinya. B dan D memasangkan dua benda yang dipakai bersama. E memasangkan dua alat makan yang setara.\n'
 'Cara cepat: rumuskan "X biasanya ada di Y" dan cek pilihan satu per satu.'),

an('mudah', 'PANAS : DINGIN = ... : ...',
 ['Cepat : Laju', 'Tinggi : Rendah', 'Besar : Raksasa', 'Terang : Lampu', 'Manis : Gula'],
 'B',
 'Hubungannya antonim, yaitu dua kata yang maknanya berlawanan. Tinggi berlawanan dengan rendah. Jawabannya B.\n'
 'A berisi sinonim. C menunjukkan sifat dengan benda yang sangat memilikinya. D dan E memasangkan sifat dengan sumbernya.\n'
 'Cara cepat: kalau pasangan soal adalah lawan kata, cari satu-satunya pilihan yang juga lawan kata.'),

an('sedang', 'BENIH : POHON = ... : ...',
 ['Kayu : Meja', 'Susu : Keju', 'Telur : Ayam', 'Daun : Ranting', 'Air : Es'],
 'C',
 'Hubungannya: tahap awal makhluk hidup yang tumbuh menjadi bentuk dewasanya. Benih tumbuh menjadi pohon, dan telur menetas lalu tumbuh menjadi ayam. Jawabannya C.\n'
 'A dan B adalah jebakan: kayu menjadi meja dan susu menjadi keju karena diolah manusia, bukan tumbuh sendiri. D menunjukkan bagian tanaman. E adalah perubahan wujud benda mati.\n'
 'Cara cepat: bedakan "tumbuh menjadi" dengan "diolah menjadi". Keduanya sering dipasang berdampingan sebagai pengecoh.'),

an('sedang', 'SEMUT : SERANGGA = ... : ...',
 ['Kelelawar : Burung', 'Paus : Mamalia', 'Kuda : Delman', 'Ikan : Air', 'Elang : Terbang'],
 'B',
 'Hubungannya: hewan dengan kelompok klasifikasinya. Semut termasuk serangga, dan paus termasuk mamalia karena menyusui anaknya. Jawabannya B.\n'
 'A adalah jebakan: kelelawar bisa terbang tetapi termasuk mamalia, bukan burung. C menunjukkan kegunaan hewan. D menunjukkan habitat. E menunjukkan kemampuan.\n'
 'Cara cepat: untuk hubungan klasifikasi, pastikan pasangan pilihan benar secara ilmiah, bukan hanya mirip.'),

an('sedang', 'PENULIS : NASKAH = ... : ...',
 ['Penonton : Film', 'Tukang pos : Surat', 'Komponis : Lagu', 'Kurator : Lukisan', 'Penyanyi : Panggung'],
 'C',
 'Hubungannya: pencipta dengan karya yang ia ciptakan. Penulis menciptakan naskah, dan komponis menciptakan lagu. Jawabannya C.\n'
 'A memasangkan penikmat dengan karya. B memasangkan pengantar dengan barang yang diantar. D memasangkan perawat atau penata dengan karya orang lain. E memasangkan pelaku dengan tempat tampil.\n'
 'Cara cepat: tanyakan "siapa yang membuat?". Hanya pilihan yang subjeknya menciptakan objeknya yang cocok.'),

an('sedang', 'HALAMAN : BUKU = ... : ...',
 ['Kertas : Pensil', 'Anak tangga : Tangga', 'Atap : Hujan', 'Lemari : Baju', 'Sapu : Lantai'],
 'B',
 'Hubungannya: bagian yang berulang dengan keseluruhan yang tersusun darinya. Buku tersusun dari halaman-halaman, dan tangga tersusun dari anak-anak tangga. Jawabannya B.\n'
 'A memasangkan media dengan alat tulis. C memasangkan pelindung dengan hal yang ditangkalnya. D memasangkan wadah dengan isinya, kebalikan dari bagian dan keseluruhan. E memasangkan alat dengan sasarannya.\n'
 'Cara cepat: rumuskan "Y tersusun dari banyak X". Lemari tidak tersusun dari baju, jadi D gugur.'),

an('sulit', 'HANGAT : PANAS = ... : ...',
 ['Lari : Jalan', 'Lapar : Kenyang', 'Sejuk : Dingin', 'Gelap : Malam', 'Basah : Kering'],
 'C',
 'Hubungannya: tingkat yang lebih rendah dengan tingkat yang lebih tinggi dari sifat yang sama. Hangat adalah panas tingkat ringan. Sejuk adalah dingin tingkat ringan. Jawabannya C.\n'
 'A adalah jebakan: lari dan jalan memang bertingkat, tetapi urutannya terbalik (yang lebih tinggi disebut lebih dulu). B dan E adalah antonim. D menunjukkan sifat dengan waktu yang memilikinya.\n'
 'Cara cepat: pada analogi tingkatan, cek dua hal sekaligus, yaitu sifatnya sama dan arah urutannya sama.'),

an('sulit', 'MERDU : SUARA = ... : ...',
 ['Harum : Bunga', 'Indah : Pemandangan', 'Lezat : Rasa', 'Tajam : Pisau', 'Cepat : Mobil'],
 'C',
 'Hubungannya: sifat baik dengan indra atau aspek yang dinilainya. Merdu adalah penilaian baik untuk suara, dan lezat adalah penilaian baik untuk rasa. Keduanya berpasangan dengan aspek, bukan dengan benda. Jawabannya C.\n'
 'A, B, D, dan E memasangkan sifat dengan benda yang memiliki sifat itu (bunga, pemandangan, pisau, mobil), bukan dengan aspek yang dinilai. Kalau soalnya MERDU : BURUNG, A atau B baru masuk akal.\n'
 'Cara cepat: tentukan dulu apakah kata kedua berupa benda atau aspek. Pilihan yang jenis katanya tidak sama dengan soal bisa langsung dicoret.'),
]
