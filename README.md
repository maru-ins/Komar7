# Komar7 Starter

1. Pastikan `nmap` diinstal pada host (worker memanggil binary nmap).
2. Dari folder komar7/infra jalankan:
   docker-compose up --build
3. Backend tersedia di http://localhost:8000
4. Daftar POST /api/auth/register, lalu login /api/auth/token (form-data) untuk token.
5. Tambah asset, buat scan (POST /api/scans) -> worker akan memproses scan pending.
6. Lihat findings GET /api/scans/{id}/findings dan download PDF via /api/scans/{id}/report
