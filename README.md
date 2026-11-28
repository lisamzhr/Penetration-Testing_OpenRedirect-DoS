# Pentest Project — Keamanan Jaringan

Tugas kelompok Penetration Testing, 2 target terpisah:
1. **Open Redirect** — dikerjakan Orang A (`target-open-redirect/`)
2. **Denial of Service (DoS)** — dikerjakan Orang B (`target-dos/`)

## Target DoS — Lab Report System
- **Stack:** Flask (Python)
- **Kerentanan:** Endpoint `/report?n=<angka>` menghitung bilangan prima tanpa batas maksimum, tanpa rate limiting, tanpa timeout → CPU exhaustion saat `n` besar
- **Cara jalankan:**
  ```bash
  cd target-dos
  pip install -r requirements.txt
  python app.py ## atau app_fix.py, untuk yg sudah menggunakan rate limit
  ```
  Buka `http://127.0.0.1:5000`

## Target Open Redirect


## Struktur
- `evidence/` — screenshot & log tiap tahap (enumeration, exploitation, remediation, proof)
- `laporan/` — laporan akhir sesuai template emas3