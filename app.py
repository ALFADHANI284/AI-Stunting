from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Memuat model dan scaler (Pastikan nama filenya sama persis dengan yang kamu download)
model = joblib.load('model_knn.pkl')
scaler = joblib.load('scaler.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        umur = float(request.form['umur'])
        jenis_kelamin = int(request.form['jenis_kelamin']) 
        tinggi = float(request.form['tinggi'])
        
        # Susun data input menjadi DataFrame
        input_data = [[umur, jenis_kelamin, tinggi]]
        
        # Normalisasi dan Prediksi
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)
        
        # Mengambil hasil angka (0, 1, 2, atau 3)
        hasil_angka = int(prediction[0])
        
        # Kamus terjemahan asli dari datasetmu
        kategori_gizi = {
            0: "Normal",
            1: "Severely Stunted (Sangat Pendek)",
            2: "Stunted (Pendek)",
            3: "Tinggi"
        }
        
        # Menerjemahkan angka menjadi teks
        hasil_teks = kategori_gizi.get(hasil_angka, "Tidak Diketahui")
        
        return render_template('index.html', hasil_prediksi=hasil_teks)

if __name__ == '__main__':
    app.run(debug=True)