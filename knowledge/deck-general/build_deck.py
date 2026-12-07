"""Deck general whilenotsleeping (sport outreach). Build:
    python3 knowledge/deck-general/build_deck.py
Butuh skill whilenotsleeping-presentations (scripts/wns_deck.py) dan font Funnel Display + Martian Mono.
Slide personal per prospek diselipkan SETELAH cover (lihat knowledge/deck-general.md).
"""
import glob
import sys
from pathlib import Path

cands = glob.glob("/root/.claude/skills/**/whilenotsleeping-presentations/scripts", recursive=True) + \
    glob.glob(str(Path.home() / ".claude/skills/**/whilenotsleeping-presentations/scripts"), recursive=True)
sys.path.insert(0, cands[0])
from wns_deck import *  # noqa

import json

OUT = Path(__file__).resolve().parent / "wns-deck-general.pptx"
P = lambda n: str(PORTFOLIO / n)

# Mode personal: python3 build_deck.py output/<slug>/deck-personal.json output/<slug>/deck/<slug>-whilenotsleeping.pptx
# deck-personal.json = {"nama": "...", "kenapa": "1 kalimat", "dilihat": [["fakta/gap", "isi"], ... maks 4],
#                       "sumber": "url singkat", "momen": "turnamen bulanan", "ide": [["judul", "isi"], x3]}
PERSONAL = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else None
if len(sys.argv) > 2:
    OUT = Path(sys.argv[2]); OUT.parent.mkdir(parents=True, exist_ok=True)

d = WNSDeck(title="sport content & documentation")

# 1 cover
d.cover(["every rally,", "remembered."], sub="sport content & documentation · 2027",
        photo=P("run_tnt_motion.jpg"), meta="whilenotsleeping · jakarta", focus=(0.45, 0.45))

# [ slot slide personal P1–P3 ]
if PERSONAL:
    nm = PERSONAL["nama"]
    # Opsional "usulan": {"judul": [2 baris pendek], "isi": "usulan + langkah berikutnya"} -> urutan jadi
    # dilihat -> ide -> usulan (slide "made for" diganti slide usulan). Tanpa key ini urutan lama tetap.
    usulan = PERSONAL.get("usulan")
    if not usulan:
        d.statement(["made for", f"{nm.lower()}."], label=f"untuk {nm}", sub=PERSONAL["kenapa"], bg=None)
    s = d.slide(f"untuk {nm}", "what we", second="noticed.")
    d.kv(s, [tuple(x) for x in PERSONAL["dilihat"]][:4])
    d.mono(s, "sumber: " + PERSONAL.get("sumber", ""), M, BODY_BOTTOM + 0.12, 9)
    s = d.slide(f"untuk {nm}", "three ideas", second=f"for {PERSONAL['momen'].lower()}.")
    d.cards(s, [tuple(x) for x in PERSONAL["ide"]][:3], highlight=0)
    if usulan:
        d.statement(usulan["judul"], label=f"untuk {nm} · next step", sub=usulan["isi"], bg=None)

# 2 statement
d.statement(["sport moves fast.", "your content", "shouldn't lag."], label="why we exist",
            sub="komunitas dan klub kalian udah rame. tinggal ceritanya yang dibikin layak ditonton.")

# 3 founder
d.founder("nurapis.", "founder · photo, video, drone",
          "Mahasiswa manajemen FEB UI yang udah tujuh tahun motret, dari volunteer event sampai dipanggil "
          "lagi dan lagi sama klien yang sama. Sekarang bangun whilenotsleeping supaya jadi pilihan pertama, "
          "bukan cadangan.",
          facts=[("base", "Depok · Jakarta"), ("gear", "Sony A7 III · a6700 · drone"),
                 ("fokus", "sport, event, personal brand"), ("pengalaman", "7 tahun freelance")])

# 4 services
s = d.slide("what we do", "four ways", second="we show up.")
d.cards(s, [("event documentation", "Foto terkurasi, aftermovie 60–120 detik, highlight vertikal, slow-mo.", "turnamen · race · launch"),
            ("content retainer", "Produksi konten rutin tiap bulan buat IG dan TikTok klub atau komunitas.", "reels · carousel"),
            ("brand & commercial", "Video pendek ala brand sport untuk kampanye, sponsor, dan atlet.", "sponsor ready"),
            ("marketing plan", "Diagnosis, umbrella campaign, strategi per funnel, KPI. Lalu kami yang eksekusi.", "end-to-end")],
        highlight=3)

# 5 section
d.section(1, "selected work.", sub="lari, sepeda, event. semua dari kamera kami sendiri.",
          photo=P("run_tnt_group.jpg"), focus=(0.5, 0.45))

# 6 cinema
d.cinema(P("run_tnt_ghost.jpg"), "tnt morning run.", meta="tnt run club · documentation")

# 7 mosaic
d.mosaic("selected work", "in motion.", [
    (P("ride_pik_panning.jpg"), "night ride · pik"),
    (P("narendro_moto.jpg"), "narendro running club"),
    (P("ride_night_flash.jpg"), "rider · flash"),
])

# 8 names
s = d.slide("trusted by", "people who", second="came back.")
d.names(s, ["TNT run club", "Narendro running club", "Tens Coffee x Toko Matcha", "ILUNI FEB UI",
            "Emir Parengkuan", "Bevan Pramudito", "Sidang terbuka Dr. Boby"], size=38)

# 9 padel / what we'd shoot
s = d.slide("for your club", "what we'd shoot", second="at your courts.")
d.doodle_row(s, "padel", [
    ("raket", "rally reels", "Rally terbaik tiap sesi, siap posting."),
    ("pemain", "people stories", "Member dan coach yang bikin klub hidup."),
    ("lapangan", "venue film", "Film pendek yang bikin orang booking."),
    ("bola", "tournament day", "Aftermovie, podium, highlight match."),
])

# 10 process (dark)
s = d.slide("how we work", "from brief", second="to results.", dark=True)
d.steps(s, [("h-14", "brief & shot list", "Tujuan, momen penting, output yang dibutuhkan."),
            ("hari h", "shoot", "Foto, video, drone. Gear cadangan selalu dibawa."),
            ("h+3 – h+7", "kurasi & edit", "Kurasi, retouch, aftermovie, revisi dua kali."),
            ("h+7 · h+30", "delivery & kpi", "File di Drive, plus laporan angka hasilnya.")])

# 11 packages (no price until rate card is set)
s = d.slide("packages", "pick a starting", second="point.")
d.rows(s, [("event documentation", "Satu event: foto terkurasi, aftermovie, highlight vertikal.", "by scope"),
           ("monthly content", "Retainer bulanan: batch shoot + reels + carousel.", "by scope"),
           ("plan + production", "Marketing plan end-to-end, lalu kami produksi kontennya.", "by scope"),
           ("drone add-on", "Footage udara venue atau event, kalau lokasinya mengizinkan.", "add-on")])

# 12 closing
d.closing(["let's make something", "worth staying up for."],
          contacts=[("instagram", "@whilenotsleeping"), ("tiktok", "@whilenotsleeping"),
                    ("email", "ahafidz10@gmail.com"), ("whatsapp", "0812 2439 0860")],
          cutout="cyclist_pik")

d.save(str(OUT))
print("saved", OUT)
