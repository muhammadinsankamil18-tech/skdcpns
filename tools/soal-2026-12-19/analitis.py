"""Soal TIU Analitis. Setiap teka-teki dicek dengan mencoba semua kemungkinan susunan."""
from itertools import permutations, product
from umum import soal


def solusi(nama, posisi, syarat):
    out = []
    for p in permutations(posisi):
        s = dict(zip(nama, p))
        if all(f(s) for f in syarat):
            out.append(s)
    return out


def cek_opsi(sols, opsi_fn, label):
    """opsi_fn: 5 fungsi pernyataan. Tepat satu yang benar di semua solusi."""
    assert sols, label + ': tidak ada solusi'
    benar = [i for i, f in enumerate(opsi_fn) if all(f(s) for s in sols)]
    assert len(benar) == 1, f'{label}: {benar} dari {len(sols)} solusi'
    return 'ABCDE'[benar[0]]


def cek_nilai(sols, f, opsi, label):
    assert sols, label
    jaw = {f(s) for s in sols}
    assert len(jaw) == 1, f'{label}: {jaw}'
    v = jaw.pop()
    assert opsi.count(v) == 1, label
    return 'ABCDE'[opsi.index(v)]


SOAL = []

# 1 (mudah): presentasi Senin-Jumat
HARI = ['Senin', 'Selasa', 'Rabu', 'Kamis', 'Jumat']
nm = ['Ani', 'Budi', 'Citra', 'Dedi', 'Eka']
sol = solusi(nm, range(5), [
    lambda s: s['Dedi'] == 2,
    lambda s: s['Eka'] == s['Citra'] + 1,
    lambda s: s['Budi'] < s['Citra'],
    lambda s: s['Ani'] not in (0, 4),
])
opsi = ['Ani', 'Budi', 'Citra', 'Dedi', 'Eka']
j = cek_nilai(sol, lambda s: [k for k, v in s.items() if v == 0][0], opsi, 'presentasi')
assert len(sol) == 1
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'mudah',
 'Lima pegawai, yaitu Ani, Budi, Citra, Dedi, dan Eka, masing-masing mendapat giliran presentasi satu kali dari Senin sampai Jumat, satu orang setiap hari.\n'
 '• Dedi presentasi pada hari Rabu.\n• Eka presentasi tepat sehari setelah Citra.\n• Budi presentasi lebih awal daripada Citra.\n• Ani tidak presentasi pada hari Senin maupun Jumat.\n'
 'Siapakah yang presentasi pada hari Senin?',
 opsi, j,
 'Ani tidak boleh Senin atau Jumat, dan Rabu milik Dedi, sehingga Ani hanya bisa Selasa atau Kamis.\n'
 'Citra dan Eka harus berurutan tanpa melewati Rabu, jadi pasangannya Senin–Selasa atau Kamis–Jumat. Citra tidak mungkin Senin karena Budi harus lebih awal daripada Citra. Maka Citra Kamis dan Eka Jumat.\n'
 f'Sisa hari Senin dan Selasa untuk Ani dan Budi. Ani tidak boleh Senin, sehingga Ani Selasa dan Budi Senin. Jawabannya {j}.\n'
 'Cara cepat: tempatkan dulu yang pasti (Dedi), lalu pasangan yang harus berurutan, baru sisanya.'))

# 2 (sedang): peringkat nilai
nm = ['Fajar', 'Gita', 'Hana', 'Indra', 'Joko']
sol = solusi(nm, range(1, 6), [  # 1 = tertinggi
    lambda s: s['Indra'] < s['Fajar'],
    lambda s: s['Fajar'] < s['Gita'],
    lambda s: s['Gita'] < s['Hana'],
    lambda s: s['Fajar'] < s['Joko'] < s['Gita'],
])
opsi = ['Fajar', 'Gita', 'Hana', 'Indra', 'Joko']
j = cek_nilai(sol, lambda s: [k for k, v in s.items() if v == 3][0], opsi, 'peringkat')
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'sedang',
 'Lima peserta pelatihan memperoleh nilai yang berbeda-beda.\n'
 '• Nilai Indra lebih tinggi daripada Fajar.\n• Nilai Fajar lebih tinggi daripada Gita.\n• Nilai Hana paling rendah dibanding Gita.\n• Nilai Joko lebih rendah daripada Fajar tetapi lebih tinggi daripada Gita.\n'
 'Siapakah yang memperoleh nilai tertinggi ketiga?',
 opsi, j,
 'Susun dari yang tertinggi. Indra lebih tinggi daripada Fajar, dan Fajar lebih tinggi daripada Gita. Joko berada di antara Fajar dan Gita. Hana lebih rendah daripada Gita.\n'
 f'Urutan lengkapnya: Indra, Fajar, Joko, Gita, Hana. Peringkat ketiga adalah Joko. Jawabannya {j}.\n'
 'Cara cepat: tulis nama dalam satu garis dari tinggi ke rendah, lalu sisipkan setiap informasi "di antara" ke posisinya.'))

