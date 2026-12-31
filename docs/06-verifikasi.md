# 06 — Verifikasi dan Bukti

## Apa yang dianggap bukti
| Jenis | Contoh | Kapan wajib |
|---|---|---|
| Unit/integration test | exit 0, ringkasan | semua perubahan kode |
| Live | control CLI / screenshot / snapshot / log runtime | perubahan perilaku/UI |
| Perf | trace, metrik, baseline vs sesudah | perubahan yang menyentuh kinerja |
| Keamanan | scan bersih, test negatif auth | perubahan auth/izin/input |
| Migrasi | uji naik-turun di staging | perubahan skema |

Bukti harus menyebut **SHA**, **perintah**, **exit code**, dan **artefak**.

## Control CLI
Setiap aplikasi memiliki satu CLI kecil untuk agent:
`doctor, start, snapshot, screenshot, click, press, send, wait-settle, console, network-log, trace`.
- Output JSON, `--dry-run` untuk aksi berisiko, error menyebut aksi berikutnya.
- `doctor` selalu pertama.
- Disimpan di `scripts/control.<ext>` atau skill terkait.

## Feature Map
`docs/features/README.md` di repo aplikasi: daftar fitur, sub-fitur, cara mencapai dari POV user, perintah control CLI, gotcha. Diperbarui saat fitur berubah dan dirawat gardener.

## Swarm verifikasi
- Beberapa verifier independen, satu fokus masing-masing: paritas perilaku, lifetime/race, keamanan data/konfigurasi, kinerja.
- Semua pada SHA yang sama; digabung menjadi satu verdict.
- Hasil tanpa evidence → minta ulang sekali → tetap kosong = gap (bukan lulus).

## Larangan
- Tidak boleh memakai hasil verifier pada SHA berbeda setelah rebase/perubahan patch.
- Tidak boleh memverifikasi PR yang ditulis sendiri.
- Tidak boleh menyatakan "sudah bersih" tanpa menjalankan pemeriksaan.
