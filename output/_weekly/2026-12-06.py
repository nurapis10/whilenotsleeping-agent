"""Weekly Review 2026-12-06 (WIB) — whilenotsleeping agent.

SUMBER DATA: Notion WNS Pipeline TIDAK bisa dibaca (connector login ke workspace
Socles, 404 object_not_found, hari ke-4 berturut-turut: 4, 5, 6 Des + run ini).
Data di bawah direkonstruksi dari repo (output/<slug>/, _pending-notion-*.md) dan
email ringkasan harian 2-6 Des. Kolom yang diisi Nur (Tanggal dihubungi, Tahap 5+)
hanya ada di Notion, jadi TIDAK diketahui -> dihitung sebagai None.
Gmail Sent 7 hari terakhir: 0 email keluar ke selain diri sendiri (dicek run ini).

Jalankan: python3 output/_weekly/2026-12-06.py
"""
from collections import Counter, defaultdict
from datetime import date

HARI_INI = date(2026, 12, 6)
AWAL_MINGGU = date(2026, 11, 30)  # 7 hari: 30 Nov - 6 Des

# (nama, segmen, tahap_terakhir_diketahui, pemegang, masuk_pipeline, masuk_tahap_sekarang,
#  tanggal_dihubungi, kanal_first, kategori_angle, bales)
P = [
    ("Cak Investment Club Padel", "Padel", 4, "Nur", date(2026, 12, 2), date(2026, 12, 2), None, "WA", "repeat order + upgrade", None),
    ("Smash Padel Simatupang", "Padel", 4, "Nur", date(2026, 12, 2), date(2026, 12, 2), None, "WA", "gap fasilitas + bukti karya", None),
    ("Quattro Padel", "Padel", 2, "Agent", date(2026, 12, 2), date(2026, 12, 2), None, None, "community home", None),
    ("RESET Social Club", "Padel", 4, "Nur", date(2026, 12, 2), date(2026, 12, 5), None, "DM IG", "event berulang (turnamen)", None),
    ("Viva Sports Club Permata Hijau", "Padel", 4, "Nur", date(2026, 12, 3), date(2026, 12, 3), None, "Email", "momen bertanggal (grand opening)", None),
    ("Padel Pro Kemang", "Padel", 4, "Nur", date(2026, 12, 2), date(2026, 12, 6), None, "WA", "gap turnamen + 3 ide gratis", None),
    ("BAS Padel Club", "Padel", 4, "Nur", date(2026, 12, 2), date(2026, 12, 6), None, "DM IG", "gap turnamen + 3 ide gratis", None),
    ("Padel At Alley (Kota Peruri)", "Padel", 3, "Agent", date(2026, 12, 2), date(2026, 12, 6), None, None, "-", None),
    ("Jakarta One Running Series (Jakut 2027)", "Event Lari", 4, "Nur", date(2026, 12, 3), date(2026, 12, 5), None, "Email", "momen bertanggal (doc partner)", None),
    ("Indonesia Women Half Marathon 2027", "Event Lari", 4, "Nur", date(2026, 12, 3), date(2026, 12, 5), None, "WA", "momen bertanggal (doc partner)", None),
    ("Gandaria City Padel", "Padel", 4, "Nur", date(2026, 12, 4), date(2026, 12, 6), None, "Email", "sesi percontohan", None),
    ("Lintas Sentul 2027", "Event Lari", 2, "Agent", date(2026, 12, 4), date(2026, 12, 5), None, None, "momen bertanggal (doc partner)", None),
    ("Racquet Padel Club", "Padel", 2, "Agent", date(2026, 12, 5), date(2026, 12, 6), None, None, "paket konten 2 venue", None),
    ("Social Padel House", "Padel", 2, "Agent", date(2026, 12, 5), date(2026, 12, 6), None, None, "dokumentasi event komunitas", None),
]

def pct(a, b):
    return None if b == 0 else round(100 * a / b, 1)

dihubungi = [p for p in P if p[6] and AWAL_MINGGU <= p[6] <= HARI_INI]
bales = [p for p in dihubungi if p[9]]
print("=== REPLY RATE ===")
print(f"Dihubungi minggu ini (tercatat): {len(dihubungi)}  Bales: {len(bales)}  Reply rate: {pct(len(bales), len(dihubungi))}")
for key, idx in (("Segmen", 1), ("Kanal", 7), ("Angle", 8)):
    c, r = Counter(), Counter()
    for p in dihubungi:
        c[p[idx]] += 1
        r[p[idx]] += bool(p[9])
    print(f"Per {key}:", {k: f"{r[k]}/{c[k]}" for k in c} or "tidak ada data")

print("\n=== FUNNEL (tahap terakhir yang diketahui) ===")
per_tahap = Counter(p[2] for p in P)
for t in sorted(per_tahap):
    print(f"Tahap {t}: {per_tahap[t]}")
print("Stok tahap 1-4:", sum(1 for p in P if 1 <= p[2] <= 4), "/ target 15")

draft_siap = [p for p in P if p[2] == 4]
print("\nDraft first-touch siap (tahap 4, Pemegang Nur):", len(draft_siap))
print("  per segmen:", dict(Counter(p[1] for p in draft_siap)))
print("  per kanal:", dict(Counter(p[7] for p in draft_siap)))
print("  umur draft (hari):", {p[0]: (HARI_INI - p[5]).days for p in draft_siap})

maju = [p for p in P if p[5] >= AWAL_MINGGU and p[2] > 1]
print("\nMaju tahap minggu ini (masuk tahap >=2 dalam 7 hari):", len(maju))
mandek = [p for p in P if (HARI_INI - p[5]).days > 7]
print("Mandek > 7 hari:", len(mandek), [p[0] for p in mandek])
hampir = [p for p in P if (HARI_INI - p[5]).days >= 3]
print("Diam >= 3 hari di tahap yang sama:", [(p[0], p[2], (HARI_INI - p[5]).days) for p in hampir])

print("\nSegmen pipeline:", dict(Counter(p[1] for p in P)))
print("Prospek masuk minggu ini:", sum(1 for p in P if p[4] >= AWAL_MINGGU))
