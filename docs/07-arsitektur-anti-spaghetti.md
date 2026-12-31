# 07 — Arsitektur dan Anti-Spaghetti

## Tujuan
Mencegah kode membusuk saat banyak perubahan ditulis agent: duplikasi, helper acak, dependensi tak terkendali, siklus antar modul, kompleksitas menumpuk.

## Fitness function (wajib di CI)
| Keluarga | Alat (TS / Python / JVM) | Aturan |
|---|---|---|
| Arah & layer dependensi | dependency-cruiser / import-linter / ArchUnit | `clients/` tidak impor `services/`; `domain` tidak impor `infra` |
| Siklus | dependency-cruiser `circular` / import-linter `layers` | nol siklus |
| Budget kompleksitas | ESLint `complexity, max-depth, max-params` / Ruff `C901, PLR0912, PLR0913, PLR0915` | mulai dari nilai terburuk sekarang, turunkan bertahap |
| Duplikasi | `jscpd --fail-on-new-clones` vs `origin/main` | nol klon baru |
| Kode mati | `knip` / `vulture` | nol ekspor/fungsi mati baru |
| Permukaan API publik | API Extractor / `oapi diff` / Griffe | perubahan breaking butuh label `breaking` |

**Ratchet**: pelanggaran yang ada dicatat di baseline; baseline hanya boleh menyusut. PR yang menambah pelanggaran gagal. Perbaikan pelanggaran menghapus entri baseline.

## Kebijakan dependensi
- Daftar allowlist di repo (`deps-allowlist.json` atau `pyproject` constraint).
- Dependensi baru: PR berlabel `deps` + alasan + alternatif + ukuran + lisensi + pemelihara + audit.
- Dilarang: paket tanpa versi terkunci, skrip install arbitrer, dependency transitif tanpa pemeriksaan.
- Hapus dependensi tak terpakai dalam PR yang sama dengan penghapusannya dari kode.

## Kebijakan helper dan file baru
- **Cari dulu**: sebelum membuat helper/modul, cari di modul domain yang sama dan di registry yang ada. Cantumkan hasil pencarian di PR.
- **Lokasi**: helper tinggal di modul domain pemakainya, bukan `utils/` generik. `utils/` hanya untuk fungsi murni tanpa domain (mis. format tanggal) dan butuh ADR.
- **Aturan tiga**: duplikasi kecil (2 pemakai) ditoleransi; abstraksi dibuat saat pemakai ketiga atau saat duplikasi berbahaya.
- **Nama**: nama domain, bukan nama generik (`processData`, `handleThing` dilarang).
- **File baru** di luar struktur yang diakui → butuh ADR.

## Peta modul dan ADR
- `docs/architecture.md`: peta modul, tanggung jawab, aturan impor.
- `docs/adr/NNNN-judul.md`: keputusan arsitektur, konteks, alternatif, konsekuensi. Perubahan batas modul = ADR baru.
- ADR adalah sumber kebenaran; kode yang menyimpang dari ADR = bug atau ADR usang.

## Konteks untuk agent
- Baca `AGENTS.md`, `docs/architecture.md`, ADR terkait, dan Feature Map sebelum menulis kode.
- Jangan menempel seluruh repo ke prompt; pakai peta + pencarian kode + baca file spesifik.
- Peta harus dijaga tetap akurat (gardener).
