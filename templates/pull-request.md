## Why

<Masalah/tujuan dalam satu paragraf. Tautkan issue.>

## What

<Perubahan yang dilakukan, satu perubahan logis.>

## Evidence

- SHA: `<head sha>`
- `<perintah>` → exit 0, `<ringkasan>`
- screenshot/snapshot: `<path>`
- metrik: `<nama>` baseline `<x>` → `<y>`

## Risk

<Rendah/sedang/tinggi. Area yang tersentuh: arsitektur / DB / auth / dependensi / UI.>

## Rollback

<Cara membatalkan: revert commit / flag / manifest.>

## Checklist

- [ ] Lint, typecheck, fitness, test, build lulus
- [ ] Bukti live ada (control CLI/screenshot/log)
- [ ] Tidak ada rahasia baru
- [ ] Tidak ada dependensi baru (atau label `deps` + persetujuan)
- [ ] Memeriksa helper/modul yang sudah ada sebelum membuat baru
- [ ] Peta/ADR/Feature Map diperbarui bila perlu
- [ ] Label risiko benar (`needs-human`, `security`, `breaking`, …)
