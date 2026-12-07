# Deck General whilenotsleeping

STATUS: AKTIF v1 (2 Des 2026), dibangun dengan skill whilenotsleeping-presentations.
- File: `knowledge/deck-general/wns-deck-general.pptx` (12 slide).
- Sumber: `knowledge/deck-general/build_deck.py`.
- Placeholder yang masih menunggu Nur: foto portrait Nurapis (slide founder), dan foto padel (belum ada di portofolio).

## Konsep (keputusan Nur, 2 Des 2026)
Satu deck umum yang bisa langsung dikirim ke semua prospek. Agent cuma menambahkan **lapisan personal** di depan deck itu untuk tiap prospek, bukan bikin deck baru dari nol.

## Struktur deck general (8–10 slide)
1. Cover: whilenotsleeping — Cinematic Memories, Timeless Stories.
2. Siapa kami: Nurapis + "From Alternative to First Choice".
3. Masalah yang kami selesaikan untuk klub & komunitas sport.
4. Layanan: Event Documentation · Content Retainer · Brand/Commercial · Marketing Plan · Drone.
5–7. Bukti karya: padel, event lari, komersial (foto asli, bukan ilustrasi).
8. Cara kerja: brief → shoot → kurasi → delivery → laporan KPI.
9. Paket (tanpa harga sampai rate card AKTIF; tulis "harga menyesuaikan scope").
10. Kontak & CTA.

## Lapisan personal per prospek (dibuat `deck-builder` mode `personal`)
Tiga slide yang diselipkan **tepat setelah cover**:
- P1 "Untuk <Nama Prospek>": cover personal dengan logo prospek (warna asli) + satu kalimat kenapa kami menghubungi.
- P2 "Yang kami lihat": gap konten spesifik dari brief/audit IG, plus 1 fakta ber-sumber tentang mereka.
- P3 "3 ide untuk <momen mereka>": tiga ide konten konkret (format + hook + kanal).
Cara bikin:
1. Tulis `output/<slug>/deck-personal.json`:
   `{"nama", "kenapa" (1 kalimat), "dilihat": [[label, isi] x2–4], "sumber", "momen", "ide": [[judul huruf kecil, isi ≤ 15 kata] x3]}`
   Opsional: `"usulan": {"judul": [2 baris pendek], "isi": "usulan + langkah berikutnya"}` → urutan jadi dilihat → ide → usulan (slide "made for" diganti). `"catatan"` boleh diisi untuk hal belum terverifikasi (tidak dirender). Contoh: `output/lintas-sentul-2027/`.
2. Jalankan `python3 knowledge/deck-general/build_deck.py output/<slug>/deck-personal.json output/<slug>/deck/<slug>-whilenotsleeping.pptx`.
3. Ekspor PDF: `soffice --headless --convert-to pdf --outdir output/<slug>/deck output/<slug>/deck/<slug>-whilenotsleeping.pptx`.
Contoh jadi: `output/smash-padel-simatupang/`.
