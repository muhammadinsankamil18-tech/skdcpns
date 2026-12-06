"""Soal TIU figural (serial, analogi, matriks). Gambar dibuat dari atribut, jawaban dihitung dari aturan."""
import math
import random
from umum import soal

SW = 'fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
HITAM = 'fill="currentColor" stroke="none"'


def f(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def poly(pts):
    return ' '.join(f'{f(x)},{f(y)}' for x, y in pts)


def ngon(n, cx=50, cy=50, r=28, rot=-90):
    return [(cx + r * math.cos(math.radians(rot + 360 * i / n)), cy + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)]


BENTUK = {'segitiga': 3, 'persegi': 4, 'segilima': 5, 'segienam': 6}


def gambar_bentuk(nama, isi='putih', cx=50, cy=50, r=28):
    """isi: putih (garis), hitam (penuh), titik (garis + titik tengah)."""
    gaya = HITAM if isi == 'hitam' else ''
    if nama == 'lingkaran':
        el = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" {gaya}/>'
    else:
        n = BENTUK[nama]
        rot = -90 if n != 4 else -45
        rr = r * (1.15 if n == 4 else 1.08 if n == 3 else 1)
        el = f'<polygon points="{poly(ngon(n, cx, cy, rr, rot))}" {gaya}/>'
    if isi == 'titik':
        el += f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r * 0.22)}" {HITAM}/>'
    return el


def panah(sudut, isi='hitam'):
    """Panah menghadap ke atas pada sudut 0, berputar searah jarum jam."""
    pts = [(50, 16), (74, 44), (59, 44), (59, 84), (41, 84), (41, 44), (26, 44)]
    gaya = HITAM if isi == 'hitam' else ''
    return f'<polygon points="{poly(pts)}" {gaya} transform="rotate({sudut % 360} 50 50)"/>'


SUDUT = {0: 'atas', 45: 'kanan atas', 90: 'kanan', 135: 'kanan bawah', 180: 'bawah', 225: 'kiri bawah', 270: 'kiri', 315: 'kiri atas'}
POJOK = {'kiri atas': (22, 22), 'kanan atas': (78, 22), 'kanan bawah': (78, 78), 'kiri bawah': (22, 78)}
GARIS = {'datar': ((14, 50), (86, 50)), 'tegak': ((50, 14), (50, 86)),
         'miring kanan': ((16, 84), (84, 16)), 'miring kiri': ((16, 16), (84, 84))}


def titik_titik(n, isi='hitam', bentuk='lingkaran', r=9):
    letak = {1: [(50, 50)], 2: [(34, 50), (66, 50)], 3: [(50, 32), (34, 64), (66, 64)],
             4: [(34, 34), (66, 34), (34, 66), (66, 66)], 5: [(30, 30), (70, 30), (50, 50), (30, 70), (70, 70)],
             6: [(30, 30), (50, 30), (70, 30), (30, 70), (50, 70), (70, 70)]}[n]
    return ''.join(gambar_bentuk(bentuk, isi, x, y, r) for x, y in letak)


