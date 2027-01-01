# 13 — Review Eksternal dan Bot Review (Macroscope, Bugbot, CodeRabbit, Greptile)

## Peran bot review eksternal
Alat seperti Macroscope adalah **lapisan verifier tambahan**, bukan pengganti obeya charter:
- membaca diff + seluruh repo (AST graph, pemanggil, riwayat git), menarik konteks dari tiket (Jira/Linear/GitHub/Slack) dan data produksi (Sentry, logs, feature flag);
- menulis ringkasan PR, menemukan bug correctness/blast radius, mengusulkan perbaikan, kadang **auto-approve** PR berisiko rendah.

Batasan yang mengikat:
- Temuan bot = **temuan**, bukan verdict charter. Verdict tetap dari Verifier sesuai `docs/06` dan `docs/04`.
- Auto-approve dari bot hanya sah untuk PR yang memenuhi syarat merge berisiko rendah pada charter: verdict verifier bersih + CI hijau + tanpa label `needs-human`.
- Bot tidak pernah menyetujui PR berlabel `needs-human`, `security`, `deps`, `breaking`, `rule-change`, atau menyentuh `.github/**`, `docs/adr/**`, auth, migrasi.
- Temuan keamanan dari bot dilaporkan langsung ke operator, bukan ke thread publik.

## Siapa yang mengadjust komentar sebelum merge

| Langkah | Pelaku | Batas waktu | Aturan |
|---|---|---|---|
| 1. Menerima komentar | **Engineering agent (owner PR)** memantau PR | ≤ 1 jam kerja | Owner wajib membaca semua komentar bot/manusia/reviewer |
| 2. Menilai | Owner | — | Setiap komentar diklasifikasikan: **BLOCKING** (bug correctness, keamanan, pelanggaran charter) atau **NON-BLOCKING** (gaya, saran opsional) |
| 3. Resolusi | Owner | sebelum merge | BLOCKING: perbaiki kode + tambah test; NON-BLOCKING: perbaiki atau tolak dengan **alasan tertulis** di thread (bukan diam) |
| 4. Re-verifikasi | Verifier (bukan owner) | setelah perbaikan | Verdict baru pada SHA baru; bot review ulang bila tersedia |
| 5. Resolve thread | Owner | — | Setiap thread dijawab dan di-resolve; tidak ada thread menggantung tanpa jawaban |
| 6. Merge | Sesuai `docs/04` | — | Verdict bersih + CI hijau pada SHA yang sama; `needs-human` → operator |

## Larangan
- **Diam-diam menutup komentar** tanpa jawaban.
- Menolak temuan karena "bot salah" tanpa bukti (harus ada alasan teknis atau test yang membantah).
- Merge sambil menunggu jawaban bot/reviewer.
- Menonaktifkan bot review, atau mengubah konfigurasi repo agar komentar tidak muncul, tanpa persetujuan operator.
- Auto-merge PR yang masih punya thread terbuka dari reviewer manusia/bot.

## SLA dan eskalasi
- Owner tidak menjawab dalam waktu yang disepakati (default 1 jam kerja) → orchestrator mengingatkan; jika tetap → eskalasi ke operator sebagai `ESCALATION`.
- Bot dan reviewer saling bertentangan → Owner menulis ringkasan fakta; Verifier memutuskan; bila masih berselisih → operator.

## Koordinasi dengan charter
- Bot review bukan pengganti `docs/05` (keamanan) maupun `docs/07` (arsitektur).
- Temuan berulang dari bot → tambahkan test/fitness function/lint agar tertangkap otomatis, bukan mengandalkan bot selamanya.
- Daftar bot dan konfigurasinya dicatat di `docs/architecture.md` repo aplikasi (nama, cakupan, siapa pemilik).
