# 11 — Adopsi ke Repo Aplikasi (checklist)

1. `git init` repo aplikasi; salin `AGENTS.md`, `CLAUDE.md`, `docs/01..07,11`, `templates/` → `.github/`.
2. Tulis `AGENTS.md` aplikasi (perintah, peta modul, aturan domain, area sensitif).
3. Buat `docs/adr/0001-stack-dan-batasan.md`.
4. Isi `docs/architecture.md` (peta modul + aturan impor).
5. Pasang gerbang: lint, typecheck, fitness, jscpd, knip, test, build, secret scan, dependency audit, SAST, sonar.
6. Aktifkan branch protection: PR wajib, status check wajib, review wajib, conversation resolve, larang force-push, linear history.
7. Isi CODEOWNERS untuk area sensitif.
8. Buat control CLI (`scripts/control.*`) + `docs/features/README.md`.
9. Uji satu PR dummy: verifikasi verdict + merge hanya setelah evidence.
10. Pasang cron gardener (peta, kode mati, ratchet) dan watchdog rilis.
11. Catat semua keputusan baru sebagai ADR, bukan di chat.
