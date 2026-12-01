---
name: pricing-model
description: Metode menyusun usulan rate card dan quotation whilenotsleeping (benchmark pasar, biaya pokok, 3 tier, margin ≥40%, termin, proyeksi cashflow). Pakai setiap kali menghitung harga atau proyeksi project.
---

# Pricing Model

## A. Usulan rate card (`output/_rate-card-usulan.md`)
1. **Benchmark pasar Jabodetabek**, minimal 5 sumber ber-URL: marketplace jasa (Sribu, Fiverr lokal), vendor dokumentasi event, fotografer event lari (per-foto ~Rp50rb di event lari, kumparan 2025), studio konten sport. Catat apa yang termasuk di tiap harga.
2. **Biaya pokok per hari produksi**: transport, makan, crew tambahan (second shooter/editor), sewa alat yang nggak dimiliki, storage, depresiasi alat, jam editing (aftermovie 60–120 detik ≈ 8–16 jam).
3. **Nilai waktu Nur**: tarif per jam minimum yang masuk akal untuk lead creative. Tulis asumsinya.
4. **3 tier per lini layanan** (lihat `knowledge/services.md`):
   - Basic: inti saja.
   - Signature: yang paling direkomendasikan (anchor).
   - Full Story: lengkap + drone + konten sponsor.
5. Harga = biaya pokok / (1 − margin target 0,45), dibulatkan ke Rp50.000 terdekat, lalu dicek terhadap rentang benchmark.
6. Tandai: **"USULAN — perlu approval Nur"**.

## B. Quotation project
- Line item mengikuti scope plan. Diskon bundling marketing plan + retainer maksimal 10%.
- Termin default: DP 50% saat konfirmasi, pelunasan 50% saat delivery. Retainer: bayar di awal bulan.
- Berlaku 14 hari. Revisi 2x. File mentah tidak termasuk kecuali disepakati.

## C. Proyeksi project
Hitung dengan python dan simpan skripnya:
- Pendapatan, biaya langsung per item, margin kotor Rp & %.
- Cashflow mingguan: kapan uang masuk (termin) vs kapan biaya keluar (crew, transport).
- Titik impas (berapa % scope yang bisa dipotong sebelum rugi).
- Risiko: overtime, revisi tambahan, cuaca (event outdoor).
