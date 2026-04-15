# ML Gizi Balita - Flask Deployment

Aplikasi web interaktif untuk memprediksi status gizi balita (Stunting, Normal, dll.) menggunakan model Machine Learning (K-Nearest Neighbors). Proyek ini dibangun menggunakan Python dan di-deploy secara lokal menggunakan micro-framework Flask dengan antarmuka bergaya Neo-Brutalist.

## Teknologi yang Digunakan
* **Backend:** Python, Flask
* **Machine Learning:** Scikit-Learn, Pandas, Joblib
* **Frontend:** HTML, CSS (Press Start 2P Font)

---

## Persiapan & Instalasi

Ikuti langkah-langkah di bawah ini untuk menjalankan aplikasi di komputer lokal:

### 1. Persiapan Awal
Pastikan **Python** versi terbaru sudah terinstal di komputermu. Jika belum, unduh dan instal dari [situs resmi Python](https://www.python.org/downloads/).

### 2. Ekspor Model AI dari Google Colab
Sebelum menjalankan server, kamu membutuhkan file model yang sudah dilatih. Di Google Colab kamu, jalankan perintah ini untuk mengunduh model ke format `.pkl`:

```python
import joblib

# Simpan model training (KNN)
joblib.dump(knn, 'model_knn.pkl')

# Simpan scaler (Sangat penting untuk normalisasi data)
joblib.dump(scaler, 'scaler.pkl')
```

### 3. Setup Virtual Environment
Sangat disarankan untuk menggunakan virtual environment agar library proyek ini terisolasi. Buka terminal di folder proyekmu dan jalankan:
```bash
# Membuat virtual environment bernama 'env'
python -m venv env

# Mengaktifkan virtual environment (Untuk Windows)
.\env\Scripts\activate
```

### 4. Instalasi Library
Setelah `(env)` aktif, instal semua dependensi yang dibutuhkan menggunakan pip:
```bash
pip install Flask scikit-learn pandas joblib
```

---

## Struktur Proyek

Pastikan file model `.pkl` dan file struktur Flask disusun seperti ini di dalam folder proyekmu:

```text
STUNTING/
│
├── env/                   # Folder Virtual Environment
├── templates/             # Folder wajib Flask untuk tampilan web
│   └── index.html         # Antarmuka web pengguna
│
├── app.py                 # File routing & logika utama server Flask
├── model_knn.pkl          # File model AI (dari Colab)
└── scaler.pkl             # File scaler (dari Colab)
```

---

## Menjalankan Aplikasi

1. Pastikan virtual environment masih dalam keadaan aktif `(env)`.
2. Jalankan server Flask melalui terminal dengan perintah:
   ```bash
   python app.py
   ```
3. Buka web browser dan akses localhost pada tautan berikut:
   http://127.0.0.1:5000