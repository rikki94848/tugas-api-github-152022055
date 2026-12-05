# REST API Data Mahasiswa (Flask)

- **Nama:** Rikki Subagja
- **NIM:** 15-2022-055

## Deskripsi Singkat

REST API sederhana menggunakan Python (Flask) untuk mengelola data mahasiswa secara in-memory (list Python) dengan format JSON, dilengkapi program client berbasis CLI menggunakan library `requests`.

## Daftar Endpoint API

| Method   | URL               | Fungsi                            | Status Code  |
| :------- | :---------------- | :-------------------------------- | :----------- |
| `GET`    | `/mahasiswa`      | Menampilkan semua data mahasiswa  | `200`        |
| `GET`    | `/mahasiswa/<id>` | Menampilkan detail satu mahasiswa | `200`, `404` |
| `POST`   | `/mahasiswa`      | Menambah data mahasiswa baru      | `201`, `400` |
| `PUT`    | `/mahasiswa/<id>` | Memperbarui data mahasiswa        | `200`, `404` |
| `DELETE` | `/mahasiswa/<id>` | Menghapus data mahasiswa          | `200`, `404` |

## Cara Menjalankan Program

1. Buat dan aktifkan virtual environment:

````bash
python -m venv venv
venv\Scripts\activate
Instal library yang dibutuhkan:

Bash
pip install flask requests
Jalankan server API di terminal pertama:

Bash
python app.py
Jalankan program client di terminal kedua:

Bash
python client.py
Screenshot Hasil Program
1. Hasil API di Browser (GET /mahasiswa)
2. Hasil client.py di Terminal

Setelah teks di atas disimpan di `README.md` (`Ctrl + S`), jalankan perintah berikut di terminal VS Code Anda untuk mengirimnya ke GitHub:

```bash
git add README.md screenshot_browser.png screenshot_terminal.png
git commit -m "Lengkapi README dan screenshot hasil program"
git pull origin main
git push origin main
````
