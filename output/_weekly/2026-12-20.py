"""Weekly Review 2026-12-20 (WIB) — whilenotsleeping agent.

SUMBER DATA: Notion WNS Pipeline TIDAK bisa dibaca (404 object_not_found, connector
masih di workspace Socles; hari ke-18 berturut-turut, dicek ulang run ini 2x).
State direkonstruksi dari repo: output/_pending-notion-2026-12-04..20.md + output/<slug>/.
Gmail 7 hari (dicek run ini): 0 email keluar ke selain diri sendiri, 0 email masuk
dari prospek, 0 balasan Nur di thread [WNS] (semua email ringkasan + weekly 13-20 Des UNREAD; Nur aktif di Gmail untuk email lain, mis. 18 Des).
Kolom yang diisi Nur (Tanggal dihubungi, Tahap 5+) cuma ada di Notion -> None.

Jalankan: python3 output/_weekly/2026-12-20.py
"""
from collections import Counter
from datetime import date

HARI_INI = date(2026, 12, 20)
AWAL_MINGGU = date(2026, 12, 14)  # 7 hari: 14-20 Des

# (nama, segmen, tahap, pemegang, masuk_pipeline, masuk_tahap_sekarang, tahap_awal_minggu,
#  tanggal_dihubungi, kanal_first, angle, bales)
P = [
    ("Cak Investment Club Padel", "Padel", 4, "Nur", date(2026,12,2), date(2026,12,2), 4, None, "WA", "repeat order + upgrade", None),
    ("Smash Padel Simatupang", "Padel", 4, "Nur", date(2026,12,2), date(2026,12,2), 4, None, "WA", "gap fasilitas + bukti karya", None),
    ("Quattro Padel", "Padel", 2, "Agent", date(2026,12,2), date(2026,12,2), 2, None, None, "community home", None),
    ("RESET Social Club", "Padel", 4, "Nur", date(2026,12,2), date(2026,12,5), 4, None, "DM IG", "event berulang (turnamen)", None),
    ("Viva Sports Club Permata Hijau", "Padel", 4, "Nur", date(2026,12,3), date(2026,12,3), 4, None, "Email", "momen bertanggal (grand opening)", None),
    ("Padel Pro Kemang", "Padel", 4, "Nur", date(2026,12,2), date(2026,12,6), 4, None, "WA", "gap turnamen + 3 ide gratis", None),
    ("BAS Padel Club", "Padel", 4, "Nur", date(2026,12,2), date(2026,12,6), 4, None, "DM IG", "gap turnamen + 3 ide gratis", None),
    ("Padel At Alley (Kota Peruri)", "Padel", 3, "Agent", date(2026,12,2), date(2026,12,6), 3, None, None, "-", None),
    ("Jakarta One Running Series (Jakut 2027)", "Event Lari", 4, "Nur", date(2026,12,3), date(2026,12,5), 4, None, "Email", "momen bertanggal (doc partner)", None),
    ("Indonesia Women Half Marathon 2027", "Event Lari", 4, "Nur", date(2026,12,3), date(2026,12,5), 4, None, "WA", "momen bertanggal (doc partner)", None),
    ("Gandaria City Padel", "Padel", 4, "Nur", date(2026,12,4), date(2026,12,6), 4, None, "Email", "sesi percontohan", None),
    ("Lintas Sentul 2027", "Event Lari", 4, "Nur", date(2026,12,4), date(2026,12,8), 4, None, "DM IG", "momen bertanggal (doc partner)", None),
    ("Racquet Padel Club", "Padel", 3, "Agent", date(2026,12,5), date(2026,12,9), 3, None, None, "paket konten 2 venue", None),
    ("Social Padel House", "Padel", 3, "Agent", date(2026,12,5), date(2026,12,9), 3, None, None, "dokumentasi event komunitas", None),
    ("HOKA Run Club Indonesia", "Run Club", 3, "Agent", date(2026,12,7), date(2026,12,10), 3, None, None, "trial dokumentasi 1 sesi", None),
]

def pct(a, b):
    return None if b == 0 else round(100 * a / b, 1)

dihubungi = [p for p in P if p[7] and AWAL_MINGGU <= p[7] <= HARI_INI]
bales = [p for p in dihubungi if p[10]]
print("=== REPLY RATE ===")
print(f"Dihubungi minggu ini (tercatat): {len(dihubungi)}  Bales: {len(bales)}  Reply rate: {pct(len(bales), len(dihubungi))}")
for key, idx in (("Segmen", 1), ("Kanal", 8), ("Angle", 9)):
    c, r = Counter(), Counter()
    for p in dihubungi:
        c[p[idx]] += 1; r[p[idx]] += bool(p[10])
    print(f"Per {key}:", {k: f"{r[k]}/{c[k]}" for k in c} or "tidak ada data")
print("Sampel kecil (<10 pesan):", len(dihubungi) < 10)

print("\n=== FUNNEL (tahap terakhir yang diketahui) ===")
for t, n in sorted(Counter(p[2] for p in P).items()):
    print(f"Tahap {t}: {n}")
print("Stok tahap 1-4:", sum(1 <= p[2] <= 4 for p in P), "/ target 15")
print("Segmen:", dict(Counter(p[1] for p in P)))
print("Prospek masuk minggu ini:", sum(p[4] >= AWAL_MINGGU for p in P))

maju = [p for p in P if p[2] > p[6]]
print("\nMaju tahap minggu ini:", len(maju), [(p[0], p[6], p[2]) for p in maju])
mandek = sorted([(p[0], p[2], p[3], (HARI_INI - p[5]).days) for p in P if (HARI_INI - p[5]).days > 7], key=lambda x: -x[3])
print("Mandek > 7 hari:", len(mandek))
for m in mandek: print("  ", m)
t4 = [p for p in P if p[2] == 4]
print("Draft > 21 hari (basi):", [p[0] for p in P if p[2]==4 and (HARI_INI-p[5]).days>21], "| jadi basi s/d 27 Des:", [p[0] for p in P if p[2]==4 and (date(2026,12,27)-p[5]).days>21])
print("\nAntrean Tahap 4 (Pemegang Nur):", len(t4), "| umur rata-rata draft:", round(sum((HARI_INI - p[5]).days for p in t4) / len(t4), 1), "hari")
print("  per kanal:", dict(Counter(p[8] for p in t4)), "| per segmen:", dict(Counter(p[1] for p in t4)))
print("\nEmail [WNS] 13-20 Des terkirim: 8 (7 harian + 1 weekly), dibuka: 0 (UNREAD), dibalas: 0")
