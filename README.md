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

**Free plan:** PostgreSQL kerak emas — SQLite ishlatiladi (har deployda demo ma'lumotlar qayta yuklanadi).

### Variant 1: Blueprint (eng oson)
1. [render.com](https://render.com) → **New → Blueprint**
2. Repo: `game227/hak` → **Apply**
3. Faqat **Web Service** yaratiladi — DB so'ralmaydi
4. Deploy tugagach: `https://hak.onrender.com`

### Variant 2: API orqali (men siz uchun)
Render API key bering, men deploy qilaman:
1. [dashboard.render.com](https://dashboard.render.com) → Account Settings → **API Keys** → Create
2. Keyni yuboring yoki terminalda: `export RENDER_API_KEY='rnd_...'`
3. Men `scripts/render_deploy.sh` ni ishga tushiraman

```bash
chmod +x scripts/render_deploy.sh
export RENDER_API_KEY='rnd_...'
./scripts/render_deploy.sh
```

## Hackathon demo flow

1. Login (aziza / demo123)
2. Buyum qidirish va filterlash
3. Buyum detail → "Olishni xohlayman"
4. Recycling Map → yaqin punkt topish
