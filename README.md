# 🍽️ Food Calories Predictor API

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Django](https://img.shields.io/badge/Django-DRF-green?logo=django)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange?logo=tensorflow)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

> 🧠 AI yordamida ovqat rasmini aniqlab, uning taxminiy kaloriyasini hisoblaydigan **Django Rest Framework** asosidagi API.

---

## 📖 Loyihaning qisqacha tavsifi

**Food Calories Predictor** — bu sun’iy intellekt yordamida ovqat rasmini tahlil qilib, uning nomini va taxminiy kaloriya miqdorini hisoblaydigan web API.  
Model sifatida **TensorFlow MobileNetV3Large (ImageNet)** dan foydalaniladi.  
Backend esa **Django Rest Framework (DRF)** yordamida yozilgan.  
Swagger UI orqali API’ni to‘g‘ridan-to‘g‘ri brauzerdan test qilish mumkin.

---

## 🚀 Texnologiyalar

| Texnologiya | Tavsif |
|--------------|--------|
| 🐍 **Python 3.10+** | Asosiy dasturlash tili |
| ⚙️ **Django Rest Framework (DRF)** | API uchun backend framework |
| 🧠 **TensorFlow / Keras** | Modelni yuklash va bashorat qilish |
| 📦 **drf-yasg** | Swagger hujjatlash interfeysi |
| 🌐 **django-cors-headers** | Frontend bilan integratsiya (CORS) |
| 🧰 **Pillow, NumPy** | Tasvirlarni qayta ishlash |

---

## 🧩 O‘rnatish (Installation)

### 1️⃣ Loyihani klonlash
```bash
git clone https://github.com/otabektursunov/food-calories.git
cd food-calories
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
python manage.py runserver
```

🔹 Misol (Python requests)
import requests

url = "http://127.0.0.1:8000/api/predict/"
files = {"image": open("pizza.jpg", "rb")}
res = requests.post(url, files=files)
print(res.json())

🔹 Javob (Response)
{
  "food": "pizza",
  "kcal": 266,
  "confidence": 0.89
}

🧠 Model haqida

Model: MobileNetV3Large (ImageNet)

Rasmni 224x224 formatga o‘lchaydi

Eng yuqori ehtimollikka ega taom nomini topadi

KCAL_DB dan o‘sha taom uchun taxminiy kaloriya qiymatini oladi

Natija JSON formatda qaytariladi

🔢 Kaloriya bazasidan namunalar (KCAL_DB)
Ovqat turi	Kaloriya (100g)
🍕 Pizza	266
🍔 Hamburger	295
🍟 French Fries	312
🍚 Rice	130
🍣 Sushi	145
🥩 Steak	271
🍩 Donut	250
🍗 Chicken Wings	203
🥗 Salad	50
🍰 Cake	340
🍎 Apple	52
...
