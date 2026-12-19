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


