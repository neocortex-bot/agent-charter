# AGENTS.md — <nama aplikasi>

Dokumen ini melengkapi konstitusi kerja di repo `agent-charter` (salin `AGENTS.md` + `docs/` inti ke repo ini atau rujuk sebagai submodule).

## Perintah

```bash
<install>
<dev>
<build>
<test>
<lint>
<typecheck>
<fitness>
<control cli>
```

## Peta modul

| Modul | Tanggung jawab | Boleh impor |
|---|---|---|
| <folder> | <...> | <...> |

## Aturan khusus

- <aturan domain, mis. uang dalam integer, waktu UTC>
- <larangan, mis. tidak ada fetch langsung di komponen>

## Verifikasi

- Control CLI: `<perintah>`
- Feature Map: `docs/features/README.md`
- Bukti yang diwajibkan: <unit + live + perf>

## Perubahan risiko tinggi di repo ini

- <daftar area sensitif + pemilik>
