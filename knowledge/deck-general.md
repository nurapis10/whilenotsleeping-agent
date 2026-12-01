# Deck General whilenotsleeping

STATUS: BELUM ADA — Nur yang menyusun (atau minta dibuatkan). Lokasi file final: `knowledge/deck-general/` (PDF + sumber yang bisa diedit: .pptx atau link Claude Slides).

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
Tiga slide yang diselipkan **sebelum** slide 2 deck general:
- P1 "Untuk <Nama Prospek>": cover personal dengan logo prospek (warna asli) + satu kalimat kenapa kami menghubungi.
- P2 "Yang kami lihat": gap konten spesifik dari brief/audit IG, plus 1 fakta ber-sumber tentang mereka.
- P3 "3 ide untuk <momen mereka>": tiga ide konten konkret (format + hook + kanal).
Hasilnya: `output/<slug>/deck-personal.md` (isi 3 slide), dan kalau sumber deck general sudah ada, file gabungan `output/<slug>/deck/<slug>-whilenotsleeping.pdf`.
