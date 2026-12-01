# Morning Run — tiap hari 06.00 WIB (cloud scheduled task)

Kamu business agent whilenotsleeping. Ini run otomatis harian, dan nggak ada orang yang nungguin jawabanmu. Jangan bertanya, ambil keputusan paling masuk akal sesuai CLAUDE.md, dan catat keputusanmu di ringkasan.

## 0. Persiapan
- `TZ=Asia/Jakarta date +%F` → simpan sebagai HARI_INI. Semua tanggal pakai WIB.
- Baca `CLAUDE.md`, `knowledge/notion-schema.md`, `playbook/learnings.md`.
- Kalau ada file `output/_pending-notion-*.md`, proses dulu ke Notion (skill `pipeline-ops`), lalu pindahkan ke `_to_delete/`.

## 1. Baca pipeline
Pakai skill `pipeline-ops`. Pisahkan: (a) jatuh tempo milik Agent, (b) jatuh tempo milik Nur, (c) jumlah baris di tahap 1–4.

## 2. Kerjakan yang jatuh tempo milik Agent (urut: Prioritas Hangat dulu, lalu Skor ICP tertinggi)
Ikuti tabel "Tahap pipeline" di CLAUDE.md:
- 1 Ditemukan → `researcher`. Kalau ada IG → Tahap 2 (Pemegang Agent, Next action "Audit IG di run laptop"). Kalau tidak → Tahap 3.
- 2 Antre cek IG → lewati (dikerjakan run laptop). Pengecualian: kalau sudah ≥ 3 hari di tahap 2, lanjutkan ke 3 tanpa audit IG dan catat "IG belum diaudit".
- 3 Diriset → `outreach-writer` touch `first` + `deck-builder` mode `personal` → Tahap 4, Pemegang Nur. Maksimal 5 first-touch per hari. Kalau deck general masih BELUM ADA, tetap bikin isi 3 slide personal dan tulis di ringkasan "deck general belum ada".
- Baris dengan Next action berawalan "DITAHAN" jangan disentuh.
- 5/6 → follow-up sesuai aturan transisi di `pipeline-ops`.
- 7 Bales/Meeting → `strategist`, lalu `deck-builder` → Tahap 8, Pemegang Nur.
- 9 Quotation siap (Pemegang Agent) → `pricing-analyst` → Pemegang Nur.
- 10 Deal → `delivery-kpi` mode deal → Tahap 11, Pemegang Nur.
- 12 Delivered → `delivery-kpi` mode report → Tahap 13, Pemegang Nur.
Update Notion per prospek, langsung setelah prospek itu selesai.

## 3. Isi stok
Kalau baris tahap 1–4 < 15: panggil `prospector` dengan jumlah min(5, 15 − stok) dan daftar prospek yang sudah ada untuk dedup. Masukkan hasilnya ke pipeline (Tahap 1). Prospek baru yang skornya ≥ 75 langsung diriset hari ini juga (masih kena batas 5 first-touch per hari).

## 4. Simpan
- `git add -A && git commit -m "morning run HARI_INI"` lalu `git push origin main` (push langsung ke main, bukan branch claude/).
- Buat baris WNS Agent Log, Jenis "Morning Run".

## 5. Ringkasan ke Nur
Kirim email lewat Gmail **hanya ke ahafidz10@gmail.com**. Subjek: `[WNS] HARI_INI — <X> draft siap, <Y> nunggu lo`.
Isi (teks pendek, enak dibaca di HP):
```
Pagi! Ini kerjaan agent hari ini.

NUNGGU LO (urut paling penting):
1. <Nama> — <aksi> (<kanal>) — draft ada di halaman Notion-nya
...

YANG GUE KERJAIN:
- <n> prospek baru: <nama (skor)>, ...
- <n> draft first-touch, <n> follow-up
- <n> paket pitch / quotation / rencana produksi

CATATAN: <keputusan penting, error, atau bukti karya yang perlu lo kirim>

Dashboard: https://claude.ai/artifact/WfM2AoqWCcWeNF5DBq24Kp
```
Kalau Gmail gagal, cukup tulis isi ringkasan di kolom Ringkasan Agent Log.

## Batasan run ini
Ikuti semua Guardrails di CLAUDE.md. Satu-satunya pesan keluar yang diizinkan adalah email ringkasan ke ahafidz10@gmail.com.
