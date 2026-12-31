# 04 — Standar PR dan Merge (production grade)

## Ukuran dan bentuk PR
- Satu PR = satu perubahan logis. Target < 400 baris diff (tanpa lockfile); lebih dari itu butuh alasan.
- Tidak mencampur refactor dan perubahan perilaku dalam satu PR.
- Judul: `type(scope): ringkasan` (`feat|fix|refactor|perf|docs|test|chore|ci|security`).
- Badan wajib: `## Why`, `## What`, `## Evidence`, `## Risk`, `## Rollback`, checklist DoD.

## Label dan artinya
| Label | Arti | Konsekuensi |
|---|---|---|
| `needs-human` | menyentuh arsitektur, DB, auth, izin, deps, UI-interaksi, CI | operator harus approve |
| `deps` | menambah/mengubah dependensi | operator approve + alasan + alternatif |
| `security` | temuan atau perbaikan keamanan | tinjauan langsung, tidak publik |
| `rule-change` | mengubah aturan/AGENTS/CI | operator approve |
| `breaking` | mengubah API/perilaku publik | rencana migrasi + versi |

## Review (manusia atau agent verifier)
Reviewer wajib:
1. Membaca diff, bukan hanya deskripsi.
2. Memeriksa apakah ada helper/modul yang sudah ada yang seharusnya dipakai.
3. Memeriksa apakah ada dependensi baru dan apakah perlu.
4. Memeriksa input tidak tepercaya, batas validasi, dan rahasia.
5. Memeriksa bukti live pada SHA yang sama.
6. Menolak bila ada klaim tanpa evidence.

Komentar review harus spesifik: file, baris, alasan, saran. Tidak ada "LGTM" tanpa bukti.

## Verdict
```
VERDICT: PASS | ISSUES | BLOCKED
SHA: <40 hex>
EVIDENCE:
- <perintah> → exit 0, <ringkasan output>
- screenshot: <path>
- metrik: <nama> baseline <x> → <y>
FINDINGS: (bila ISSUES/BLOCKED) <file:baris> — <masalah> — <dampak>
```

## Syarat merge (semua wajib)
- Verdict `PASS` pada SHA head yang sama dengan yang dimerge.
- CI hijau pada SHA tersebut.
- Tidak ada label `needs-human` tanpa approval operator.
- Branch protection terpenuhi (review, status check, conversation resolved, linear history/squash).
- Tidak ada konflik dengan trunk.

## Yang tidak boleh dilakukan agent
- Mem-bypass branch protection, force-push ke branch bersama, mengubah workflow/CODEOWNERS/AGENTS.
- Merge PR yang ia tulis sendiri bila berlabel `needs-human`, atau merge tanpa verdict.
- Mengubah atau menghapus check CI untuk membuat hijau.
- Menyembunyikan kegagalan test dengan skip/xfail tanpa izin.

## Setelah merge
- Hapus branch, perbarui papan, rebase PR yang bergantung.
- Bila struktur berubah: perbarui module map / Feature Map / ADR dalam PR yang sama atau PR langsung sesudahnya.