def kisi(isi):
    """Kisi 3x3 kecil; isi = himpunan nomor kotak (0..8, urutan baca) yang dihitamkan."""
    out = ''
    for i in range(9):
        x, y = 20 + (i % 3) * 21, 20 + (i // 3) * 21
        gaya = HITAM if i in isi else ''
        out += f'<rect x="{x}" y="{y}" width="18" height="18" rx="2" {gaya}/>'
    return out


def garis(himp):
    return ''.join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' for k in sorted(himp) for a, b in [GARIS[k]])


def kotak(isi, tanya=False):
    if tanya:
        return ('<rect x="1.5" y="1.5" width="97" height="97" rx="6" stroke-dasharray="7 6"/>'
                '<text x="50" y="64" text-anchor="middle" font-size="40" font-weight="700" '
                'font-family="Arial, Helvetica, sans-serif" fill="currentColor" stroke="none">?</text>')
    return '<rect x="1.5" y="1.5" width="97" height="97" rx="6"/>' + isi


def svg_pilihan(isi, label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{label}" {SW}>{kotak(isi)}</svg>'


def svg_serial(sel, label):
    """sel: daftar isi gambar; None untuk kotak tanda tanya."""
    g = ''.join(f'<g transform="translate({116 * i} 2)">{kotak(s or "", s is None)}</g>' for i, s in enumerate(sel))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 564 104" role="img" aria-label="{label}" {SW}>{g}</svg>'


def svg_analogi(a, b, c, label):
    def tanda_panah(x):
        return f'<line x1="{x + 8}" y1="52" x2="{x + 30}" y2="52"/><polyline points="{x + 23},45 {x + 31},52 {x + 23},59"/>'
    g = (f'<g transform="translate(2 2)">{kotak(a)}</g>{tanda_panah(104)}'
         f'<g transform="translate(142 2)">{kotak(b)}</g>'
         f'<circle cx="263" cy="42" r="3.5" {HITAM}/><circle cx="263" cy="62" r="3.5" {HITAM}/>'
         f'<g transform="translate(284 2)">{kotak(c)}</g>{tanda_panah(386)}'
         f'<g transform="translate(424 2)">{kotak("", True)}</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 528 104" role="img" aria-label="{label}" {SW}>{g}</svg>'


def svg_matriks(sel, label):
    g = ''.join(f'<g transform="translate({2 + 106 * (i % 3)} {2 + 106 * (i // 3)})">{kotak(s or "", s is None)}</g>' for i, s in enumerate(sel))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 316 316" role="img" aria-label="{label}" {SW}>{g}</svg>'


def susun_pilihan(benar, pengecoh, acak):
    """benar & pengecoh: (kunci_atribut, isi_svg, label). Kembalikan daftar opsi dan huruf jawaban."""
    semua = [benar] + pengecoh
    kunci = [x[0] for x in semua]
    assert len(set(kunci)) == 5, f'pilihan kembar: {kunci}'
    acak.shuffle(semua)
    jawab = 'ABCDE'[semua.index(benar)]
    return [{'teks': '', 'svg': svg_pilihan(x[1], x[2])} for x in semua], jawab, semua


SOAL = []
TANYA_SERIAL = 'Perhatikan rangkaian gambar berikut. Gambar manakah yang tepat untuk mengisi kotak bertanda tanya?'
TANYA_ANALOGI = 'Hubungan gambar pertama dengan gambar kedua sama dengan hubungan gambar ketiga dengan gambar yang ditanyakan. Gambar manakah yang tepat?'
TANYA_MATRIKS = 'Perhatikan pola pada setiap baris dan kolom. Gambar manakah yang tepat untuk mengisi kotak bertanda tanya?'


def huruf_dari(semua, kunci):
    return 'ABCDE'[[x[0] for x in semua].index(kunci)]


def tambah(sub, tingkat, teks, svg, opsi, jawab, bahas):
    SOAL.append(soal('TIU', 'Figural', sub, tingkat, teks, opsi, jawab, bahas, svg=svg))


def serial_soal(tingkat, langkah, aturan, gambar, label, pengecoh, bahas_fn):
    """langkah: daftar atribut 5 gambar (yang ke-5 jawaban). aturan: fungsi(i) -> atribut, untuk cek."""
    attrs = [aturan(i) for i in range(5)]
    assert attrs == langkah, (attrs, langkah)
    benar = attrs[4]
    sel = [gambar(a) for a in attrs[:4]] + [None]
    lab = 'Rangkaian lima kotak. ' + '; '.join(f'gambar {i + 1}: {label(a)}' for i, a in enumerate(attrs[:4])) + '; gambar 5: tanda tanya'
    for p in pengecoh:
        assert p != benar
    opsi, jawab, semua = susun_pilihan((benar, gambar(benar), label(benar)), [(p, gambar(p), label(p)) for p in pengecoh], RNG)
    tambah('Serial gambar', tingkat, TANYA_SERIAL, svg_serial(sel, lab), opsi, jawab, bahas_fn(jawab, semua))


RNG = random.Random(20261206)

# ---------- SERIAL 1: panah berputar 45 derajat searah jarum jam ----------
serial_soal('mudah', [0, 45, 90, 135, 180], lambda i: 45 * i, lambda a: panah(a),
    lambda a: f'panah hitam menghadap {SUDUT[a]}', [225, 135, 90, 0],
    lambda j, s: (f'Panah berputar 45° searah jarum jam setiap langkah: atas, kanan atas, kanan, kanan bawah. Langkah berikutnya adalah panah menghadap bawah, yaitu {j}.\n'
                  'Pilihan lain menghadap kiri bawah (terlalu jauh), atau mengulang arah gambar sebelumnya.\n'
                  'Cara cepat: hitung besar putaran antara dua gambar yang berurutan, lalu terapkan sekali lagi.'))

# ---------- SERIAL 2: jumlah titik bertambah, warna bergantian ----------
def g_titik(a):
    return titik_titik(a[0], a[1])
serial_soal('mudah', [(1, 'hitam'), (2, 'putih'), (3, 'hitam'), (4, 'putih'), (5, 'hitam')],
    lambda i: (i + 1, 'hitam' if i % 2 == 0 else 'putih'), g_titik,
    lambda a: f'{a[0]} lingkaran kecil {a[1]}',
    [(5, 'putih'), (4, 'hitam'), (6, 'hitam'), (3, 'hitam')],
    lambda j, s: (f'Ada dua aturan. Jumlah lingkaran bertambah satu (1, 2, 3, 4, lalu 5), dan warnanya bergantian hitam dan putih. Gambar kelima berisi 5 lingkaran hitam, yaitu {j}.\n'
                  'Pilihan dengan 5 lingkaran putih salah warna, sedangkan pilihan dengan 3, 4, atau 6 lingkaran salah jumlah.\n'
                  'Cara cepat: periksa jumlah dulu untuk mencoret pilihan, lalu periksa warna.'))

# ---------- SERIAL 3: titik berpindah berlawanan jarum jam, bentuk tengah bergantian ----------
URUT_POJOK = ['kiri atas', 'kiri bawah', 'kanan bawah', 'kanan atas']
def g_pojok(a):
    x, y = POJOK[a[0]]
    return f'<circle cx="{x}" cy="{y}" r="8" {HITAM}/>' + gambar_bentuk(a[1], 'putih', 50, 50, 20)
serial_soal('sedang', [('kiri atas', 'lingkaran'), ('kiri bawah', 'persegi'), ('kanan bawah', 'lingkaran'), ('kanan atas', 'persegi'), ('kiri atas', 'lingkaran')],
    lambda i: (URUT_POJOK[i % 4], 'lingkaran' if i % 2 == 0 else 'persegi'), g_pojok,
    lambda a: f'titik di sudut {a[0]}, {a[1]} di tengah',
    [('kanan atas', 'lingkaran'), ('kiri atas', 'persegi'), ('kiri bawah', 'lingkaran'), ('kanan bawah', 'persegi')],
    lambda j, s: (f'Titik hitam berpindah satu sudut berlawanan arah jarum jam: kiri atas, kiri bawah, kanan bawah, kanan atas, lalu kembali ke kiri atas. Bentuk di tengah bergantian lingkaran dan persegi, jadi gambar kelima memakai lingkaran.\n'
                  f'Gambar kelima: titik di kiri atas dengan lingkaran di tengah, yaitu {j}.\n'
                  'Cara cepat: lacak satu unsur sampai tersisa sedikit pilihan, lalu periksa unsur kedua.'))

# ---------- SERIAL 4: segitiga berputar 90 berlawanan jarum jam, warna berganti tiap dua langkah ----------
ARAH = {0: 'atas', 90: 'kanan', 180: 'bawah', 270: 'kiri'}
def g_seg(a):
    sudut, isi = a
    gaya = HITAM if isi == 'hitam' else ''
    return f'<polygon points="{poly([(50, 20), (78, 74), (22, 74)])}" {gaya} transform="rotate({sudut} 50 50)"/>'
serial_soal('sedang', [(0, 'hitam'), (270, 'hitam'), (180, 'putih'), (90, 'putih'), (0, 'hitam')],
    lambda i: ((-90 * i) % 360, 'hitam' if (i // 2) % 2 == 0 else 'putih'), g_seg,
    lambda a: f'segitiga {a[1]} menghadap {ARAH[a[0]]}',
    [(0, 'putih'), (90, 'hitam'), (180, 'hitam'), (270, 'hitam')],
    lambda j, s: (f'Segitiga berputar 90° berlawanan arah jarum jam: menghadap atas, kiri, bawah, kanan, lalu kembali ke atas. Warnanya berganti setiap dua gambar: hitam, hitam, putih, putih, lalu hitam lagi.\n'
                  f'Gambar kelima: segitiga hitam menghadap atas, yaitu {j}. Segitiga putih menghadap atas salah warna, sedangkan segitiga hitam yang menghadap kanan, bawah, atau kiri salah arah.\n'
                  'Cara cepat: bila warna tidak bergantian setiap langkah, coba periksa pola per dua langkah.'))

# ---------- SERIAL 5: dua kotak hitam bergerak di kisi 3x3 ----------
def g_kisi(a):
    return kisi(set(a))
def nama_kotak(i):
    return ['kiri atas', 'tengah atas', 'kanan atas', 'kiri tengah', 'tengah', 'kanan tengah', 'kiri bawah', 'tengah bawah', 'kanan bawah'][i]
serial_soal('sulit', [frozenset({0, 8}), frozenset({2, 7}), frozenset({4, 6}), frozenset({6, 5}), frozenset({8, 4})],
    lambda i: frozenset({2 * i, 8 - i}), g_kisi,
    lambda a: 'kisi 3 kali 3 dengan kotak hitam di ' + ' dan '.join(nama_kotak(x) for x in sorted(a)),
    [frozenset({8, 5}), frozenset({7, 4}), frozenset({0, 4}), frozenset({8, 3})],
    lambda j, s: ('Beri nomor kotak 1 sampai 9 sesuai urutan membaca (kiri ke kanan, atas ke bawah). Ada dua kotak hitam yang bergerak sendiri-sendiri.\n'
                  'Kotak pertama maju dua langkah: 1, 3, 5, 7, lalu 9. Kotak kedua mundur satu langkah: 9, 8, 7, 6, lalu 5.\n'
                  f'Gambar kelima berisi kotak hitam di nomor 5 (tengah) dan 9 (kanan bawah), yaitu {j}.\n'
                  'Cara cepat: bila ada dua unsur yang sama, lacak masing-masing secara terpisah dengan memberi nomor posisi.'))


# ================= ANALOGI =================
def analogi_soal(tingkat, a, b, c, d, gambar, label, pengecoh, bahas_fn):
    for p in pengecoh:
        assert p != d
    lab = f'Gambar pertama: {label(a)}. Gambar kedua: {label(b)}. Gambar ketiga: {label(c)}. Gambar keempat: tanda tanya'
    opsi, jawab, semua = susun_pilihan((d, gambar(d), label(d)), [(p, gambar(p), label(p)) for p in pengecoh], RNG)
    tambah('Analogi gambar', tingkat, TANYA_ANALOGI, svg_analogi(gambar(a), gambar(b), gambar(c), lab), opsi, jawab, bahas_fn(jawab))


def g_bentuk(a):
    return gambar_bentuk(a[0], a[1])
def l_bentuk(a):
    return f'{a[0]} {a[1]}'

# A1: warna dibalik
inv = lambda a: (a[0], 'hitam' if a[1] == 'putih' else 'putih')
A, C = ('persegi', 'putih'), ('segitiga', 'putih')
assert inv(A) == ('persegi', 'hitam')
analogi_soal('mudah', A, inv(A), C, inv(C), g_bentuk, l_bentuk,
    [('segitiga', 'putih'), ('persegi', 'hitam'), ('lingkaran', 'hitam'), ('segitiga', 'titik')],
    lambda j: (f'Persegi putih berubah menjadi persegi hitam. Bentuknya tetap, hanya warnanya dibalik. Dengan aturan yang sama, segitiga putih berubah menjadi segitiga hitam, yaitu {j}.\n'
               'Pengecoh mempertahankan warna, mengganti bentuk, atau memakai isian lain.\n'
               'Cara cepat: cari unsur yang berubah dan unsur yang tetap pada pasangan pertama.'))

# A2: diputar 90 derajat searah jarum jam
def g_seg2(a):
    gaya = HITAM if a[1] == 'hitam' else ''
    return f'<polygon points="{poly([(50, 20), (78, 74), (22, 74)])}" {gaya} transform="rotate({a[0]} 50 50)"/>'
l_seg2 = lambda a: f'segitiga {a[1]} menghadap {ARAH[a[0]]}'
rot = lambda a: ((a[0] + 90) % 360, a[1])
A, C = (0, 'hitam'), (270, 'putih')
analogi_soal('mudah', A, rot(A), C, rot(C), g_seg2, l_seg2,
    [(180, 'putih'), (90, 'putih'), (270, 'putih'), (0, 'hitam')],
    lambda j: (f'Segitiga hitam yang menghadap atas diputar 90° searah jarum jam sehingga menghadap kanan. Segitiga putih yang menghadap kiri, bila diputar 90° searah jarum jam, akan menghadap atas dan tetap putih, yaitu {j}.\n'
               'Pilihan lain salah arah, atau berubah warna padahal warna tidak ikut berubah.\n'
               'Cara cepat: tentukan arah dan besar putaran dari pasangan pertama, lalu terapkan sama persis.'))

# A3: sisi bertambah satu dan warna dibalik
URUT = ['segitiga', 'persegi', 'segilima', 'segienam']
nambah = lambda a: (URUT[URUT.index(a[0]) + 1], 'hitam' if a[1] == 'putih' else 'putih')
A, C = ('segitiga', 'putih'), ('persegi', 'putih')
analogi_soal('sedang', A, nambah(A), C, nambah(C), g_bentuk, l_bentuk,
    [('segilima', 'putih'), ('segienam', 'hitam'), ('persegi', 'hitam'), ('segitiga', 'hitam')],
    lambda j: (f'Segitiga putih (3 sisi) berubah menjadi persegi hitam (4 sisi): jumlah sisi bertambah satu dan warnanya dibalik. Persegi putih (4 sisi) harus berubah menjadi segilima (5 sisi) berwarna hitam, yaitu {j}.\n'
               'Segilima putih lupa membalik warna, segienam hitam menambah dua sisi, sedangkan persegi hitam dan segitiga hitam salah jumlah sisi.\n'
               'Cara cepat: pada analogi gambar, sering ada dua perubahan sekaligus. Periksa jumlah sisi dan warna.'))

# A4: bentuk luar dan dalam bertukar
def g_dalam(a):
    return gambar_bentuk(a[0], 'putih', 50, 50, 32) + gambar_bentuk(a[1], 'hitam', 50, 50, 11)
l_dalam = lambda a: f'{a[0]} besar berisi {a[1]} kecil hitam'
swap = lambda a: (a[1], a[0])
A, C = ('lingkaran', 'persegi'), ('segitiga', 'lingkaran')
analogi_soal('sedang', A, swap(A), C, swap(C), g_dalam, l_dalam,
    [('segitiga', 'lingkaran'), ('lingkaran', 'lingkaran'), ('segitiga', 'segitiga'), ('persegi', 'segitiga')],
    lambda j: (f'Pada pasangan pertama, lingkaran besar berisi persegi kecil berubah menjadi persegi besar berisi lingkaran kecil. Bentuk luar dan bentuk dalam bertukar tempat.\n'
               f'Segitiga besar berisi lingkaran kecil berubah menjadi lingkaran besar berisi segitiga kecil, yaitu {j}.\n'
               'Pengecoh tidak menukar bentuk, memakai bentuk yang sama di luar dan di dalam, atau memunculkan bentuk yang tidak ada.\n'
               'Cara cepat: perhatikan ke mana setiap bentuk berpindah, bukan hanya bentuk apa yang muncul.'))

# A5: panah berputar 90 derajat berlawanan jarum jam dan warnanya dibalik; jumlah titik tetap
def g_ptitik(a):
    sudut, isi, n = a
    letak = [(50 - 6 * (n - 1) + 12 * i, 90) for i in range(n)]
    return (f'<g transform="translate(10 0) scale(0.8)">{panah(sudut, isi)}</g>'
            + ''.join(f'<circle cx="{x}" cy="{y}" r="4.5" {HITAM}/>' for x, y in letak))
l_ptitik = lambda a: f'panah {a[1]} menghadap {ARAH[a[0]]} dengan {a[2]} titik di bawahnya'
ubah = lambda a: ((a[0] - 90) % 360, 'putih' if a[1] == 'hitam' else 'hitam', a[2])
A, C = (0, 'hitam', 2), (90, 'putih', 3)
analogi_soal('sulit', A, ubah(A), C, ubah(C), g_ptitik, l_ptitik,
    [(0, 'putih', 3), (180, 'hitam', 3), (0, 'hitam', 2), (270, 'hitam', 3)],
    lambda j: (f'Panah hitam menghadap atas dengan 2 titik berubah menjadi panah putih menghadap kiri dengan 2 titik. Ada dua perubahan: panah berputar 90° berlawanan arah jarum jam dan warnanya dibalik. Jumlah titik tidak berubah.\n'
               f'Panah putih menghadap kanan dengan 3 titik berubah menjadi panah hitam menghadap atas dengan 3 titik, yaitu {j}.\n'
               'Pengecoh lain lupa membalik warna, berputar ke arah yang salah, atau mengubah jumlah titik.\n'
               'Cara cepat: catat semua unsur pada pasangan pertama (arah, warna, jumlah), tandai mana yang berubah dan mana yang tetap.'))


# ================= MATRIKS =================
def matriks_soal(tingkat, grid, gambar, label, pengecoh, bahas_fn):
    benar = grid[8]
    for p in pengecoh:
        assert p != benar
    sel = [gambar(a) for a in grid[:8]] + [None]
    lab = 'Matriks 3 kali 3. ' + '. '.join(
        f'Baris {r + 1}: ' + ', '.join(label(grid[3 * r + c]) if 3 * r + c < 8 else 'tanda tanya' for c in range(3)) for r in range(3))
    opsi, jawab, semua = susun_pilihan((benar, gambar(benar), label(benar)), [(p, gambar(p), label(p)) for p in pengecoh], RNG)
    tambah('Penalaran matriks', tingkat, TANYA_MATRIKS, svg_matriks(sel, lab), opsi, jawab, bahas_fn(jawab))


# M1: kolom = bentuk, baris = jumlah
KOL = ['lingkaran', 'persegi', 'segitiga']
grid = [(KOL[c], r + 1) for r in range(3) for c in range(3)]
g_jml = lambda a: titik_titik(a[1], 'putih', a[0], 12)
l_jml = lambda a: f'{a[1]} {a[0]}'
matriks_soal('mudah', grid, g_jml, l_jml,
    [('segitiga', 2), ('persegi', 3), ('lingkaran', 3), ('segitiga', 4)],
    lambda j: (f'Setiap kolom memakai satu bentuk: lingkaran, persegi, lalu segitiga. Setiap baris menentukan jumlahnya: baris pertama 1, baris kedua 2, baris ketiga 3.\n'
               f'Kotak yang ditanyakan berada di kolom segitiga dan baris ketiga, jadi isinya 3 segitiga, yaitu {j}.\n'
               'Cara cepat: tentukan aturan baris dan aturan kolom secara terpisah, lalu gabungkan.'))

# M2: bujur sangkar latin untuk bentuk dan isian
BTK = ['lingkaran', 'persegi', 'segitiga']
ISI = ['putih', 'hitam', 'titik']
grid = [(BTK[(r + c) % 3], ISI[(2 * r + c) % 3]) for r in range(3) for c in range(3)]
for r in range(3):
    assert len({grid[3 * r + c][0] for c in range(3)}) == 3 and len({grid[3 * r + c][1] for c in range(3)}) == 3
for c in range(3):
    assert len({grid[3 * r + c][0] for r in range(3)}) == 3 and len({grid[3 * r + c][1] for r in range(3)}) == 3
l_bi = lambda a: f'{a[0]} {"bertitik" if a[1] == "titik" else a[1]}'
benar = grid[8]
peng = [p for p in [(benar[0], i) for i in ISI if i != benar[1]] + [(b, benar[1]) for b in BTK if b != benar[0]]]
matriks_soal('sedang', grid, g_bentuk, l_bi, peng,
    lambda j: (f'Setiap baris dan setiap kolom berisi lingkaran, persegi, dan segitiga masing-masing satu kali. Hal yang sama berlaku untuk isiannya: putih, hitam, dan bertitik.\n'
               f'Baris ketiga dan kolom ketiga sama-sama belum memiliki {grid[8][0]}, dan isian yang belum muncul adalah {l_bi(grid[8]).split(" ", 1)[1]}. Jawabannya {l_bi(grid[8])}, yaitu {j}.\n'
               'Cara cepat: pada pola "setiap baris berisi semua jenis", cari jenis yang belum muncul di baris dan kolom kotak kosong.'))

# M3: panah berputar 90 derajat searah jarum jam, ke kanan dan ke bawah
grid = [((r + c) * 90 % 360, 'hitam') for r in range(3) for c in range(3)]
g_pnh = lambda a: panah(a[0], a[1])
l_pnh = lambda a: f'panah {a[1]} menghadap {ARAH[a[0]]}'
matriks_soal('sedang', grid, g_pnh, l_pnh,
    [(90, 'hitam'), (180, 'hitam'), (270, 'hitam'), (0, 'putih')],
    lambda j: (f'Pada setiap baris, panah berputar 90° searah jarum jam dari kiri ke kanan. Kolom pertama juga berputar 90° dari atas ke bawah: atas, kanan, bawah.\n'
               f'Baris ketiga dimulai dari bawah, lalu kiri, lalu kembali ke atas. Jawabannya panah hitam menghadap atas, yaitu {j}. Panah putih menghadap atas salah karena semua panah berwarna hitam.\n'
               'Cara cepat: lihat besar putaran antara dua kotak yang bersebelahan, lalu lanjutkan.'))

# M4: kolom ketiga = gabungan garis kolom 1 dan 2
rows = [({'datar'}, {'tegak'}), ({'miring kiri'}, {'miring kanan'}), ({'tegak'}, {'miring kiri'})]
grid = []
for a, b in rows:
    grid += [frozenset(a), frozenset(b), frozenset(a | b)]
g_g = lambda a: garis(a)
l_g = lambda a: 'garis ' + ' dan '.join(sorted(a))
matriks_soal('sedang', grid, g_g, l_g,
    [frozenset({'tegak'}), frozenset({'miring kiri'}), frozenset({'tegak', 'miring kanan'}), frozenset({'datar', 'miring kiri'})],
    lambda j: (f'Gambar di kolom ketiga adalah gabungan garis dari kolom pertama dan kolom kedua. Baris pertama: garis datar ditambah garis tegak menjadi tanda tambah. Baris kedua: dua garis miring menjadi tanda silang.\n'
               f'Baris ketiga: garis tegak ditambah garis miring dari kiri atas ke kanan bawah. Jawabannya gambar berisi kedua garis itu, yaitu {j}.\n'
               'Cara cepat: bila kolom ketiga tampak lebih ramai, coba tumpuk dua gambar sebelumnya.'))

# M5: kolom ketiga = garis yang muncul hanya di salah satu kolom (XOR)
rows = [({'datar', 'tegak'}, {'tegak', 'miring kiri'}),
        ({'datar', 'miring kanan'}, {'miring kanan', 'tegak'}),
        ({'tegak', 'miring kiri'}, {'miring kiri', 'miring kanan', 'datar'})]
grid = []
for a, b in rows:
    grid += [frozenset(a), frozenset(b), frozenset(a ^ b)]
benar = grid[8]
a3, b3 = rows[2]
peng = [frozenset(a3 | b3), frozenset(a3 & b3), frozenset({'tegak', 'miring kanan'}), frozenset({'datar', 'miring kanan', 'miring kiri'})]
matriks_soal('sulit', grid, g_g, l_g, peng,
    lambda j: (f'Kolom ketiga bukan sekadar gabungan. Garis yang muncul di kolom pertama dan kolom kedua sekaligus justru hilang, sedangkan garis yang hanya muncul di salah satunya tetap ada.\n'
               'Baris pertama: garis tegak ada di kedua gambar sehingga hilang, tersisa garis datar dan miring kiri. Baris kedua: garis miring kanan hilang, tersisa garis datar dan tegak.\n'
               f'Baris ketiga: garis miring kiri muncul di kedua gambar sehingga hilang. Tersisa garis tegak, garis miring kanan, dan garis datar, yaitu {j}.\n'
               'Cara cepat: bila gabungan biasa tidak cocok, cek apakah garis yang sama justru saling menghapus.'))
