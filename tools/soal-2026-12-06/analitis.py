"""Soal TIU Analitis. Setiap teka-teki dicek dengan mencoba semua kemungkinan susunan."""
from itertools import permutations
from umum import soal


def solusi(nama, posisi, syarat):
    out = []
    for p in permutations(posisi):
        s = dict(zip(nama, p))
        if all(f(s) for f in syarat):
            out.append(s)
    return out


def cek_tanya(sols, f, label):
    jaw = {f(s) for s in sols}
    assert len(sols) > 0, label + ': tidak ada solusi'
    assert len(jaw) == 1, f'{label}: jawaban tidak tunggal {jaw}'
    return jaw.pop()


def cek_pasti(sols, pernyataan, label):
    """pernyataan: 5 fungsi. Tepat satu yang benar di SEMUA solusi."""
    benar = [i for i, f in enumerate(pernyataan) if all(f(s) for s in sols)]
    assert len(benar) == 1, f'{label}: pernyataan pasti benar = {benar}'
    return 'ABCDE'[benar[0]]


SOAL = []

# 1. Jadwal rapat Senin-Jumat (mudah)
HARI = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat']
nm = ['Anggaran', 'Bina', 'Cipta', 'Data', 'Evaluasi']
sol = solusi(nm, range(5), [
    lambda s: s['Anggaran'] == 2,
    lambda s: s['Data'] + 1 == s['Evaluasi'],
    lambda s: s['Bina'] != 0,
    lambda s: s['Cipta'] > s['Evaluasi'],
])
senin = cek_tanya(sols=sol, f=lambda s: [k for k, v in s.items() if v == 0][0], label='rapat')
opsi = ['Anggaran', 'Bina', 'Cipta', 'Data', 'Evaluasi']
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'mudah',
 'Lima rapat, yaitu Anggaran, Bina, Cipta, Data, dan Evaluasi, dijadwalkan dari Senin sampai Jumat, satu rapat per hari. Diketahui:\n'
 '1. Rapat Anggaran dijadwalkan hari Rabu.\n'
 '2. Rapat Data dijadwalkan tepat sehari sebelum rapat Evaluasi.\n'
 '3. Rapat Bina tidak dijadwalkan hari Senin.\n'
 '4. Rapat Cipta dijadwalkan setelah rapat Evaluasi.\n\n'
 'Rapat yang dijadwalkan hari Senin adalah ...',
 opsi, 'ABCDE'[opsi.index(senin)],
 'Hari yang tersisa setelah Anggaran di Rabu adalah Senin, Selasa, Kamis, dan Jumat. Data dan Evaluasi harus berurutan, jadi pilihannya Senin–Selasa atau Kamis–Jumat. Kalau Kamis–Jumat, Cipta tidak punya hari setelah Evaluasi. Jadi Data hari Senin dan Evaluasi hari Selasa.\n'
 'Cipta dan Bina mengisi Kamis dan Jumat. Rapat hari Senin adalah Data.\n'
 'Cara cepat: tempatkan dulu pasangan yang harus berurutan, lalu uji kemungkinan yang tersisa.'))

# 2. Lantai gedung (sedang) - pernyataan pasti benar
nm = ['Keuangan', 'Hukum', 'Umum', 'Pengadaan', 'SDM']
syarat = [
    lambda s: s['Umum'] == 1,                       # lantai 1
    lambda s: s['Hukum'] > s['Keuangan'],
    lambda s: abs(s['SDM'] - s['Hukum']) == 1,
    lambda s: s['Pengadaan'] != 5,
    lambda s: s['Keuangan'] > s['Pengadaan'],
]
sol = solusi(nm, range(1, 6), syarat)
pern = [
    lambda s: s['Hukum'] == 5,
    lambda s: s['Pengadaan'] == 2,
    lambda s: s['SDM'] == 5,
    lambda s: s['Keuangan'] == 4,
    lambda s: s['SDM'] < s['Keuangan'],
]
kunci = cek_pasti(sol, pern, 'lantai')
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'sedang',
 'Sebuah gedung kantor memiliki lima lantai, dari lantai 1 (paling bawah) sampai lantai 5. Unit Keuangan, Hukum, Umum, Pengadaan, dan SDM masing-masing menempati satu lantai. Diketahui:\n'
 '1. Unit Umum berada di lantai 1.\n'
 '2. Unit Hukum berada di atas unit Keuangan.\n'
 '3. Unit SDM berada tepat di atas atau tepat di bawah unit Hukum.\n'
 '4. Unit Pengadaan tidak berada di lantai 5.\n'
 '5. Unit Keuangan berada di atas unit Pengadaan.\n\n'
 'Pernyataan berikut yang PASTI benar adalah ...',
 ['Unit Hukum berada di lantai 5', 'Unit Pengadaan berada di lantai 2', 'Unit SDM berada di lantai 5',
  'Unit Keuangan berada di lantai 4', 'Unit SDM berada di bawah unit Keuangan'],
 kunci,
 'Umum di lantai 1, jadi lantai 2–5 diisi Pengadaan, Keuangan, Hukum, dan SDM. Dari syarat 2 dan 5, urutannya Pengadaan di bawah Keuangan, dan Keuangan di bawah Hukum. SDM harus bersebelahan dengan Hukum.\n'
 'Dengan empat lantai tersisa, Pengadaan pasti di lantai 2 dan Keuangan di lantai 3. Hukum dan SDM menempati lantai 4 dan 5 dalam urutan mana pun, karena keduanya tetap bersebelahan. Jadi yang pasti benar hanya B.\n'
 'A, C, dan D hanya mungkin benar. E selalu salah karena SDM selalu di atas Keuangan.\n'
 'Cara cepat: rangkai syarat "di atas" menjadi satu urutan (Pengadaan < Keuangan < Hukum), lalu cocokkan dengan jumlah lantai yang tersisa.'))

