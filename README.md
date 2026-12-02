# Pentest Project | Keamanan Jaringan

Proyek kelompok Penetration Testing dengan dua pengujian kerentanan, yaitu Open Redirect dan Denial of Service (DoS).

## 1. Target DoS | Lab Report System

- **Stack:** Flask (Python)
- **Kerentanan:** Endpoint `/report?n=<angka>` tidak memiliki batas maksimum input, rate limiting, maupun timeout. Input bernilai besar dapat menyebabkan CPU exhaustion.

### File Aplikasi

| File | Keterangan |
|---|---|
| `app.py` | Versi vulnerable untuk tahap exploitation. |
| `app_fix.py` | Versi remediasi dengan `MAX_N`, validasi input, dan rate limiting menggunakan Flask-Limiter. |

### File Pengujian

| File | Keterangan |
|---|---|
| `load_test.py` | Load test awal dengan 6 request bersamaan (`n=2000000`). |
| `big_load_test.py` | Load test lanjutan dengan 20 request bersamaan dan timeout 5 detik. |

### Cara Menjalankan

**Exploitation (Versi Vulnerable)**

```bash
cd target-dos
pip install -r requirements.txt
python app.py
```

Pada terminal terpisah:

```bash
python load_test.py
```

Untuk pengujian lanjutan:

```bash
python big_load_test.py
```

**Proof (Versi Remediasi)**

Jalankan aplikasi:

```bash
python app_fix.py
```

Pada terminal terpisah, jalankan kembali skrip pengujian dengan parameter yang sama untuk membandingkan hasil sebelum dan sesudah remediasi.

Akses target melalui `http://127.0.0.1:5000`.

## 2. Target Open Redirect

Detail implementasi dan pengujian Open Redirect.

## 3. Struktur Project

- `target-dos/` untuk aplikasi dan skrip pengujian DoS.
- `target-open-redirect/` untuk aplikasi pengujian Open Redirect.
- `evidence/` untuk screenshot dan log setiap tahap pengujian.
- `laporan/` untuk laporan akhir sesuai template Emas3.

**Catatan:** Seluruh target vulnerable hanya digunakan untuk pengujian di lingkungan lokal dan tidak boleh di-deploy ke jaringan publik.