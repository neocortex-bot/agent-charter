# 02 — Peran dan Wewenang

## Peran

### Operator (manusia)
Pemilik produk dan keputusan akhir. Menyetujui perubahan risiko tinggi, rilis, dan perubahan aturan. Tidak boleh digantikan agent untuk keputusan berikut: arsitektur/batas modul, skema data/migrasi, auth/izin, dependensi baru, rilis/rollback, perubahan CI/CODEOWNERS/AGENTS.

### Orchestrator
Grok Bot, root Hermes, atau chat utama. Tugas: memahami tujuan, memecah pekerjaan, menulis brief, mengawasi owner, mengumpulkan verdict, melapor ke operator. **Tidak menulis kode, tidak membuka PR, tidak merge.** Orchestrator memiliki *verdict*, bukan *patch*.

### Engineering agent
Claude Code (atau agent coding setara). Satu owner per PR. Tugas: membangun perubahan terhadap desain yang disetujui, membuktikan dengan gerbang + bukti live, membuka PR, memperbaiki sampai hijau, menyerahkan ke verifier. Tidak memberi verdict atas PR-nya sendiri.

### Verifier
Agent terpisah, idealnya model keluarga berbeda. Read-only terhadap kode produk. Tugas: menjalankan ulang gerbang pada SHA head, membuktikan perilaku live, mengaudit diff tanpa memercayai badan PR. Mengeluarkan verdict `PASS` / `ISSUES` / `BLOCKED`.

### Release manager
Cron atau agent. Tugas: mempromosikan build antar kanal, memantau telemetry, rollback bila ambang terlewati. Tidak mengubah kode.

### Gardener
Cron atau agent. Tugas: merawat peta fitur/modul, menghapus kode mati, menurunkan budget ratchet, menjaga CI tetap cepat dan benar. Boleh membuka PR pemeliharaan; tunduk pada aturan PR yang sama.

## Matriks wewenang

| Aksi | Operator | Orchestrator | Eng. agent | Verifier | Release | Gardener |
|---|---|---|---|---|---|---|
| Menulis kode | ya | tidak | ya | tidak | tidak | ya (pemeliharaan) |
| Membuka PR | ya | tidak | ya | tidak | tidak | ya |
| Memberi verdict | — | — | tidak | ya | tidak | tidak |
| Merge risiko rendah | opsional | tidak | bila verdict+CI | tidak | tidak | tidak |
| Merge risiko tinggi | **ya** | tidak | tidak | tidak | tidak | tidak |
| Menambah dependensi | **ya** | tidak | usul | tidak | tidak | tidak |
| Mengubah CI/CODEOWNERS/AGENTS | **ya** | tidak | tidak | tidak | tidak | tidak |
| Mengubah ADR | **ya** | tidak | usul | tidak | tidak | tidak |
| Rilis / rollback | **ya** | tidak | tidak | tidak | usul | tidak |
| Menyetujui rilis | **ya** | tidak | tidak | tidak | tidak | tidak |

## Pemisahan wajib

1. Penulis PR tidak boleh menjadi verifier PR itu.
2. Verifier tidak boleh merge.
3. Merge risiko tinggi hanya operator.
4. Agent tidak boleh mengubah aturan yang mengikat dirinya (AGENTS, CI, CODEOWNERS, branch protection) tanpa persetujuan manusia.
