"""Soal TIU Figural: ketidaksamaan gambar. Empat gambar memenuhi satu aturan, satu gambar melanggar.
Aturan dicek dengan kode: tepat satu pilihan yang gagal."""
import random
from figdasar import (gambar_bentuk, kisi, garis, svg_pilihan, HITAM, BENTUK, ngon, poly, f)
from umum import soal

TANYA = 'Empat gambar berikut mengikuti aturan yang sama. Gambar manakah yang berbeda dari yang lain?'
SOAL = []
rng = random.Random(20261219)


def buat(tingkat, items, aturan, gambar, label, bahas_fn):
    """items: 5 atribut. aturan(a)->bool. Tepat satu False. Urutan diacak."""
    hasil = [aturan(a) for a in items]
    assert hasil.count(False) == 1, hasil
    assert len({repr(a) for a in items}) == 5
    urut = items[:]
    rng.shuffle(urut)
    beda = [a for a in items if not aturan(a)][0]
    j = 'ABCDE'[urut.index(beda)]
    opsi = [{'teks': '', 'svg': svg_pilihan(gambar(a), label(a))} for a in urut]
    SOAL.append(soal('TIU', 'Figural', 'Ketidaksamaan gambar', tingkat, TANYA, opsi, j, bahas_fn(j, urut)))


def nama_kotak(i):
    return ['kiri atas', 'tengah atas', 'kanan atas', 'kiri tengah', 'pusat', 'kanan tengah', 'kiri bawah', 'tengah bawah', 'kanan bawah'][i]


def lab_kisi(s):
    return 'kisi 3 kali 3 dengan kotak hitam di ' + ', '.join(nama_kotak(i) for i in sorted(s))


# K1 (mudah): jumlah kotak hitam
items = [frozenset(x) for x in ({0, 4, 8}, {1, 3, 5}, {2, 6, 7}, {0, 1, 5, 8}, {3, 4, 6})]
buat('mudah', items, lambda s: len(s) == 3, kisi, lab_kisi,
     lambda j, u: (f'Hitung kotak hitam pada setiap gambar. Empat gambar memiliki tepat 3 kotak hitam, sedangkan gambar {j} memiliki 4 kotak hitam. Jawabannya {j}.\n'
                   'Letak kotak hitam berbeda-beda di setiap gambar, jadi letak bukan aturannya.\n'
                   'Cara cepat: pada soal kisi, hitung jumlah dulu sebelum memikirkan letak atau pola.'))


# K2 (mudah): bentuk dalam sama dengan bentuk luar
def g_sarang(a):
    luar, dalam = a
    return gambar_bentuk(luar, 'putih', 50, 50, 38) + gambar_bentuk(dalam, 'hitam', 50, 52 if luar == 'segitiga' else 50, 13)


NM = {'lingkaran': 'lingkaran', 'segitiga': 'segitiga', 'persegi': 'persegi', 'segilima': 'segi lima', 'segienam': 'segi enam'}
items = [('lingkaran', 'lingkaran'), ('segitiga', 'segitiga'), ('persegi', 'persegi'), ('segienam', 'segienam'), ('segilima', 'persegi')]
buat('mudah', items, lambda a: a[0] == a[1], g_sarang,
     lambda a: f'{NM[a[0]]} putih dengan {NM[a[1]]} hitam kecil di dalamnya',
     lambda j, u: (f'Pada empat gambar, bentuk hitam kecil di dalam sama dengan bentuk luarnya: lingkaran dalam lingkaran, segitiga dalam segitiga, persegi dalam persegi, dan segi enam dalam segi enam.\n'
                   f'Gambar {j} berisi persegi di dalam segi lima, sehingga bentuk dalam dan luarnya tidak sama. Jawabannya {j}.\n'
                   'Cara cepat: bandingkan bagian dalam dan bagian luar setiap gambar, bukan antargambar.'))

