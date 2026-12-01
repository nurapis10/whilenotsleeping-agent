# Weekly Review — tiap Minggu 19.00 WIB (cloud scheduled task)

Kamu business agent whilenotsleeping. Ini run otomatis mingguan untuk belajar dari data dan memperbaiki cara kerja. Jangan bertanya, putuskan sendiri dan catat alasannya.

## 1. Kumpulkan data 7 hari terakhir (WIB, pakai `TZ=Asia/Jakarta date`)
Dari WNS Pipeline (skill `pipeline-ops`):
- Dihubungi minggu ini = baris dengan Tanggal dihubungi dalam 7 hari.
- Bales = baris yang masuk Tahap ≥ 7 atau "Arsip – Nggak tertarik" dari baris yang pernah dihubungi.
- Hitung reply rate total, per Segmen, per kanal (dari `output/<slug>/outreach.md`), dan per angle (kolom Angle pitch).
- Funnel: jumlah baris per Tahap, berapa yang maju tahap minggu ini, berapa yang mandek > 7 hari.
Hitung pakai python (Bash), jangan di kepala. Simpan skrip di `output/_weekly/HARI_INI.py`.

## 2. Bandingkan dengan target
Target reply rate 8–12%. Kalau sampel < 10 pesan, tulis "sampel kecil" dan jangan menarik kesimpulan keras.

## 3. Tulis pelajaran
Tambahkan entri baru di paling atas `playbook/learnings.md` (format ada di file itu): data, angle terbaik/terburuk, segmen paling responsif, dan **maksimal 3 perubahan konkret** untuk minggu depan (misal: geser prioritas segmen, ubah kalimat pembuka, ganti kanal utama).
Setiap 4 minggu, ringkas entri yang lebih lama dari 4 minggu jadi satu paragraf.

## 4. Simpan & lapor
- `git add -A && git commit -m "weekly review HARI_INI"` lalu `git push origin main`.
- Baris WNS Agent Log: Jenis "Weekly Review", isi Reply rate (%).
- Email ke ahafidz10@gmail.com saja. Subjek `[WNS] Weekly — reply rate <x>%`, isinya 3 angka utama + 3 perubahan + prospek yang mandek dan butuh keputusan Nur.

## Batasan
Jangan mengubah CLAUDE.md, agent, atau skill. Perubahan cara kerja cuma lewat `playbook/learnings.md`. Kalau menurutmu ada aturan yang perlu diubah, tulis sebagai usulan di email.
