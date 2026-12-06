import json, re, sys
sys.path.insert(0, '.')
import twk, analitis, induktif, tkp, fig
from acak import ratakan

def norm(t): return re.sub(r'\s+', ' ', t.lower()).strip()

teks_twk = ratakan(twk.TWK, 0)
teks_tiu = ratakan(analitis.SOAL + induktif.SOAL, 2)
teks_tkp = ratakan(tkp.SOAL, 1)
semua = teks_twk + teks_tiu + teks_tkp + fig.SOAL
nomor = {'TWK': 0, 'TIU': 0, 'TKP': 0}
for q in semua:
    nomor[q['subtes']] += 1
    q['id'] = f"{q['subtes'].lower()}-20261206-{nomor[q['subtes']]:03d}"

lama = json.load(open('/home/claude/bank-soal-lengkap.json'))['soal']
teks_lama = {norm(q['teks']) for q in lama if not q.get('svg')}
STR = {'TWK': {'Empat konsensus kebangsaan': ['Pancasila', 'UUD 1945', 'NKRI', 'Bhinneka Tunggal Ika'], 'Bahasa Indonesia': ['Bahasa Indonesia']},
       'TIU': {'Verbal': ['Silogisme', 'Penalaran induktif', 'Analitis'], 'Figural': ['Serial gambar', 'Analogi gambar', 'Penalaran matriks']},
       'TKP': {t: [t] for t in ['Pelayanan publik', 'Sosial budaya', 'Adaptasi teknologi informasi dan komunikasi', 'Anti radikalisme']}}
err = []
for q in semua:
    L = q['id']
    if q['subtopik'] not in STR[q['subtes']].get(q['topik'], []): err.append(L + ' topik/subtopik')
    if q['tingkat'] not in ('mudah', 'sedang', 'sulit'): err.append(L + ' tingkat')
    if [o['kunci'] for o in q['opsi']] != list('ABCDE'): err.append(L + ' kunci opsi')
    for o in q['opsi']:
        if not o['teks'].strip() and not o.get('svg', '').startswith('<svg'): err.append(L + ' opsi kosong')
    if q['subtes'] == 'TKP':
        if sorted(q['skor_tkp'].values()) != [1, 2, 3, 4, 5] or 'jawaban' in q: err.append(L + ' skor')
        best = max(q['skor_tkp'], key=q['skor_tkp'].get)
        if not q['pembahasan'].startswith(f'Urutan skor: {best} (5)'): err.append(L + ' pembahasan skor')
    elif q['jawaban'] not in 'ABCDE': err.append(L + ' jawaban')
    if not q.get('svg') and norm(q['teks']) in teks_lama: err.append(L + ' teks sudah ada')
    if len({o['teks'] for o in q['opsi'] if o['teks']}) != len([o for o in q['opsi'] if o['teks']]): err.append(L + ' opsi kembar')
teks_baru = [norm(q['teks']) for q in semua if not q.get('svg')]
if len(teks_baru) != len(set(teks_baru)): err.append('teks kembar di soal baru')
print('galat:', err or 'tidak ada')
from collections import Counter
print(len(semua), Counter(q['subtes'] for q in semua))
print('jawaban TWK/TIU:', Counter(q['jawaban'] for q in semua if 'jawaban' in q))
print('terbaik TKP:', Counter(max(q['skor_tkp'], key=q['skor_tkp'].get) for q in semua if q['subtes'] == 'TKP'))
print(Counter(q['subtopik'] for q in semua))
json.dump(semua, open('soal-baru.json', 'w'), ensure_ascii=False, indent=1)
