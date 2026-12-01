# Skema Notion (WNS)

Database dibuat di workspace Notion milik whilenotsleeping (BUKAN workspace Socles).

- Parent page: whilenotsleeping HQ — {{NOTION_HQ_PAGE}}
- WNS Pipeline data source: {{NOTION_PIPELINE_DS}}
- WNS Agent Log data source: {{NOTION_LOG_DS}}

## WNS Pipeline — kolom (nama persis, jangan diubah)
| Kolom | Tipe | Isi |
|---|---|---|
| Nama | title | Nama resmi klub/komunitas/event |
| Segmen | select | Padel · Run Club · Event Lari · Brand Sport · Lainnya |
| Prioritas | select | Hangat · Normal · Dingin |
| Tahap | select | 1 Ditemukan · 2 Antre cek IG · 3 Diriset · 4 Draft siap · 5 Terkirim · 6 Follow-up · 7 Bales/Meeting · 8 Pitch siap · 9 Quotation siap · 10 Deal · 11 Produksi · 12 Delivered · 13 Laporan KPI siap · Arsip – Nggak respon · Arsip – Nggak tertarik · Arsip – Jangan hubungi |
| Pemegang | select | Agent · Nur |
| Next action | text | Satu kalimat langkah berikutnya |
| Tanggal next action | date | |
| Skor ICP | number | 0–100 (skill prospect-scoring) |
| Lokasi | text | Area, kota |
| IG | text | handle tanpa @ |
| Website | url | |
| Kontak | text | email/WA bisnis publik + nama PIC kalau ada |
| Sumber | text | URL tempat prospek ditemukan |
| Angle pitch | text | Satu kalimat angle utama |
| Gap konten | text | Ringkasan audit IG/konten |
| Touch ke | number | 0 sebelum dihubungi; 1 first-touch; 2–4 follow-up |
| Tanggal dihubungi | date | Diisi Nur saat kirim first-touch |
| Estimasi nilai | number | IDR, diisi setelah ada rate card / quotation |
| Folder output | text | `output/<slug>/` |
| Terakhir disentuh agent | date | Diisi tiap agent mengubah baris |
| Catatan | text | Bebas |

Isi halaman (page body) tiap prospek: brief ringkas + semua draft pesan yang siap disalin Nur dari HP.

## WNS Agent Log — kolom
| Kolom | Tipe |
|---|---|
| Run | title (mis. "Morning Run 2026-12-02") |
| Tanggal | date |
| Jenis | select: Morning Run · IG Check · Weekly Review · Manual |
| Status | select: Sukses · Sebagian · Gagal |
| Prospek baru | number |
| Draft dibuat | number |
| Follow-up | number |
| Reply rate (%) | number (khusus Weekly Review) |
| Ringkasan | text |
| Butuh Nur | text |
| Error | text |