# 3 (sedang): kursi melingkar? -> deret kursi berjajar 1..6, pernyataan pasti benar
nm = ['Kiki', 'Lala', 'Mira', 'Nina', 'Opi', 'Putri']
sb = lambda s, a, b: abs(s[a] - s[b]) == 1
sol = solusi(nm, range(1, 7), [
    lambda s: s['Kiki'] in (1, 6),
    lambda s: sb(s, 'Lala', 'Mira'),
    lambda s: not sb(s, 'Nina', 'Opi'),
    lambda s: s['Putri'] == 3,
    lambda s: s['Opi'] > s['Putri'],
    lambda s: s['Kiki'] < s['Nina'],
])
peny = [
    lambda s: s['Opi'] == 6,
    lambda s: s['Nina'] == 2,
    lambda s: s['Lala'] == 4,
    lambda s: sb(s, 'Mira', 'Putri'),
    lambda s: s['Kiki'] == 6,
]
opsi = ['Opi duduk di kursi nomor 6', 'Nina duduk di kursi nomor 2', 'Lala duduk di kursi nomor 4',
        'Mira duduk bersebelahan dengan Putri', 'Kiki duduk di kursi nomor 6']
j = cek_opsi(sol, peny, 'kursi')
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'sedang',
 'Enam orang, yaitu Kiki, Lala, Mira, Nina, Opi, dan Putri, duduk berjajar di kursi nomor 1 sampai 6 dari kiri ke kanan.\n'
 '• Kiki duduk di salah satu ujung.\n• Lala dan Mira duduk bersebelahan.\n• Nina dan Opi tidak duduk bersebelahan.\n• Putri duduk di kursi nomor 3.\n'
 '• Opi duduk di sebelah kanan Putri (nomor kursinya lebih besar).\n• Kiki duduk di sebelah kiri Nina (nomor kursinya lebih kecil).\n'
 'Pernyataan berikut yang pasti benar adalah ...',
 opsi, j,
 'Kiki harus di ujung dan di kiri Nina. Kalau Kiki di kursi 6, tidak ada kursi di kanannya, jadi Kiki pasti di kursi 1.\n'
 'Kursi yang tersisa adalah 2, 4, 5, dan 6 untuk Lala, Mira, Nina, dan Opi. Lala dan Mira harus bersebelahan, padahal kursi 2 diapit kursi 1 dan 3 yang sudah terisi. Jadi Lala dan Mira menempati 4–5 atau 5–6.\n'
 'Opi harus di kanan Putri, yaitu kursi 4, 5, atau 6. Satu-satunya orang yang bisa menempati kursi 2 adalah Nina, dan Nina di kursi 2 memang tidak bersebelahan dengan Opi.\n'
 f'Jadi Nina pasti di kursi 2. Jawabannya {j}.\n'
 'A dan C belum pasti karena Opi bisa di kursi 4 atau 6. D hanya benar jika Mira di kursi 4. E tidak mungkin.\n'
 'Cara cepat: cari kursi yang hanya bisa diisi satu orang, biasanya kursi yang terjepit di antara kursi yang sudah terisi.'))

# 4 (sulit): pembagian tim
nm = ['Rina', 'Sari', 'Tono', 'Umar', 'Vina', 'Wawan']
def tim_sol():
    out = []
    for p in permutations(range(6)):
        t = {n: p[i] // 2 for i, n in enumerate(nm)}  # 0=Merah,1=Hijau,2=Biru
        out.append(t)
    uniq = {tuple(sorted(t.items())): t for t in out}
    return list(uniq.values())
semua = tim_sol()
syarat = [
    lambda t: t['Rina'] != t['Sari'],
    lambda t: t['Tono'] == t['Umar'] or t['Tono'] == 0,
    lambda t: t['Vina'] != 0,
    lambda t: t['Wawan'] == 1,
    lambda t: t['Sari'] != 2,
]
sol = [t for t in semua if all(f(t) for f in syarat)]
cond = [t for t in sol if t['Rina'] == 0]
pas = lambda t: [n for n in nm if n != 'Vina' and t[n] == t['Vina']][0]
opsi = ['Rina', 'Sari', 'Tono', 'Umar', 'Wawan']
j = cek_nilai(cond, pas, opsi, 'tim')
SOAL.append(soal('TIU', 'Verbal', 'Analitis', 'sulit',
 'Enam pegawai, yaitu Rina, Sari, Tono, Umar, Vina, dan Wawan, dibagi ke dalam tiga tim (Merah, Hijau, dan Biru). Setiap tim berisi tepat dua orang.\n'
 '• Rina dan Sari tidak berada dalam tim yang sama.\n• Tono satu tim dengan Umar, kecuali Tono berada di tim Merah.\n• Vina tidak berada di tim Merah.\n• Wawan berada di tim Hijau.\n• Sari tidak berada di tim Biru.\n'
 'Jika Rina berada di tim Merah, siapakah rekan satu tim Vina?',
 opsi, j,
 'Wawan pasti di tim Hijau. Rina di tim Merah, jadi Sari tidak boleh di Merah. Sari juga tidak boleh di Biru, sehingga Sari di tim Hijau bersama Wawan. Tim Hijau penuh.\n'
 'Sisa tiga orang (Tono, Umar, Vina) mengisi satu tempat di Merah dan dua tempat di Biru. Vina tidak boleh di Merah, jadi Vina di Biru.\n'
 'Siapa yang menemani Rina di Merah? Kalau Umar, maka Tono di Biru tanpa Umar, dan itu melanggar syarat karena Tono hanya boleh berpisah dari Umar jika Tono di Merah. Jadi Tono di Merah dan Umar di Biru bersama Vina.\n'
 f'Rekan satu tim Vina adalah Umar. Jawabannya {j}.\n'
 'Cara cepat: syarat "kecuali" seperti pada Tono paling mudah diuji dengan mencoba dua kemungkinan, lalu buang yang melanggar.'))