# K3 (sedang): simetris terhadap sumbu tegak
cermin = lambda s: frozenset(i - i % 3 + (2 - i % 3) for i in s)
items = [frozenset(x) for x in ({0, 2, 4}, {1, 3, 5, 7}, {0, 2, 3, 5, 7}, {1, 6, 8}, {0, 4, 5})]
buat('sedang', items, lambda s: cermin(s) == s, kisi, lab_kisi,
     lambda j, u: (f'Bayangkan garis tegak di tengah kisi. Pada empat gambar, kotak hitam di sisi kiri selalu punya pasangan di sisi kanan, sehingga gambar simetris kiri-kanan.\n'
                   f'Gambar {j} tidak simetris: ada kotak hitam di kiri atas dan kanan tengah, tetapi pasangannya di kanan atas dan kiri tengah kosong. Jawabannya {j}.\n'
                   'Jumlah kotak hitam di setiap gambar berbeda, jadi jumlah bukan aturannya.\n'
                   'Cara cepat: lipat gambar secara bayangan di garis tengah. Gambar yang tidak saling menutup adalah jawabannya.'))


# K4 (sedang): sisi bentuk luar + jumlah titik = 7
def g_hitung(a):
    luar, n = a
    pos = {1: [(50, 58)], 2: [(42, 58), (58, 58)], 3: [(50, 50), (42, 63), (58, 63)],
           4: [(42, 50), (58, 50), (42, 64), (58, 64)]}[n]
    el = gambar_bentuk(luar, 'putih', 50, 54, 40)
    return el + ''.join(f'<circle cx="{x}" cy="{y}" r="4.5" {HITAM}/>' for x, y in pos)


items = [('segitiga', 4), ('persegi', 3), ('segilima', 2), ('segienam', 1), ('persegi', 4)]
buat('sedang', items, lambda a: BENTUK[a[0]] + a[1] == 7, g_hitung,
     lambda a: f'{NM[a[0]]} berisi {a[1]} titik hitam',
     lambda j, u: ('Jumlah titik tidak sama dengan jumlah sisi, jadi aturannya bukan itu. Coba jumlahkan: segitiga 3 sisi + 4 titik = 7, persegi 4 sisi + 3 titik = 7, segi lima 5 sisi + 2 titik = 7, segi enam 6 sisi + 1 titik = 7.\n'
                   f'Gambar {j} adalah persegi dengan 4 titik, sehingga jumlahnya 8. Jawabannya {j}.\n'
                   'Cara cepat: kalau titik makin sedikit saat sisi makin banyak, cek apakah jumlah keduanya tetap.'))


# K5 (sulit): rotasi vs cermin pada pola kisi
def rot90(s):
    # putar 90 derajat searah jarum jam: (r,c) -> (c, 2-r)
    return frozenset((i % 3) * 3 + (2 - i // 3) for i in s)


dasar = frozenset({0, 3, 6, 7})  # huruf L
r1 = rot90(dasar); r2 = rot90(r1); r3 = rot90(r2)
cer = cermin(dasar)
semua_rot = {dasar, r1, r2, r3}
assert cer not in semua_rot and len(semua_rot) == 4
items = [dasar, r1, r2, r3, cer]
buat('sulit', items, lambda s: s in semua_rot, kisi, lab_kisi,
     lambda j, u: ('Setiap gambar berisi 4 kotak hitam berbentuk huruf L. Empat di antaranya adalah huruf L yang sama, hanya diputar 90°, 180°, atau 270°.\n'
                   f'Gambar {j} adalah bayangan cermin huruf L itu. Bayangan cermin tidak bisa diperoleh hanya dengan memutar, sehingga gambar {j} berbeda. Jawabannya {j}.\n'
                   'Cara cepat: ikuti arah "kaki" huruf L saat berjalan dari ujung batang. Pada bentuk yang diputar, kaki selalu berbelok ke arah yang sama (misalnya ke kiri). Pada bayangan cermin, kaki berbelok ke arah sebaliknya.'))


# K6 (sedang): jumlah garis genap, gambar ganjil berbeda
lab_g = lambda s: 'garis ' + ', '.join(sorted(s))
items = [frozenset(x) for x in ({'datar', 'tegak'}, {'miring kiri', 'miring kanan'}, {'datar', 'tegak', 'miring kiri', 'miring kanan'},
                                 {'tegak', 'miring kanan'}, {'datar', 'tegak', 'miring kiri'})]
buat('sedang', items, lambda s: len(s) % 2 == 0, garis, lab_g,
     lambda j, u: ('Hitung garis lurus yang melewati pusat pada setiap gambar. Empat gambar memiliki jumlah garis genap, yaitu 2, 2, 4, dan 2.\n'
                   f'Gambar {j} memiliki 3 garis, satu-satunya yang ganjil. Jawabannya {j}.\n'
                   'Cara cepat: bila jumlah tidak sama persis, cek genap-ganjil.'))
