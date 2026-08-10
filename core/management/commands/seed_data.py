from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

from accounts.models import UserProfile
from items.models import Category, SubCategory, Item, Donation
from recycling.models import RecyclingPoint


class Command(BaseCommand):
    help = 'Eco Tashkent demo ma\'lumotlarini yuklash'

    def handle(self, *args, **options):
        self.stdout.write('Demo ma\'lumotlar yuklanmoqda...')

        # Admin
        admin, created = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@ecotashkent.uz', 'first_name': 'Admin', 'is_staff': True, 'is_superuser': True}
        )
        if created:
            admin.set_password('admin123')
            admin.save()
        admin.profile.role = UserProfile.Role.ADMIN
        admin.profile.save()

        # Demo users
        users_data = [
            ('aziza', 'Aziza', 'Karimova', 'Yunusobod'),
            ('bobur', 'Bobur', 'Toshmatov', 'Chilonzor'),
            ('dilnoza', 'Dilnoza', 'Rahimova', 'Mirzo Ulug\'bek'),
        ]
        users = []
        for username, first, last, loc in users_data:
            u, created = User.objects.get_or_create(
                username=username,
                defaults={'first_name': first, 'last_name': last, 'email': f'{username}@mail.uz'}
            )
            if created:
                u.set_password('demo123')
                u.save()
            u.profile.location = loc
            u.profile.phone = '+998901234567'
            u.profile.save()
            users.append(u)

        # Categories
        categories_data = {
            'elektronika': ('Elektronika', '📱', [
                ('telefon', 'Telefon'), ('kompyuter', 'Kompyuter'), ('noutbuk', 'Noutbuk'),
                ('monitor', 'Monitor'), ('televizor', 'Televizor'),
            ]),
            'mebel': ('Mebel', '🪑', [
                ('stol', 'Stol'), ('stul', 'Stul'), ('divan', 'Divan'), ('shkaf', 'Shkaf'),
            ]),
            'kitoblar': ('Kitoblar', '📚', [
                ('badiiy', 'Badiiy'), ('ilmiy', 'Ilmiy'), ('darslik', 'Darslik'), ('bolalar', 'Bolalar kitoblari'),
            ]),
            'kiyim': ('Kiyim-kechak', '👕', [
                ('erkak', 'Erkaklar kiyimi'), ('ayol', 'Ayollar kiyimi'), ('bola', 'Bolalar kiyimi'),
            ]),
            'oyinchoq': ('O\'yinchoqlar', '🧸', [
                ('bolalar', 'Bolalar o\'yinchoqlari'), ('konstruktor', 'Konstruktorlar'),
            ]),
            'uy-rozgor': ('Uy-ro\'zg\'or', '🏠', [
                ('idish', 'Idishlar'), ('oshxona', 'Oshxona buyumlari'), ('dekor', 'Dekoratsiya'),
            ]),
        }

        cats = {}
        for slug, (name, icon, subs) in categories_data.items():
            cat, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'icon': icon})
            cats[slug] = cat
            for sub_slug, sub_name in subs:
                SubCategory.objects.get_or_create(category=cat, slug=sub_slug, defaults={'name': sub_name})

        # Items
        items_data = [
            (users[0], 'Samsung Galaxy A50', 'Yaxshi holatda, zaryadkasi bilan.', 'elektronika', 'telefon', 'good', 'free', 'Yunusobod, Toshkent'),
            (users[1], 'Ofis stoli', '120x60 sm, yaxshi holatda.', 'mebel', 'stol', 'good', 'free', 'Chilonzor, Toshkent'),
            (users[2], 'Bolalar kitoblari to\'plami', '20 ta kitob, 5-10 yosh bolalar uchun.', 'kitoblar', 'bolalar', 'good', 'donation', 'Mirzo Ulug\'bek, Toshkent'),
            (users[0], 'HP Noutbuk', 'Almashish uchun, ishlaydi.', 'elektronika', 'noutbuk', 'average', 'exchange', 'Yunusobod, Toshkent'),
            (users[1], 'LG Monitor 24"', 'Almashish uchun monitor.', 'elektronika', 'monitor', 'good', 'exchange', 'Chilonzor, Toshkent'),
            (users[2], 'Bolalar kiyimlari', '3-5 yosh, toza holatda.', 'kiyim', 'bola', 'good', 'donation', 'Sergeli, Toshkent'),
            (users[0], 'Stul to\'plami', '4 ta stul, yaxshi holatda.', 'mebel', 'stul', 'good', 'free', 'Yunusobod, Toshkent'),
            (users[1], 'Darsliklar to\'plami', '9-sinf darsliklari.', 'kitoblar', 'darslik', 'average', 'free', 'Olmazor, Toshkent'),
        ]

        for owner, title, desc, cat_slug, sub_slug, cond, itype, loc in items_data:
            cat = cats[cat_slug]
            sub = SubCategory.objects.filter(category=cat, slug=sub_slug).first()
            item, created = Item.objects.get_or_create(
                owner=owner, title=title,
                defaults={
                    'description': desc, 'category': cat, 'subcategory': sub,
                    'condition': cond, 'item_type': itype, 'location': loc,
                    'status': Item.Status.AVAILABLE,
                }
            )
            if created and itype == 'donation':
                Donation.objects.get_or_create(item=item, donor=owner)

        # Recycling points (Toshkent coordinates)
        points_data = [
            ('Toshkent Qayta Ishlash Markazi', 'Plastik va qog\'oz qabul qilinadi', 'Yunusobod tumani, Amir Temur ko\'chasi 15', 41.3381, 69.3346, '+998712345678', '09:00-18:00', 'Plastik, Qog\'oz, Shisha, Metall'),
            ('Chilonzor Eco Punkt', 'Chiqindilarni saralash punkti', 'Chilonzor-9, Bunyodkor ko\'chasi 45', 41.2785, 69.2034, '+998712345679', '08:00-20:00', 'Plastik, Elektronika, Batareya'),
            ('Mirzo Ulug\'bek Recycling', 'Maishiy chiqindilar qabul qilinadi', 'Mirzo Ulug\'bek tumani, Buyuk Ipak Yo\'li 120', 41.3256, 69.3347, '+998712345680', '09:00-17:00', 'Plastik, Qog\'oz, Organik'),
            ('Sergeli Qayta Ishlash', 'Katta hajmdagi chiqindilar', 'Sergeli tumani, Temur Malik ko\'chasi 8', 41.2156, 69.2234, '+998712345681', '10:00-16:00', 'Metall, Shisha, Plastik'),
            ('Olmazor Eco Station', 'Shahar markazidagi punkt', 'Olmazor tumani, Beruniy ko\'chasi 33', 41.3123, 69.2567, '+998712345682', '09:00-19:00', 'Plastik, Qog\'oz, Tekstil'),
        ]

        for name, desc, addr, lat, lng, phone, hours, materials in points_data:
            RecyclingPoint.objects.get_or_create(
                name=name,
                defaults={
                    'description': desc, 'address': addr,
                    'latitude': lat, 'longitude': lng,
                    'phone': phone, 'working_hours': hours,
                    'accepted_materials': materials,
                }
            )

        self.stdout.write(self.style.SUCCESS('Demo ma\'lumotlar muvaffaqiyatli yuklandi!'))
        self.stdout.write('Admin: admin / admin123')
        self.stdout.write('Demo: aziza, bobur, dilnoza / demo123')
