"""Menyebar posisi jawaban benar secara merata dengan menukar dua pilihan."""
import re

HURUF = 'ABCDE'
POLA = re.compile(r'(?<![\w-])([A-E])(?![\w-])')


def tukar(q, tujuan):
    """Tukar pilihan jawaban terbaik dengan pilihan di huruf tujuan, lalu sesuaikan huruf di pembahasan."""
    if q['subtes'] == 'TKP':
        sk = q['skor_tkp']
        asal = max(sk, key=sk.get)
    else:
        asal = q['jawaban']
    if asal == tujuan:
        return q
    peta = {asal: tujuan, tujuan: asal}
    i, j = HURUF.index(asal), HURUF.index(tujuan)
    ops = [dict(o) for o in q['opsi']]
    ops[i], ops[j] = ops[j], ops[i]
    for k, o in zip(HURUF, ops):
        o['kunci'] = k
    q = dict(q, opsi=ops)
    if q['subtes'] == 'TKP':
        q['skor_tkp'] = {peta.get(k, k): v for k, v in q['skor_tkp'].items()}
        q['skor_tkp'] = {k: q['skor_tkp'][k] for k in HURUF}
        # susun ulang baris pembahasan agar tetap urut dari skor tertinggi
        q['pembahasan'] = POLA.sub(lambda m: peta.get(m.group(1), m.group(1)), q['pembahasan'])
    else:
        q['jawaban'] = tujuan
        q['pembahasan'] = POLA.sub(lambda m: peta.get(m.group(1), m.group(1)), q['pembahasan'])
    return q


def ratakan(daftar, mulai=0):
    """Beri setiap soal huruf tujuan bergiliran A..E agar sebaran jawaban rata."""
    return [tukar(q, HURUF[(mulai + n) % 5]) for n, q in enumerate(daftar)]
