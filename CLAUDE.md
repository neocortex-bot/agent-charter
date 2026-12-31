# CLAUDE.md

@AGENTS.md

## Catatan khusus Claude Code

- Baca `AGENTS.md` dan dokumen di `docs/` yang dirujuk sebelum menulis kode.
- Gunakan plan mode untuk perubahan yang menyentuh lebih dari satu file; tulis rencana, jangan langsung patch.
- Jangan pernah menambah dependensi baru tanpa persetujuan (label `deps`).
- Jangan menambah helper/file baru sebelum memeriksa modul yang sudah ada.
- Setelah perubahan, jalankan gerbang lokal: lint, typecheck, test, fitness function, lalu bukti live.
- Laporkan hasil dengan format `VERDICT`/evidence di `docs/08-komunikasi-antar-agent.md`.
- Jangan mengubah `.github/**`, `CODEOWNERS`, `AGENTS.md`, `docs/adr/**`, atau konfigurasi CI tanpa persetujuan manusia.
