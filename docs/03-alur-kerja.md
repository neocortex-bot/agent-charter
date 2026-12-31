# 03 — Alur Kerja End-to-End

Status: `triage → grounded → designed → planned → in-progress → in-review → verified → merged → released → rolled-back`.

## 0. Konsep (triage)
- Input: ide, laporan bug, permintaan fitur.
- Output: satu paragraf **Why** + definisi selesai yang bisa diuji + kategori risiko.
- Gate: operator setuju arah.

## 1. Grounding
- Agent membaca `AGENTS.md`, module map, ADR, Feature Map, dan kode terkait.
- Output: ringkasan "cara kerja saat ini" + daftar file/modul terdampak + risiko.
- Gate: ringkasan tidak bertentangan dengan ADR yang ada; kalau bertentangan, ADR baru dulu.

## 2. Desain
- Perilaku/UI ambigu → **prototype** 2–3 varian kode buangan, screenshot, operator memilih.
- Perubahan lintas file → **architect**: minimal dua desain struktural berbeda (idealnya dari model berbeda), judge dengan rubrik, sintesis satu sketsa. Sketsa dibuang bila implementasi menemukan jalan buntu berulang (`any`, cast paksa, workaround yang sama di banyak call site).
- Perubahan batas modul/skema data → **ADR** wajib.
- Gate: operator menyetujui sketsa (atau memilih prototype).

## 3. Plan
- Pecah jadi unit kecil yang bisa diverifikasi, masing-masing satu PR.
- Tiap butir: file tersentuh, perubahan, hasil yang terlihat, bukti (unit + live + perf), dependensi antar PR.
- Gate: tidak ada butir tanpa bukti; urutan dependensi jelas.

## 4. Build
- Branch dari trunk terbaru (`<type>/<issue>-<slug>`), worktree terpisah.
- Tulis kode terhadap sketsa. Deviasi dari sketsa = sinyal; catat.
- Jalankan gerbang lokal: lint, typecheck, fitness, test, build, bukti live.
- Commit kecil, pesan `type(scope): ringkasan` + alasan di badan.
- Gate: semua hijau lokal + self-proof lengkap.

## 5. PR
- Buka PR **early** (draft boleh) agar CI berjalan paralel.
- Isi templat PR: Why, What, Evidence, Risk, Rollback, Checklist.
- Label otomatis: `needs-human` untuk arsitektur/DB/auth/izin/deps/UI-interaksi/CI; `deps` untuk dependensi; `security` untuk temuan keamanan; `rule-change` untuk perubahan aturan.
- Gate: CI hijau pada SHA head.

## 6. Verifikasi
- Verifier (bukan penulis) menjalankan: ulang gerbang, bukti live via control CLI, audit diff.
- Audit diff memakai dua lensa atau lebih: paritas konsumen, lifetime/race, keamanan data/konfigurasi.
- Verdict: `PASS` / `ISSUES` / `BLOCKED` + evidence + SHA.
- Rebase/konflik/perbaikan kecil → satu verifier cukup, bukan swarm penuh.

## 7. Merge
- Syarat: verdict bersih pada SHA yang sama + CI hijau + tidak berlabel `needs-human` (kecuali sudah disetujui).
- Squash merge; pesan merge memuat tujuan dan PR.
- Merge risiko tinggi (lihat daftar) → operator.
- Setelah merge: hapus branch, perbarui papan, rebase stack.

## 8. Rilis
- Build bertanda tangan, manifest bertanda tangan, kanal nightly → beta → stable, staged rollout, telemetry, rollback (lihat `09-rilis-dan-ota.md`).
- Gate: operator menyetujui promosi stable.

## 9. Umpan balik
- Incident/rollback → catat di PR/issue, tambahkan test regresi atau fitness function yang menangkapnya.
- Setiap pelajaran masuk ke struktur (test, lint, ADR, dokumen) — bukan hanya chat.
