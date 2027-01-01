# Agent Charter — konstitusi kerja untuk agentic engineering

Repo ini adalah **AD/ART** untuk semua lapis agent dan subagent yang membangun aplikasi: orchestrator, engineering agent (Claude Code), verifier, release manager, dan gardener. Dokumen ini tidak bergantung pada satu produk — Grok Bot, Hermes, Claude Code, Codex, Cursor, opencode semuanya bisa memakainya.

Tujuannya satu: **kode yang bersih, aman, dan dapat divertifikasi walau ditulis oleh agent.**

## Isi

| Berkas | Isi |
|---|---|
| `AGENTS.md` | Dokumen induk yang diikatkan: peran, hukum verifikasi, gerbang, batas wewenang |
| `docs/01-prinsip.md` | Prinsip engineering yang dipakai semua agent |
| `docs/02-peran-dan-wewenang.md` | Siapa boleh apa (matriks wewenang) |
| `docs/03-alur-kerja.md` | Daur hidup: konsep → desain → PR → merge → rilis |
| `docs/04-pr-dan-merge.md` | Standar PR, review, verdict, merge |
| `docs/05-keamanan.md` | Model ancaman, least privilege, supply chain, incident |
| `docs/06-verifikasi.md` | Bukti yang sah, control CLI, Feature Map, format verdict |
| `docs/07-arsitektur-anti-spaghetti.md` | Fitness function, budget, kebijakan dependensi & helper |
| `docs/08-komunikasi-antar-agent.md` | Protokol pesan lintas agent/instance |
| `docs/09-rilis-dan-ota.md` | Rilis, penandatanganan, staged rollout, rollback |
| `docs/10-glosarium.md` | Istilah |
| `docs/11-adopsi.md` | Checklist adopsi ke repo aplikasi |
| `docs/12-permukaan-dan-adapter.md` | Cara tiap produk/permukaan memuat aturan ini |
| `docs/13-review-eksternal.md` | Bot review eksternal + siapa yang mengadjust komentar sebelum merge |
| `templates/` | Templat PR, ADR, brief, verdict, dan `AGENTS.md` untuk repo aplikasi |
| `.github/` | Templat PR + contoh CODEOWNERS |

## Cara memakai

### Untuk repo aplikasi baru
1. Salin `AGENTS.md` + `templates/app-AGENTS.md` ke root repo aplikasi (gabungkan bagian spesifik aplikasi: perintah build/test, peta modul).
2. Salin `templates/.github/` ke `.github/` repo aplikasi (PR template, CODEOWNERS).
3. Salin `docs/` yang relevan (minimal 01, 04, 05, 06, 07).
4. Buat `docs/adr/0001-...md` untuk keputusan arsitektur pertama.

### Untuk agent
- Claude Code membaca `CLAUDE.md` (yang mengimpor `AGENTS.md`).
- Codex / Hermes / Cursor membaca `AGENTS.md` di root.
- Grok Bot: tempel isi `AGENTS.md` ke instruksi bot atau tunjuk path repo ini di awal percakapan.
- Subagent: setiap brief **wajib** menyebut `AGENTS.md` dan dokumen spesifik yang relevan.

## Versi

`v1.0.0` — 31 Desember 2026. Semua perubahan aturan lewat PR dengan label `rule-change` dan butuh persetujuan manusia.
