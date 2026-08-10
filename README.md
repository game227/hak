# hak

# Eco Tashkent

Shahar ekologiyasi va buyumlar almashinuvi ekotizimi — Toshkent uchun ekologik platforma.

## Funksiyalar

- **Buyum joylashtirish** — Bepul, Almashish, Xayriya
- **Qidiruv va filter** — kategoriya, holat, turi, joylashuv
- **Barter tizimi** — buyumga buyum almashtirish
- **Recycling Map** — OpenStreetMap xaritasi
- **Moderatsiya** — e'lonlar va shikoyatlar
- **Bildirishnomalar** — so'rovlar va almashish
- **Admin Dashboard** — statistika

## Texnologiyalar

- Python, Django, SQLite/PostgreSQL
- Bootstrap 5, Django Templates
- Leaflet (OpenStreetMap)
- Pillow

## O'rnatish

```bash
cd hak
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

Brauzerda: http://127.0.0.1:8000

## Demo hisoblar

| Login | Parol | Rol |
|-------|-------|-----|
| admin | admin123 | Admin |
| aziza | demo123 | User |
| bobur | demo123 | User |
| dilnoza | demo123 | User |

## PostgreSQL

`.env` fayl yarating:

```
DB_ENGINE=postgresql
DB_NAME=eco_tashkent
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
```

## Hackathon demo flow

1. Login (aziza / demo123)
2. Buyum qidirish va filterlash
3. Buyum detail → "Olishni xohlayman"
4. Recycling Map → yaqin punkt topish
