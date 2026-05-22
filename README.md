# 🏠 RealEstate UZ — Ko'chmas mulk narxlari prognozi

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.x-green)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📋 Loyiha haqida

O'zbekistonning barcha viloyatlarida ko'chmas mulk narxlarini tahlil qilish, kelajakdagi narx o'zgarishini prognozlash va sotuvchi/xaridorga eng foydali vaqtni tavsiya qilish uchun yaratilgan PropTech startup platformasi.

### Asosiy imkoniyatlar

- 🏘️ 14 viloyat bo'yicha narx tahlili
- 📈 3, 6, 12 oylik narx prognozi
- 📊 Interaktiv grafiklar (Chart.js)
- 💡 Sotuvchi va xaridor uchun tavsiyalar
- 🔄 Hududlar bo'yicha narx taqqoslash
- 📉 Eng tez o'sayotgan hududlarni aniqlash
- 💰 Inflyatsiya va valyuta ta'sirini hisobga olish

## 🧮 Matematik asos

Loyiha quyidagi matematik modelga asoslangan:

```
dP/dt = k(D − S)
```

Bu yerda:
- **P(t)** — ko'chmas mulk narxi
- **D** — talab indeksi
- **S** — taklif indeksi
- **k** — bozor sezgirlik koeffitsiyenti

Qo'shimcha faktorlar:
- Inflyatsiya ta'siri: `P_inf = P × (1 + r/12)^t`
- Valyuta kursi: `P_final = P_inf × (1 + c/100)`

## 🛠️ Texnologiyalar

| Texnologiya | Maqsad |
|---|---|
| Django 5.x | Backend + Templates |
| Bootstrap 5.3 | Responsive UI |
| Chart.js 4 | Interaktiv grafiklar |
| SQLite | Ma'lumotlar bazasi |
| NumPy | Matematik hisob-kitoblar |
| WhiteNoise | Static fayllar |

## 🚀 O'rnatish

### 1. Repozitoriyani klonlash
```bash
git clone https://github.com/username/realestate-uz.git
cd realestate-uz
```

### 2. Virtual muhit yaratish
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 4. Ma'lumotlar bazasini sozlash
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py seed_data
```

### 5. Loyihani ishga tushirish
```bash
python manage.py runserver
```

Brauzerda: http://127.0.0.1:8000

## 📦 Deploy (Render)

1. GitHub'ga push qiling
2. Render.com'da yangi Web Service yarating
3. Build command: `pip install -r requirements.txt && python manage.py migrate && python manage.py seed_data && python manage.py collectstatic --noinput`
4. Start command: `gunicorn config.wsgi:application`

## 🏗️ Loyiha strukturasi

```
realestate-uz/
├── config/          # Django sozlamalari
├── core/            # Asosiy ilova
│   ├── models.py    # Ma'lumot modellari
│   ├── views.py     # Ko'rinishlar
│   ├── prediction.py # Prognoz engine
│   └── forms.py     # Formalar
├── templates/       # HTML shablonlar
├── static/          # CSS, JS, rasmlar
└── manage.py
```

## 🎯 Kelajak rejalari

- [ ] OLX integratsiyasi
- [ ] Uybor.uz bilan bog'lanish
- [ ] Bank ipoteka tizimi
- [ ] Davlat kadastr ma'lumotlari
- [ ] Machine Learning prognoz modeli
- [ ] Mobile app (Flutter)

## 📄 Litsenziya

MIT License

## 👥 Muallif

Universitet startup loyihasi © 2025
