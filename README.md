# REST API Data Mahasiswa (Flask)

- **Nama:** Rikki Subagja
- **NIM:** 15-2022-055

## Deskripsi Singkat
REST API sederhana menggunakan Python (Flask) untuk mengelola data mahasiswa secara in-memory (list Python) dengan format JSON, dilengkapi program client berbasis CLI menggunakan library `requests`.

## Daftar Endpoint API

| Method | URL | Fungsi | Status Code |
| :--- | :--- | :--- | :--- |
| `GET` | `/mahasiswa` | Menampilkan semua data mahasiswa | `200` |
| `GET` | `/mahasiswa/<id>` | Menampilkan detail satu mahasiswa | `200`, `404` |
| `POST` | `/mahasiswa` | Menambah data mahasiswa baru | `201`, `400` |
| `PUT` | `/mahasiswa/<id>` | Memperbarui data mahasiswa | `200`, `404` |
| `DELETE` | `/mahasiswa/<id>` | Menghapus data mahasiswa | `200`, `404` |

## Cara Menjalankan Program

1. Buat dan aktifkan virtual environment:
   - `python -m venv venv`
   - `venv\Scripts\activate`
2. Instal library yang dibutuhkan:
   - `pip install flask requests`
3. Jalankan server API di terminal pertama:
   - `python app.py`
4. Jalankan program client di terminal kedua:
   - `python client.py`

## Screenshot Hasil Program

### 1. Hasil API di Browser (`GET /mahasiswa`)
![Screenshot API Browser](screenshot_browser.png)

### 2. Hasil Log Server `app.py` di Terminal
![Screenshot Server Terminal](screenshot_terminal_app.py.png)

### 3. Hasil `client.py` di Terminal
![Screenshot Client Terminal](screenshot_terminal_client.py.png)

