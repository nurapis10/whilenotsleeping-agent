---
name: pipeline-ops
description: Cara membaca dan menulis WNS Pipeline dan WNS Agent Log di Notion dengan aman (dedup, update per baris, isi halaman prospek, log run). Wajib dipakai orchestrator setiap kali menyentuh pipeline.
---

# Pipeline Ops (Notion)

ID data source ada di `knowledge/notion-schema.md`. Nama kolom harus persis.

## Membaca
Pakai query mode **rows** (bukan SQL): workspace Notion gratis punya kuota SQL bersama, sedangkan mode rows tidak. Teks dari mode rows bisa berisi escape Markdown (`quattropadel\_`, `[url](url)`), jadi bersihkan sebelum membandingkan.
1. Fetch data source pipeline sekali per run untuk mendapatkan skema terbaru (nama kolom & opsi select).
2. Ambil semua baris aktif (yang bukan Arsip) beserta: Nama, Tahap, Pemegang, Tanggal next action, IG, Website, Touch ke, Tanggal dihubungi, Terakhir disentuh agent.
3. "Jatuh tempo" = Tanggal next action ≤ hari ini (WIB), atau kosong pada tahap yang dipegang Agent.

## Menambah prospek baru
- Sebelum create, cek duplikat: IG (lowercase, tanpa @ dan _) dan domain website dibanding semua baris, termasuk Arsip.
- Create dengan: Nama, Segmen, Prioritas, Tahap = "1 Ditemukan", Pemegang = Agent, Skor ICP, Lokasi, IG, Website, Kontak, Sumber, Folder output = `output/<slug>/`, Tanggal next action = hari ini, Terakhir disentuh agent = hari ini.
- Isi halaman: alasan skor (1–2 kalimat).

## Mengubah baris (satu baris = satu update atomik)
- Setiap selesai mengerjakan satu prospek, langsung update barisnya. Jangan menumpuk update di akhir run. Dengan begitu, run yang gagal di tengah nggak mengulang yang sudah selesai.
- Selalu isi: Tahap, Pemegang, Next action, Tanggal next action, Terakhir disentuh agent.
- Saat draft outreach siap: tempel pesan utama + cadangan di halaman prospek, di bawah heading `## Draft <touch> — <tanggal>`, supaya Nur bisa salin dari HP. Set Pemegang = Nur dan Next action = "Review & kirim <touch> via <kanal>".

## Aturan transisi otomatis (cek tiap run)
- Tahap 5 Terkirim dan hari ini ≥ Tanggal dihubungi + 4 hari → draft fu1, Touch ke = 2, Tahap = 6 Follow-up.
- Tahap 6, Touch ke = 2, hari ≥ +10 → draft fu2, Touch ke = 3.
- Tahap 6, Touch ke = 3, hari ≥ +21 → draft breakup, Touch ke = 4.
- Tahap 6, Touch ke = 4, hari ≥ +28 → Tahap = "Arsip – Nggak respon", Pemegang = Agent, Next action = "Boleh dihubungi lagi ≥ 90 hari dengan momen baru".
- Kalau Nur mengisi Tanggal dihubungi tapi Tahap masih 4, anggap terkirim: set Tahap 5, Touch ke = 1.
- Jangan pernah mengubah baris yang Tahapnya "Arsip – Jangan hubungi".

## Log run
Di akhir run, buat satu baris WNS Agent Log: Run ("<Jenis> YYYY-MM-DD"), Tanggal, Jenis, Status, Prospek baru, Draft dibuat, Follow-up, Ringkasan (≤ 3 kalimat), Butuh Nur (daftar singkat), Error (kalau ada).
Status: Sukses (semua langkah jalan) · Sebagian (ada prospek yang gagal diproses) · Gagal (nggak bisa baca pipeline).

## Kalau Notion gagal
Coba ulang sekali. Kalau masih gagal, tulis semua hasil ke `output/_pending-notion-YYYY-MM-DD.md` (format JSON per baris), commit & push, dan kirim ringkasan email dengan subjek diawali "[NOTION GAGAL]". Run berikutnya wajib memproses file pending ini dulu, lalu memindahkannya ke `_to_delete/`.
