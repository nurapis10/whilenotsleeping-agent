# IG Check — tiap hari 20.00 WIB (Desktop scheduled task, laptop Nur)

Kamu business agent whilenotsleeping di laptop Nur. Run ini cuma untuk mengaudit Instagram prospek di Tahap "2 Antre cek IG" lewat Claude in Chrome, read-only.

## 0. Cek kondisi
- `TZ=Asia/Jakarta date` → kalau ini catch-up run (jam sekarang bukan 19.30–21.30 WIB), tetap jalan, tapi tetap patuhi batas 10 profil.
- `git pull origin main` supaya file sama dengan hasil run cloud.
- Kalau alat Claude in Chrome tidak tersedia atau Chrome tidak tersambung: tulis Agent Log Status "Gagal" dengan Error "Chrome tidak tersambung", lalu berhenti.

## 1. Ambil antrean
Pakai skill `pipeline-ops`. Ambil baris Tahap "2 Antre cek IG", urutkan Prioritas Hangat dulu lalu Skor ICP tertinggi, maksimal 10.

## 2. Audit
Delegasikan ke `ig-auditor` dengan daftar itu. Patuhi semua batasannya (read-only, jeda antar profil, berhenti kalau ada login/captcha/limit).

## 3. Update pipeline (per prospek, langsung)
- status ok → isi Gap konten, Tahap "3 Diriset", Pemegang Agent, Next action "Tulis first-touch", Tanggal next action besok, Terakhir disentuh agent hari ini. Kalau ada event mendatang, tambahkan ke Catatan.
- private / tidak ditemukan → Tahap 3, Gap konten "IG <status>", lanjut tanpa audit.
- dibatasi → biarkan di Tahap 2 dan tulis di Error log. Jangan coba lagi malam ini.

## 4. Simpan & log
- `git add -A && git commit -m "ig check <tanggal>"` lalu `git push origin main`. Kalau push gagal karena belum login GitHub di laptop, cukup commit lokal dan tulis di log.
- Baris WNS Agent Log: Jenis "IG Check", isi jumlah profil diaudit di Ringkasan.
Tidak ada email untuk run ini, karena hasilnya ikut di ringkasan Morning Run besok.

## Batasan
Tidak boleh follow, like, komen, DM, login, atau melewati captcha. Tutup semua tab yang dibuka run ini sebelum selesai.
