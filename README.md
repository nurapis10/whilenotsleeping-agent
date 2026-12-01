# whilenotsleeping-agent

Agent Claude Code yang jalan sendiri tiap hari buat whilenotsleeping: cari prospek sport (padel, run club, event lari), riset, nulis draft outreach, nyiapin pitch, quotation, rencana produksi, dan laporan KPI. Semua data ada di Notion dan kelihatan di dashboard **WNS Command Center**.

## Isi repo
| Path | Fungsi |
|---|---|
| `CLAUDE.md` | Otak bisnis: siapa kita, loop kerja, tahap pipeline, guardrails |
| `.claude/agents/` | 8 spesialis: prospector, researcher, ig-auditor, outreach-writer, strategist, deck-builder, pricing-analyst, delivery-kpi |
| `.claude/skills/` | 7 playbook: prospect-scoring, content-gap-audit, outreach-sequence, marketing-plan, pricing-model, kpi-report, pipeline-ops |
| `knowledge/` | Brand, layanan, ICP, portofolio, rate card, sumber prospek, skema Notion |
| `schedules/` | Prompt 3 jadwal: morning-run, weekly-review, ig-check |
| `playbook/learnings.md` | Hasil belajar mingguan |
| `output/<slug>/` | Semua hasil kerja per prospek |
| `scripts/validate.py` | Cek struktur repo (`python3 scripts/validate.py`) |

## Jadwal
| Nama | Di mana | Kapan | Prompt |
|---|---|---|---|
| WNS Morning Run | Cloud | Tiap hari 06.00 WIB | isi `schedules/morning-run.md` |
| WNS Weekly Review | Cloud | Minggu 19.00 WIB | isi `schedules/weekly-review.md` |
| WNS IG Check | Laptop (Claude Desktop) | Tiap hari 20.00 WIB | isi `schedules/ig-check.md` |

## Setup (sekali)
1. **Notion**: connector Notion di claude.ai harus login ke akun Notion whilenotsleeping (bukan Socles). Database WNS Pipeline + WNS Agent Log, dan ID-nya ditulis di `knowledge/notion-schema.md`.
2. **GitHub**: login GitHub, buat repo private `whilenotsleeping-agent`, connect GitHub di Claude (claude.ai → Settings → Connectors / Claude Code → GitHub), lalu push repo ini.
3. **Cloud tasks** (claude.ai/code → Scheduled → New task):
   - Repository: `whilenotsleeping-agent`.
   - Connectors: Notion + Gmail saja (hapus yang lain).
   - Prompt: tempel isi file `schedules/...`.
   - Jadwal: Custom cron `CRON_TZ=Asia/Jakarta 0 6 * * *` (Morning) dan `CRON_TZ=Asia/Jakarta 0 19 * * 0` (Weekly). Kalau form cuma terima UTC: `0 23 * * *` dan `0 12 * * 0`.
   - Klik **Run now** sekali, lalu cek hasilnya.
   - Kalau riset web gagal karena jaringan dibatasi: edit environment → Network access **Full**.
4. **Desktop task** (Claude Desktop → Code → Scheduled → New task → Only on this computer):
   - Folder: clone repo ini di laptop.
   - Prompt: isi `schedules/ig-check.md`, Daily 20.00.
   - Chrome harus jalan dengan ekstensi Claude in Chrome dan sudah login Instagram.
   - Settings → nyalakan **Keep computer awake**.
   - Klik **Run now** sekali dan pilih "always allow" untuk izin yang muncul.

## Yang selalu jadi tugas Nur
- Review & kirim draft (halaman Notion prospek), lalu ubah Tahap ke **5 Terkirim** dan isi **Tanggal dihubungi**.
- Kalau prospek bales: Tahap **7 Bales/Meeting** + tulis inti balasannya di Catatan.
- Minta harga: Tahap **9 Quotation siap**, Pemegang Agent.
- Deal / Produksi / Delivered: ubah Tahap sesuai keadaan.
- Isi `knowledge/rate-card.md` begitu harga disetujui, dan tambah link karya lari di `knowledge/portfolio.md`.
