"""Pembantu penyusun soal: semua soal baru mengikuti format bank soal aplikasi."""
WAKTU = '2026-12-06T13:30:00.000Z'
BATCH = '2026-12-06'


def soal(subtes, topik, subtopik, tingkat, teks, opsi, kunci_atau_skor, pembahasan, svg=None):
    """opsi: daftar 5 teks, atau daftar 5 dict {'teks':..., 'svg':...}.
    kunci_atau_skor: huruf jawaban (TWK/TIU) atau string skor TKP seperti '35214' (skor untuk A..E)."""
    ops = []
    for k, o in zip('ABCDE', opsi):
        if isinstance(o, dict):
            x = {'kunci': k, 'teks': o.get('teks', '')}
            if o.get('svg'):
                x['svg'] = o['svg']
        else:
            x = {'kunci': k, 'teks': o}
        ops.append(x)
    d = {'subtes': subtes, 'topik': topik, 'subtopik': subtopik, 'tingkat': tingkat,
         'teks': teks, 'opsi': ops, 'pembahasan': pembahasan,
         'batch': BATCH, 'status': 'aktif', 'dibuat_pada': WAKTU, 'diubah_pada': WAKTU}
    if svg:
        d['svg'] = svg
    if subtes == 'TKP':
        d['skor_tkp'] = {k: int(v) for k, v in zip('ABCDE', kunci_atau_skor)}
    else:
        d['jawaban'] = kunci_atau_skor
    return d
