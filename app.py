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
        input_data = pd.DataFrame([[umur, jenis_kelamin, tinggi]], columns=['Umur', 'Jenis_Kelamin', 'Tinggi_Badan'])
        
        # Normalisasi dan Prediksi
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)
        hasil = prediction[0]
        
        return render_template('index.html', hasil_prediksi=hasil)

if __name__ == '__main__':
    app.run(debug=True)