# 3. Pembagian tim (sedang)
# Enam pegawai dibagi ke tim Dokumen, Lapangan, Analisis, masing-masing 2 orang.
from itertools import product
orang = ['Fani', 'Gilang', 'Hesti', 'Iwan', 'Juli', 'Kiki']
tim = ['Dokumen', 'Lapangan', 'Analisis']
sols = []
for t in product(tim, repeat=6):
    s = dict(zip(orang, t))
    if any(list(t).count(x) != 2 for x in tim):
        continue
    if s['Fani'] == s['Gilang']:
        continue                                    # Fani dan Gilang tidak satu tim
    if s['Hesti'] != 'Lapangan':
        continue                                    # Hesti di tim Lapangan
    if s['Iwan'] != s['Juli']:
        continue                                    # Iwan satu tim dengan Juli
    if s['Kiki'] == 'Analisis':
        continue                                    # Kiki tidak di tim Analisis
    if s['Gilang'] == 'Lapangan':
        continue                                    # Gilang tidak di tim Lapangan
    sols.append(s)
pern = [
    lambda s: s['Iwan'] == 'Analisis',
    lambda s: s['Kiki'] == 'Lapangan',
    lambda s: s['Fani'] == 'Dokumen',
    lambda s: s['Gilang'] == 'Analisis',
    lambda s: s['Juli'] == 'Dokumen',
]
benar = [i for i, f in enumerate(pern) if all(f(s) for s in sols)]
assert sols, 'tim: tanpa solusi'
# Hitung jawaban: siapa rekan Hesti
rekan = {[o for o in orang if s[o] == 'Lapangan' and o != 'Hesti'][0] for s in sols}
assert len(rekan) == 1, rekan
rekan_hesti = rekan.pop()
opsi = ['Fani', 'Gilang', 'Iwan', 'Juli', 'Kiki']
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'sedang',
 'Enam pegawai, yaitu Fani, Gilang, Hesti, Iwan, Juli, dan Kiki, dibagi ke dalam tim Dokumen, tim Lapangan, dan tim Analisis. Setiap tim beranggotakan tepat dua orang. Diketahui:\n'
 '1. Hesti berada di tim Lapangan.\n'
 '2. Iwan satu tim dengan Juli.\n'
 '3. Fani dan Gilang tidak berada di tim yang sama.\n'
 '4. Kiki tidak berada di tim Analisis.\n'
 '5. Gilang tidak berada di tim Lapangan.\n\n'
 'Siapakah rekan Hesti di tim Lapangan?',
 opsi, 'ABCDE'[opsi.index(rekan_hesti)],
 'Iwan dan Juli harus satu tim, padahal tim Lapangan hanya menyisakan satu tempat. Jadi Iwan dan Juli mengisi tim Dokumen atau tim Analisis secara penuh.\n'
 'Tersisa Fani, Gilang, dan Kiki untuk satu tempat di Lapangan dan dua tempat di tim yang lain. Gilang tidak boleh di Lapangan. Fani dan Gilang tidak boleh satu tim, sehingga Fani juga tidak bisa menemani Gilang di tim sisa. Jadi Fani yang masuk Lapangan, sedangkan Gilang dan Kiki mengisi tim sisa.\n'
 'Karena Kiki tidak boleh di Analisis, tim sisa itu adalah Dokumen, dan Iwan–Juli berada di Analisis. Rekan Hesti adalah Fani.\n'
 'Cara cepat: tempatkan dulu pasangan yang wajib bersama, karena pasangan seperti itu langsung menghabiskan satu tim.'))

