-- Skema database Latihan SKD CPNS untuk Supabase.
-- Semua data disimpan sebagai dokumen JSON di satu tabel, mengikuti struktur aplikasi:
--   soal/<id>, catatan_update/<id>        : bank soal dan info, dibaca semua anggota, ditulis admin
--   <user_id>/percobaan/<id>, <user_id>/sesi/aktif : riwayat dan sesi milik masing-masing akun

create table if not exists public.anggota (
  email text primary key,
  admin boolean not null default false,
  dibuat timestamptz not null default now()
);

create table if not exists public.docs (
  path text primary key,
  koleksi text not null,
  pemilik uuid references auth.users (id) on delete cascade,
  data jsonb not null,
  diubah timestamptz not null default now()
);

create index if not exists docs_koleksi_idx on public.docs (koleksi, pemilik);
create index if not exists docs_soal_id_idx on public.docs ((data->>'id')) where koleksi = 'soal';

create schema if not exists privat;

create or replace function privat.saya_anggota() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.anggota where lower(email) = lower(auth.jwt()->>'email'));
$$;

create or replace function privat.saya_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.anggota where lower(email) = lower(auth.jwt()->>'email') and admin);
$$;

create or replace function privat.sentuh_diubah() returns trigger
language plpgsql set search_path = public as $$ begin new.diubah = now(); return new; end $$;

drop trigger if exists docs_diubah on public.docs;
create trigger docs_diubah before update on public.docs for each row execute function privat.sentuh_diubah();

alter table public.anggota enable row level security;
alter table public.docs enable row level security;

drop policy if exists anggota_baca_diri on public.anggota;
create policy anggota_baca_diri on public.anggota for select to authenticated
  using (lower(email) = lower(auth.jwt()->>'email'));

-- Bank soal dan catatan: dibaca anggota, ditulis admin.
drop policy if exists bersama_baca on public.docs;
create policy bersama_baca on public.docs for select to authenticated
  using (koleksi in ('soal', 'catatan_update') and privat.saya_anggota());

drop policy if exists bersama_tulis on public.docs;
create policy bersama_tulis on public.docs for all to authenticated
  using (koleksi in ('soal', 'catatan_update') and privat.saya_admin())
  with check (koleksi in ('soal', 'catatan_update') and privat.saya_admin());

-- Riwayat dan sesi: hanya pemiliknya.
drop policy if exists pribadi on public.docs;
create policy pribadi on public.docs for all to authenticated
  using (koleksi in ('percobaan', 'sesi') and pemilik = (select auth.uid()) and privat.saya_anggota())
  with check (koleksi in ('percobaan', 'sesi') and pemilik = (select auth.uid()) and privat.saya_anggota()
              and path like (select auth.uid())::text || '/%');

-- Fungsi bantu hanya untuk aturan akses, tidak dibuka lewat API.
revoke all on schema privat from public;
grant usage on schema privat to authenticated;
revoke execute on all functions in schema privat from public, anon;
grant execute on function privat.saya_anggota(), privat.saya_admin() to authenticated;

-- Daftarkan akun yang boleh masuk. Ganti email bila perlu.
insert into public.anggota (email, admin) values ('muhammadinsankamil18@gmail.com', true)
  on conflict (email) do update set admin = excluded.admin;
