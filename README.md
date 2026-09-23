# 🏠 Prediksi Harga Rumah — Data Scientist

Program **prediksi dan analisis data** untuk memperkirakan harga rumah menggunakan **machine learning**. Terdiri dari notebook eksplorasi data dan sebuah **REST API** (FastAPI) yang menyajikan model prediksi.

---

## ✨ Fitur

- 🤖 Model regresi untuk memprediksi harga rumah
- 📓 Notebook analisis & pelatihan model (`prediksi_rumah.ipynb`)
- 🌐 REST API prediksi dengan **FastAPI**
- 🗄️ Model tersimpan (`.pkl`) yang di-load saat server dijalankan

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

---

## 📂 Struktur Proyek

```
prediksi_datascientist/
├── app.py                 # REST API FastAPI
├── model.pkl              # Model machine learning (hasil training)
├── prediksi_rumah.ipynb   # Notebook pelatihan & analisis
├── home_data.csv          # Dataset harga rumah
└── requirements.txt
```

---

## 🚀 Cara Menjalankan

```bash
# 1. Clone repository
git clone https://github.com/yarhansulaiman-star/prediksi_datascientist.git
cd prediksi_datascientist

# 2. Install dependency
pip install -r requirements.txt

# 3. Jalankan API
uvicorn app:app --reload
```

Setelah server berjalan, dokumentasi API otomatis tersedia di `http://127.0.0.1:8000/docs`.

### Contoh Request

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "bedrooms": 3, "bathrooms": 2, "sqft_living": 1800, "sqft_lot": 5000,
    "floors": 1, "waterfront": 0, "view": 0, "condition": 3, "grade": 7,
    "sqft_above": 1800, "sqft_basement": 0, "yr_built": 1995,
    "yr_renovated": 0, "zipcode": 98178, "lat": 47.5112, "long": -122.257
  }'
```

---

## 👤 Author

**Ahmed Yarhan Sulaiman** · [@yarhansulaiman-star](https://github.com/yarhansulaiman-star)
