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

## Lokal ishga tushirish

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

## Render serverga joylash

1. [render.com](https://render.com) ga kiring va GitHub bilan ulaning
2. **New → Blueprint** ni tanlang
3. Repository: `game227/hak` ni tanlang
4. `render.yaml` avtomatik o'qiladi — **Apply** bosing
5. Deploy tugagach, sayt `https://hak.onrender.com` kabi manzilda ochiladi

Yoki qo'lda:
- **Web Service** yarating, repo `game227/hak`
- **Build Command:** `./build.sh`
- **Start Command:** `gunicorn config.wsgi:application`
- **PostgreSQL** database qo'shing va `DATABASE_URL` ni ulang

## Hackathon demo flow

1. Login (aziza / demo123)
2. Buyum qidirish va filterlash
3. Buyum detail → "Olishni xohlayman"
4. Recycling Map → yaqin punkt topish
