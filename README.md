# Latihan SKD CPNS

Aplikasi web latihan SKD CPNS 2026: tryout 110, 100, dan 50 soal, latihan per topik, ulang soal salah, statistik, dan info terbaru. Satu file HTML tanpa build, dengan data di Supabase dan hosting di Vercel.

## Isi repo

| File | Fungsi |
|---|---|
| `index.html` | Aplikasi lengkap (tampilan, logika, penilaian) |
| `adapter.js` | Lapisan data Supabase dan layar masuk dengan email |
| `config.js` | URL dan kunci publik (anon) Supabase |
| `supabase/schema.sql` | Tabel, fungsi, dan aturan akses (RLS) |
| `data/bank-soal-awal.json` | 112 soal orisinal dan 5 catatan untuk pengisian pertama. Tidak ikut di-deploy (lihat `.vercelignore`) |

## Akses

- Hanya email di tabel `anggota` yang bisa masuk dan membaca soal.
- Anggota dengan `admin = true` bisa menambah soal lewat Impor soal.
- Riwayat dan sesi tryout tersimpan per akun dan hanya bisa dibaca pemiliknya.

Tambah anggota lewat SQL Editor Supabase:

```sql
insert into public.anggota (email, admin) values ('teman@email.com', false);
```

## Pengaturan pertama

1. Jalankan `supabase/schema.sql` di SQL Editor Supabase.
2. Isi `config.js` dengan Project URL dan anon key dari Supabase (Project Settings → API).
3. Di Supabase, Authentication → URL Configuration: isi Site URL dengan alamat Vercel, dan tambahkan alamat yang sama ke Redirect URLs.
4. Buka situsnya, masuk dengan email admin, lalu pilih file bank soal saat diminta. Pakai `bank-soal-lengkap.json` (580 soal, disimpan terpisah di luar repo) atau `data/bank-soal-awal.json` (112 soal orisinal).

Setiap push ke branch `main` otomatis di-deploy ulang oleh Vercel.
