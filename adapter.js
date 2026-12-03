/* Lapisan data Supabase untuk Latihan SKD CPNS.
   Aplikasi aslinya dibuat untuk artifact Claude dan memanggil window.claude.use('db').
   File ini menyediakan antarmuka yang sama di atas Supabase, plus layar masuk dengan email. */
(function () {
  'use strict';
  const C = window.SKD_CONFIG || {};
  const PRIV = new Set(['percobaan', 'sesi']);
  const OPS = {'>': 'gt', '>=': 'gte', '<': 'lt', '<=': 'lte', '==': 'eq', '!=': 'neq'};
  let sb = null, uid = null, siap = null;

  const css = `
.skd-auth{position:fixed;inset:0;z-index:60;display:grid;place-items:center;padding:16px;background:var(--bg,#f6f4ef);font-family:inherit}
.skd-auth .kotak{width:100%;max-width:420px;background:var(--surface,#fdfcf9);border:1px solid var(--line,#e3dfd6);border-radius:8px;padding:28px}
.skd-auth h1{font-size:22px;margin:0 0 6px;color:var(--ink,#1b1b19)}
.skd-auth p{margin:0 0 14px;color:var(--ink-2,#57544d);line-height:1.5}
.skd-auth label{display:block;font-weight:600;margin:0 0 6px;color:var(--ink,#1b1b19)}
.skd-auth input[type=email]{width:100%;box-sizing:border-box;min-height:44px;padding:10px 12px;border:1px solid var(--line-2,#bfb9ad);border-radius:6px;background:var(--bg,#fff);color:var(--ink,#1b1b19);font:inherit;margin-bottom:12px}
.skd-auth button{width:100%;min-height:44px;border-radius:6px;border:1px solid var(--accent,#0e5c59);background:var(--accent,#0e5c59);color:var(--accent-ink,#fff);font:inherit;font-weight:600;cursor:pointer}
.skd-auth button.kedua{background:transparent;color:var(--ink,#1b1b19);border-color:var(--line-2,#bfb9ad);margin-top:8px}
.skd-auth button:disabled{opacity:.6;cursor:default}
.skd-auth .pesan{margin-top:12px;font-size:14px}
.skd-auth .pesan.galat{color:var(--bad,#a33)}
.skd-auth .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}`;

  function layar(html) {
    let el = document.getElementById('skd-auth');
    if (!el) {
      const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
      el = document.createElement('div'); el.id = 'skd-auth'; el.className = 'skd-auth';
      el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true');
      (document.body || document.documentElement).appendChild(el);
    }
    el.innerHTML = `<div class="kotak">${html}</div>`;
    return el;
  }
  const tutupLayar = () => { const el = document.getElementById('skd-auth'); if (el) el.remove(); };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));

  function formMasuk(pesan) {
    const el = layar(`<h1>Latihan SKD CPNS</h1>
      <p>Masuk dengan email untuk membuka bank soal dan riwayat latihanmu. Kami kirim tautan masuk ke emailmu, tanpa kata sandi.</p>
      <form id="skd-masuk"><label for="skd-email">Email</label>
      <input id="skd-email" type="email" autocomplete="email" required placeholder="nama@email.com">
      <button type="submit">Kirim tautan masuk</button></form>
      <p class="pesan" id="skd-pesan" role="status">${pesan ? esc(pesan) : ''}</p>`);
    const f = el.querySelector('#skd-masuk'), out = el.querySelector('#skd-pesan');
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const email = el.querySelector('#skd-email').value.trim(), b = f.querySelector('button');
      b.disabled = true; out.className = 'pesan'; out.textContent = 'Mengirim tautan';
      const {error} = await sb.auth.signInWithOtp({email, options: {emailRedirectTo: location.origin + location.pathname}});
      b.disabled = false;
      if (error) { out.className = 'pesan galat'; out.textContent = 'Tautan gagal dikirim: ' + error.message; return; }
      out.textContent = `Tautan masuk sudah dikirim ke ${email}. Buka emailmu di perangkat ini, lalu klik tautannya. Cek folder spam kalau belum ada.`;
    });
  }

  function bukanAnggota(email) {
    const el = layar(`<h1>Email belum terdaftar</h1>
      <p>${esc(email)} belum punya akses ke aplikasi ini. Minta pemilik aplikasi menambahkan email ini, atau masuk dengan email lain.</p>
      <button type="button" id="skd-keluar">Masuk dengan email lain</button>`);
    el.querySelector('#skd-keluar').addEventListener('click', keluar);
  }

  function pasangBank() {
    return new Promise(res => {
      const el = layar(`<h1>Pasang bank soal awal</h1>
        <p>Database masih kosong. Pilih file <b>bank-soal-awal.json</b> dari repo atau komputermu untuk mengisi bank soal dan info terbaru. Ini hanya perlu sekali.</p>
        <label class="sr" for="skd-file">File bank soal</label>
        <input id="skd-file" type="file" accept=".json,application/json" style="margin-bottom:12px">
        <button type="button" id="skd-lewati" class="kedua">Lewati, isi nanti lewat Impor soal</button>
        <p class="pesan" id="skd-pesan" role="status"></p>`);
      const out = el.querySelector('#skd-pesan');
      el.querySelector('#skd-lewati').addEventListener('click', () => res());
      el.querySelector('#skd-file').addEventListener('change', async ev => {
        const f = ev.target.files && ev.target.files[0]; if (!f) return;
        out.className = 'pesan';
        let v;
        try { v = JSON.parse((await f.text()).replace(/^﻿/, '')); } catch (e) { out.className = 'pesan galat'; out.textContent = 'File bukan JSON yang valid.'; return; }
        const rows = [];
        for (const k of ['soal', 'catatan_update']) for (const d of (v && v[k]) || []) if (d && d.id) rows.push({path: `${k}/${d.id}`, koleksi: k, pemilik: null, data: d});
        if (!rows.length) { out.className = 'pesan galat'; out.textContent = 'File tidak berisi soal.'; return; }
        for (let i = 0; i < rows.length; i += 100) {
          out.textContent = `Menyimpan ${Math.min(i + 100, rows.length)} dari ${rows.length} data`;
          const {error} = await sb.from('docs').upsert(rows.slice(i, i + 100), {onConflict: 'path'});
          if (error) { out.className = 'pesan galat'; out.textContent = `Berhenti di data ke-${i + 1}: ${error.message}. Pilih file lagi untuk melanjutkan.`; return; }
        }
        res();
      });
    });
  }

  async function mulai() {
    if (!window.supabase || !C.url || !C.anonKey) throw new Error('Konfigurasi Supabase belum diisi di config.js');
    sb = window.supabase.createClient(C.url, C.anonKey, {auth: {persistSession: true, autoRefreshToken: true, detectSessionInUrl: true}});
    let {data: {session}} = await sb.auth.getSession();
    if (!session) {
      const errDesc = new URLSearchParams(location.hash.slice(1)).get('error_description');
      formMasuk(errDesc ? 'Tautan masuk tidak berlaku lagi. Minta tautan baru.' : '');
      session = await new Promise(res => {
        const {data: {subscription}} = sb.auth.onAuthStateChange((ev, s) => { if (s) { subscription.unsubscribe(); res(s); } });
      });
    }
    if (location.hash.includes('access_token') || location.search.includes('code=')) history.replaceState(null, '', location.pathname);
    uid = session.user.id;
    const email = session.user.email || '';
    const {data: ang} = await sb.from('anggota').select('admin').maybeSingle();
    if (!ang) { bukanAnggota(email); return new Promise(() => {}); }
    if (ang.admin) {
      const {count} = await sb.from('docs').select('path', {count: 'exact', head: true}).eq('koleksi', 'soal');
      if (!count) await pasangBank();
    }
    tutupLayar();
    sb.auth.onAuthStateChange(ev => { if (ev === 'SIGNED_OUT') location.reload(); });
    return {email, admin: !!ang.admin};
  }

  const galat = e => Object.assign(new Error(e.message || 'gagal'), {code: e.code || 'gagal'});
  const kunci = p => PRIV.has(p.split('/')[0]) ? `${uid}/${p}` : p;
  const salin = x => JSON.parse(JSON.stringify(x));

  function kueri(col, f, ord, lim) {
    return {
      where: (a, op, v) => kueri(col, f.concat([[a, op, v]]), ord, lim),
      orderBy: (a, d) => kueri(col, f, [a, d || 'asc'], lim),
      limit: n => kueri(col, f, ord, n),
      get: async () => {
        let r = sb.from('docs').select('data').eq('koleksi', col);
        if (PRIV.has(col)) r = r.eq('pemilik', uid);
        for (const [a, op, v] of f) r = r.filter(`data->>${a}`, OPS[op] || 'eq', v);
        if (ord) r = r.order(`data->>${ord[0]}`, {ascending: ord[1] !== 'desc'});
        if (lim) r = r.limit(lim);
        const {data, error} = await r;
        if (error) throw galat(error);
        const docs = data.map(x => ({data: () => salin(x.data)}));
        return {docs, size: docs.length};
      }
    };
  }

  const db = {
    collection: c => kueri(c, [], null, null),
    doc: p => ({
      get: async () => {
        const {data, error} = await sb.from('docs').select('data').eq('path', kunci(p)).maybeSingle();
        if (error) throw galat(error);
        return {exists: !!data, data: () => data ? salin(data.data) : undefined};
      },
      set: async v => {
        const col = p.split('/')[0];
        const {error} = await sb.from('docs').upsert({path: kunci(p), koleksi: col, pemilik: PRIV.has(col) ? uid : null, data: v}, {onConflict: 'path'});
        if (error) throw galat(error);
      },
      delete: async () => {
        const {error} = await sb.from('docs').delete().eq('path', kunci(p));
        if (error) throw galat(error);
      }
    })
  };

  async function keluar() {
    try { localStorage.removeItem('skd-sesi'); localStorage.removeItem('skd-tertunda'); localStorage.removeItem('skd-riwayat'); } catch (e) {}
    try { indexedDB.deleteDatabase('latihan-skd'); } catch (e) {}
    if (sb) await sb.auth.signOut();
    location.reload();
  }

  window.claude = {
    web: true,
    keluar,
    akun: () => siap,
    use: async name => {
      if (!siap) siap = mulai();
      const info = await siap;
      if (name === 'db') return db;
      if (name === 'user') return {isOwner: async () => true, isAdmin: async () => info.admin, email: info.email};
      return null;
    }
  };
})();
