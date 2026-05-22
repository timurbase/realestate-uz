from django.core.management.base import BaseCommand
from core.models import Region, District, PropertyType
from datetime import date, timedelta
import random


class Command(BaseCommand):
    help = "Boshlang'ich ma'lumotlarni yuklash"

    def handle(self, *args, **options):
        self.stdout.write('Ma\'lumotlar yuklanmoqda...')

        # Mulk turlari
        property_types = [
            {'name': 'Kvartira', 'slug': 'kvartira', 'icon': 'bi-building'},
            {'name': 'Hovli', 'slug': 'hovli', 'icon': 'bi-house'},
            {'name': 'Yangi qurilish', 'slug': 'yangi-qurilish', 'icon': 'bi-hammer'},
            {'name': 'Ikkilamchi bozor', 'slug': 'ikkilamchi', 'icon': 'bi-arrow-repeat'},
        ]

        for pt in property_types:
            PropertyType.objects.get_or_create(
                slug=pt['slug'],
                defaults={'name': pt['name'], 'icon': pt['icon']}
            )
        self.stdout.write(self.style.SUCCESS(f'  [OK] {len(property_types)} mulk turi yaratildi'))

        # Viloyatlar va tumanlar
        regions_data = [
            {
                'name': 'Toshkent shahri', 'slug': 'toshkent-shahri',
                'lat': 41.2995, 'lon': 69.2401,
                'avg_price': 8500000, 'growth': 12.0,
                'demand': 85, 'supply': 60,
                'districts': [
                    ('Chilonzor tumani', 'chilonzor', 7500000),
                    ('Yunusobod tumani', 'yunusobod', 9500000),
                    ('Mirzo Ulug\'bek tumani', 'mirzo-ulugbek', 8000000),
                    ('Shayxontohur tumani', 'shayxontohur', 7000000),
                    ('Yakkasaroy tumani', 'yakkasaroy', 10000000),
                    ('Mirobod tumani', 'mirobod', 11000000),
                    ('Sergeli tumani', 'sergeli', 6000000),
                    ('Olmazor tumani', 'olmazor', 7200000),
                    ('Uchtepa tumani', 'uchtepa', 6500000),
                    ('Bektemir tumani', 'bektemir', 5800000),
                    ('Yashnobod tumani', 'yashnobod', 6800000),
                ]
            },
            {
                'name': 'Toshkent viloyati', 'slug': 'toshkent-viloyati',
                'lat': 41.3167, 'lon': 69.2500,
                'avg_price': 4200000, 'growth': 8.0,
                'demand': 65, 'supply': 55,
                'districts': [
                    ('Nurafshon shahri', 'nurafshon', 5000000),
                    ('Olmaliq shahri', 'olmaliq', 3800000),
                    ('Angren shahri', 'angren', 3200000),
                    ('Chirchiq shahri', 'chirchiq', 4000000),
                    ('Zangiota tumani', 'zangiota', 4500000),
                ]
            },
            {
                'name': 'Samarqand viloyati', 'slug': 'samarqand',
                'lat': 39.6500, 'lon': 66.9600,
                'avg_price': 3800000, 'growth': 10.0,
                'demand': 72, 'supply': 50,
                'districts': [
                    ('Samarqand shahri', 'samarqand-shahri', 4500000),
                    ('Urgut tumani', 'urgut', 2800000),
                    ('Kattaqo\'rg\'on tumani', 'kattaqorgon', 3000000),
                    ('Bulung\'ur tumani', 'bulungur', 2500000),
                ]
            },
            {
                'name': 'Buxoro viloyati', 'slug': 'buxoro',
                'lat': 39.7747, 'lon': 64.4286,
                'avg_price': 3200000, 'growth': 7.0,
                'demand': 58, 'supply': 52,
                'districts': [
                    ('Buxoro shahri', 'buxoro-shahri', 3800000),
                    ('Kogon shahri', 'kogon', 2600000),
                    ('G\'ijduvon tumani', 'gijduvon', 2400000),
                    ('Vobkent tumani', 'vobkent', 2200000),
                ]
            },
            {
                'name': 'Andijon viloyati', 'slug': 'andijon',
                'lat': 40.7821, 'lon': 72.3442,
                'avg_price': 3500000, 'growth': 9.0,
                'demand': 70, 'supply': 48,
                'districts': [
                    ('Andijon shahri', 'andijon-shahri', 4200000),
                    ('Asaka tumani', 'asaka', 3200000),
                    ('Xonobod shahri', 'xonobod', 2800000),
                    ('Shahrixon tumani', 'shahrixon', 2600000),
                ]
            },
            {
                'name': 'Namangan viloyati', 'slug': 'namangan',
                'lat': 41.0000, 'lon': 71.6667,
                'avg_price': 3300000, 'growth': 8.0,
                'demand': 65, 'supply': 50,
                'districts': [
                    ('Namangan shahri', 'namangan-shahri', 4000000),
                    ('Chortoq tumani', 'chortoq', 2500000),
                    ('Pop tumani', 'pop', 2200000),
                    ('Chust tumani', 'chust', 2800000),
                ]
            },
            {
                'name': 'Farg\'ona viloyati', 'slug': 'fargona',
                'lat': 40.3864, 'lon': 71.7864,
                'avg_price': 3600000, 'growth': 9.0,
                'demand': 68, 'supply': 47,
                'districts': [
                    ('Farg\'ona shahri', 'fargona-shahri', 4300000),
                    ('Marg\'ilon shahri', 'margilon', 3200000),
                    ('Quva tumani', 'quva', 2600000),
                    ('Qo\'qon shahri', 'qoqon', 3500000),
                ]
            },
            {
                'name': 'Qashqadaryo viloyati', 'slug': 'qashqadaryo',
                'lat': 38.8600, 'lon': 66.0800,
                'avg_price': 2800000, 'growth': 6.0,
                'demand': 55, 'supply': 55,
                'districts': [
                    ('Qarshi shahri', 'qarshi', 3500000),
                    ('Shahrisabz shahri', 'shahrisabz', 2800000),
                    ('Kitob tumani', 'kitob', 2200000),
                ]
            },
            {
                'name': 'Surxondaryo viloyati', 'slug': 'surxondaryo',
                'lat': 37.9400, 'lon': 67.5700,
                'avg_price': 2500000, 'growth': 5.0,
                'demand': 50, 'supply': 55,
                'districts': [
                    ('Termiz shahri', 'termiz', 3000000),
                    ('Denov tumani', 'denov', 2200000),
                    ('Sherobod tumani', 'sherobod', 1800000),
                ]
            },
            {
                'name': 'Navoiy viloyati', 'slug': 'navoiy',
                'lat': 40.1000, 'lon': 65.3800,
                'avg_price': 2900000, 'growth': 6.0,
                'demand': 52, 'supply': 50,
                'districts': [
                    ('Navoiy shahri', 'navoiy-shahri', 3500000),
                    ('Zarafshon shahri', 'zarafshon', 2800000),
                    ('Karmana tumani', 'karmana', 2200000),
                ]
            },
            {
                'name': 'Jizzax viloyati', 'slug': 'jizzax',
                'lat': 40.1158, 'lon': 67.8422,
                'avg_price': 2600000, 'growth': 5.0,
                'demand': 48, 'supply': 52,
                'districts': [
                    ('Jizzax shahri', 'jizzax-shahri', 3200000),
                    ('G\'allaorol tumani', 'gallaorol', 2000000),
                    ('Do\'stlik tumani', 'dostlik', 1800000),
                ]
            },
            {
                'name': 'Sirdaryo viloyati', 'slug': 'sirdaryo',
                'lat': 40.8386, 'lon': 68.6725,
                'avg_price': 2400000, 'growth': 4.0,
                'demand': 45, 'supply': 55,
                'districts': [
                    ('Guliston shahri', 'guliston', 2800000),
                    ('Sirdaryo shahri', 'sirdaryo-shahri', 2200000),
                    ('Boyovut tumani', 'boyovut', 1800000),
                ]
            },
            {
                'name': 'Xorazm viloyati', 'slug': 'xorazm',
                'lat': 41.5500, 'lon': 60.6333,
                'avg_price': 3000000, 'growth': 7.0,
                'demand': 60, 'supply': 48,
                'districts': [
                    ('Urganch shahri', 'urganch', 3600000),
                    ('Xiva shahri', 'xiva', 3200000),
                    ('Shovot tumani', 'shovot', 2200000),
                ]
            },
            {
                'name': 'Qoraqalpog\'iston Respublikasi', 'slug': 'qoraqalpogiston',
                'lat': 42.4600, 'lon': 59.6000,
                'avg_price': 2200000, 'growth': 4.0,
                'demand': 42, 'supply': 55,
                'districts': [
                    ('Nukus shahri', 'nukus', 2800000),
                    ('Xo\'jayli tumani', 'xojayli', 1800000),
                    ('To\'rtko\'l tumani', 'tortko\'l', 1600000),
                ]
            },
        ]

        for rd in regions_data:
            region, created = Region.objects.get_or_create(
                slug=rd['slug'],
                defaults={
                    'name': rd['name'],
                    'latitude': rd['lat'],
                    'longitude': rd['lon'],
                    'avg_price_sqm': rd['avg_price'],
                    'growth_rate': rd['growth'],
                    'demand_index': rd['demand'],
                    'supply_index': rd['supply'],
                }
            )

            for dist_name, dist_slug, dist_price in rd['districts']:
                District.objects.get_or_create(
                    region=region,
                    slug=dist_slug,
                    defaults={
                        'name': dist_name,
                        'avg_price_sqm': dist_price,
                    }
                )

        total_regions = Region.objects.count()
        total_districts = District.objects.count()
        self.stdout.write(self.style.SUCCESS(
            f'  [OK] {total_regions} viloyat va {total_districts} tuman yaratildi'
        ))
        self.stdout.write(self.style.SUCCESS('Ma\'lumotlar muvaffaqiyatli yuklandi!'))
