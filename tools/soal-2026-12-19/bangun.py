import json, re, sys
sys.path.insert(0, '.')
import twk, analitis, analogi, beda, tkp
from acak import ratakan

def norm(t): return re.sub(r'\s+', ' ', t.lower()).strip()

semua = ratakan(twk.TWK, 3) + ratakan(analogi.SOAL + analitis.SOAL, 1) + ratakan(tkp.SOAL, 4) + beda.SOAL
nomor = {'TWK': 0, 'TIU': 0, 'TKP': 0}
for q in semua:
    nomor[q['subtes']] += 1
    q['id'] = f"{q['subtes'].lower()}-20261219-{nomor[q['subtes']]:03d}"

lama = json.load(open('/home/claude/bank-soal-lengkap.json'))['soal'] + json.load(open('/home/claude/baru/soal-baru.json'))
teks_lama = {norm(q['teks']) for q in lama if not q.get('svg') and q['subtopik'] != 'Ketidaksamaan gambar'}
id_lama = {q['id'] for q in lama}
STR = {'TWK': {'Empat konsensus kebangsaan': ['Pancasila', 'UUD 1945', 'NKRI', 'Bhinneka Tunggal Ika'], 'Bahasa Indonesia': ['Bahasa Indonesia'], 'Bela negara': ['Bela negara']},
       'TIU': {'Verbal': ['Analogi', 'Analitis'], 'Figural': ['Ketidaksamaan gambar']},
       'TKP': {t: [t] for t in ['Pelayanan publik', 'Sosial budaya', 'Adaptasi teknologi informasi dan komunikasi', 'Anti radikalisme']}}
err = []
for q in semua:
    L = q['id']
    if L in id_lama: err.append(L + ' id sudah ada')
    if q['subtopik'] not in STR[q['subtes']].get(q['topik'], []): err.append(L + ' topik/subtopik')
    if q['tingkat'] not in ('mudah', 'sedang', 'sulit'): err.append(L + ' tingkat')
    if [o['kunci'] for o in q['opsi']] != list('ABCDE'): err.append(L + ' kunci opsi')
    for o in q['opsi']:
        if not o['teks'].strip() and not o.get('svg', '').startswith('<svg'): err.append(L + ' opsi kosong')
    if q['subtes'] == 'TKP':
        if sorted(q['skor_tkp'].values()) != [1, 2, 3, 4, 5] or 'jawaban' in q: err.append(L + ' skor')
        best = max(q['skor_tkp'], key=q['skor_tkp'].get)
        if not q['pembahasan'].startswith(f'Urutan skor: {best} (5)'): err.append(L + ' pembahasan skor')
        # setiap baris alasan harus cocok dengan skor
        for k, v in q['skor_tkp'].items():
            if f'\n{k} ({v}) ' not in q['pembahasan']: err.append(L + f' alasan {k}')
    else:
        if q['jawaban'] not in 'ABCDE': err.append(L + ' jawaban')
        if not q.get('svg') and q['subtopik'] != 'Ketidaksamaan gambar' and f'Jawabannya {q["jawaban"]}.' not in q['pembahasan']: err.append(L + ' kalimat jawaban')
    if not q.get('svg') and q['subtopik'] != 'Ketidaksamaan gambar' and norm(q['teks']) in teks_lama: err.append(L + ' teks sudah ada')
    tx = [o['teks'] for o in q['opsi'] if o['teks']]
    if len(set(tx)) != len(tx): err.append(L + ' opsi kembar')
    sv = [o.get('svg') for o in q['opsi'] if o.get('svg')]
    if len(set(sv)) != len(sv): err.append(L + ' gambar kembar')
teks_baru = [norm(q['teks']) for q in semua if q['subtopik'] != 'Ketidaksamaan gambar']
if len(teks_baru) != len(set(teks_baru)): err.append('teks kembar di soal baru')
print('galat:', err or 'tidak ada')
from collections import Counter
print(len(semua), Counter(q['subtes'] for q in semua))
print('jawaban TWK/TIU:', Counter(q['jawaban'] for q in semua if 'jawaban' in q))
print('terbaik TKP:', Counter(max(q['skor_tkp'], key=q['skor_tkp'].get) for q in semua if q['subtes'] == 'TKP'))
print(Counter(q['subtopik'] for q in semua))
print(Counter(q['tingkat'] for q in semua))
json.dump(semua, open('soal-baru.json', 'w'), ensure_ascii=False, indent=1)
