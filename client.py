import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"


def ambil_semua():
    try:
        respons = requests.get(BASE_URL, timeout=10)
        if respons.status_code == 200:
            daftar = respons.json()
            print("\n=== DAFTAR MAHASISWA ===")
            if not daftar:
                print("Belum ada data mahasiswa.")
            for m in daftar:
                print(f"[{m['id']}] {m['nama']} - {m['nim']} ({m['jurusan']})")
        else:
            print(f"Gagal mengambil data (Status: {respons.status_code})")
    except requests.exceptions.RequestException:
        print(
            "Error: Tidak dapat terhubung ke server API. Pastikan app.py sudah berjalan."
        )


def ambil_satu(id_mhs):
    try:
        respons = requests.get(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            m = respons.json()
            print("\n=== DETAIL MAHASISWA ===")
            print(f"ID      : {m['id']}")
            print(f"Nama    : {m['nama']}")
            print(f"NIM     : {m['nim']}")
            print(f"Jurusan : {m['jurusan']}")
        elif respons.status_code == 404:
            print("Data mahasiswa tidak ditemukan.")
        else:
            print(f"Terjadi kesalahan (Status: {respons.status_code})")
    except requests.exceptions.RequestException:
        print(
            "Error: Tidak dapat terhubung ke server API. Pastikan app.py sudah berjalan."
        )


def tambah_data():
    nama = input("Masukkan Nama    : ").strip()
    nim = input("Masukkan NIM     : ").strip()
    jurusan = input("Masukkan Jurusan : ").strip()

    payload = {"nama": nama, "nim": nim, "jurusan": jurusan}
    try:
        respons = requests.post(BASE_URL, json=payload, timeout=10)
        if respons.status_code == 201:
            m = respons.json()
            print(f"Berhasil menambahkan: [{m['id']}] {m['nama']} - {m['nim']}")
        elif respons.status_code == 400:
            print("Gagal: Nama dan NIM tidak boleh kosong.")
        else:
            print(f"Gagal menambah data (Status: {respons.status_code})")
    except requests.exceptions.RequestException:
        print(
            "Error: Tidak dapat terhubung ke server API. Pastikan app.py sudah berjalan."
        )


def hapus_data(id_mhs):
    try:
        respons = requests.delete(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            print("Data mahasiswa berhasil dihapus.")
        elif respons.status_code == 404:
            print("Data mahasiswa tidak ditemukan.")
        else:
            print(f"Gagal menghapus data (Status: {respons.status_code})")
    except requests.exceptions.RequestException:
        print(
            "Error: Tidak dapat terhubung ke server API. Pastikan app.py sudah berjalan."
        )


def main():
    while True:
        print("\n=== MENU CLIENT API MAHASISWA ===")
        print("1. Lihat semua mahasiswa (GET)")
        print("2. Cari mahasiswa berdasarkan id (GET)")
        print("3. Tambah mahasiswa (POST)")
        print("4. Hapus mahasiswa (DELETE)")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id_input = input("Masukkan ID mahasiswa: ").strip()
            if id_input.isdigit():
                ambil_satu(int(id_input))
            else:
                print("ID harus berupa angka.")
        elif pilihan == "3":
            tambah_data()
        elif pilihan == "4":
            id_input = input("Masukkan ID mahasiswa yang akan dihapus: ").strip()
            if id_input.isdigit():
                hapus_data(int(id_input))
            else:
                print("ID harus berupa angka.")
        elif pilihan == "5":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