# 4. Peringkat nilai (sulit)
nm = ['Lina', 'Mira', 'Nadia', 'Oki', 'Putra']
syarat = [
    lambda s: s['Mira'] < s['Lina'],               # angka kecil = peringkat lebih tinggi
    lambda s: s['Nadia'] > s['Oki'],
    lambda s: s['Oki'] > s['Lina'],
    lambda s: s['Putra'] != 1 and s['Putra'] != 5,
    lambda s: s['Putra'] > s['Oki'],
]
sol = solusi(nm, range(1, 6), syarat)
ketiga = cek_tanya(sol, lambda s: [k for k, v in s.items() if v == 3][0], 'peringkat')
opsi = ['Lina', 'Mira', 'Nadia', 'Oki', 'Putra']
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'sulit',
 'Lima peserta pelatihan, yaitu Lina, Mira, Nadia, Oki, dan Putra, memperoleh peringkat 1 sampai 5 tanpa ada peringkat yang sama (peringkat 1 adalah nilai tertinggi). Diketahui:\n'
 '1. Nilai Mira lebih tinggi daripada nilai Lina.\n'
 '2. Nilai Oki lebih tinggi daripada nilai Nadia.\n'
 '3. Nilai Lina lebih tinggi daripada nilai Oki.\n'
 '4. Putra tidak berada di peringkat pertama maupun terakhir.\n'
 '5. Nilai Putra lebih rendah daripada nilai Oki.\n\n'
 'Siapakah yang berada di peringkat ketiga?',
 opsi, 'ABCDE'[opsi.index(ketiga)],
 'Syarat 1 sampai 3 membentuk urutan Mira, Lina, Oki, lalu Nadia (dari nilai tertinggi). Syarat 5 menempatkan Putra di bawah Oki, sehingga Putra berada di antara Oki dan Nadia atau di bawah Nadia.\n'
 'Putra tidak boleh di peringkat terakhir, jadi urutannya Mira, Lina, Oki, Putra, Nadia. Peringkat ketiga adalah Oki.\n'
 'Cara cepat: gabungkan semua syarat "lebih tinggi" menjadi satu rantai, lalu sisipkan orang yang tersisa sesuai syarat posisinya.'))

# 5. Duduk melingkar (sulit)
nm = ['Ali', 'Bayu', 'Citra', 'Dewi', 'Eko', 'Fitri']
def sebelah(a, b):
    return (a - b) % 6 in (1, 5)
syarat = [
    lambda s: s['Ali'] == 0,                        # patokan rotasi
    lambda s: (s['Dewi'] - s['Ali']) % 6 == 3,      # Dewi berhadapan dengan Ali
    lambda s: sebelah(s['Bayu'], s['Ali']),
    lambda s: not sebelah(s['Citra'], s['Dewi']),
    lambda s: sebelah(s['Eko'], s['Dewi']),
    lambda s: sebelah(s['Fitri'], s['Bayu']),
]
sol = solusi(nm, range(6), syarat)
hadap_bayu = cek_tanya(sol, lambda s: [k for k, v in s.items() if v == (s['Bayu'] + 3) % 6][0], 'melingkar')
opsi = ['Ali', 'Citra', 'Dewi', 'Eko', 'Fitri']
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'sulit',
 'Enam pegawai, yaitu Ali, Bayu, Citra, Dewi, Eko, dan Fitri, duduk mengelilingi meja bundar berkursi enam dengan jarak yang sama. Diketahui:\n'
 '1. Dewi duduk berhadapan dengan Ali.\n'
 '2. Bayu duduk bersebelahan dengan Ali.\n'
 '3. Citra tidak duduk bersebelahan dengan Dewi.\n'
 '4. Eko duduk bersebelahan dengan Dewi.\n'
 '5. Fitri duduk bersebelahan dengan Bayu.\n\n'
 'Siapakah yang duduk berhadapan dengan Bayu?',
 opsi, 'ABCDE'[opsi.index(hadap_bayu)],
 'Beri nomor kursi 1 sampai 6 searah jarum jam dengan Ali di kursi 1. Dewi berhadapan dengan Ali, jadi Dewi di kursi 4. Tetangga Ali adalah kursi 2 dan 6, sedangkan tetangga Dewi adalah kursi 3 dan 5.\n'
 'Citra tidak boleh di sebelah Dewi, jadi Citra di kursi 2 atau 6. Bayu juga di sebelah Ali, sehingga Bayu dan Citra mengisi kursi 2 dan 6. Eko dan Fitri mengisi kursi 3 dan 5.\n'
 'Misalkan Bayu di kursi 2. Fitri harus bersebelahan dengan Bayu, jadi Fitri di kursi 3 dan Eko di kursi 5. Kursi di seberang Bayu (kursi 2) adalah kursi 5, yaitu Eko. Jika Bayu di kursi 6, susunannya hanya tercermin dan hasilnya sama: yang berhadapan dengan Bayu tetap Eko.\n'
 'Cara cepat: pada meja bundar, tetapkan satu orang sebagai patokan, lalu isi posisi yang berhadapan dan bersebelahan lebih dulu.'))
