# 09 — Rilis dan OTA

## Kanal
`nightly → beta → stable`. Build dari main masuk nightly; promosi ke beta dan stable bertahap.

## Artefak rilis
- Build reproducible; versi semantik; changelog dari PR.
- Ditandatangani: code signing platform (macOS notarization, Windows signing, Android/iOS signing).
- Manifest update **ditandatangani** (mis. Ed25519) dengan public key tertanam di aplikasi; verifikasi sebelum unduh, gagal tertutup.
- SBOM + hash artefak dipublikasikan.

## Staged rollout
- Beta 5% → 25% → 100%; stable 5% → 25% → 100%.
- Metrik gerbang: crash rate, update failure rate, error baru, retensi sesi.
- Ambang otomatis: bila crash/error melewati baseline → hentikan rollout, rollback.
- Jendela observasi minimal 24–48 jam di beta sebelum stable.

## Mekanika update klien
1. Klien mengirim versi + kanal + app id.
2. Server membalas manifest bertanda tangan untuk kanal itu.
3. Klien memverifikasi tanda tangan; menolak bila gagal.
4. Unduh file berubah, verifikasi SHA-256.
5. Terapkan atomik (backup → tukar → rollback bila gagal), restart.
6. Catat versi baru; bersihkan file lama.

## Rollback
- Republish manifest versi stabil sebelumnya ke kanal; klien turun saat cek berikutnya (pastikan klien mendukung downgrade atau sediakan kill-switch fitur).
- Feature flag untuk mematikan fitur tanpa rilis.
- Rollback wajib dilatih (uji di staging) sebelum insiden nyata.

## Kompatibilitas data
- Migrasi DB wajib expand-contract: tambah kolom/tabel baru → isi → alihkan → hapus lama setelah semua klien baru.
- Jangan pernah menghapus kolom yang masih dibaca versi lama saat rollout berjalan.

## Promosi dan persetujuan
- Promosi stable = keputusan operator.
- Release manager (cron/agent) boleh mempromosikan antar tahap rollout sesuai kebijakan yang disetujui, tetapi tidak mengubah kode.
- Setiap rilis mencatat: versi, SHA, daftar PR, hasil gerbang, waktu, pelaku.

## Insiden
- Hentikan rollout, rollback, catat di issue, tambahkan test/fitness function pencegah.
