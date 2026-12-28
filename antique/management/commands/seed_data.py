from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from antique.models import Era, Item, Offer
from decimal import Decimal

class Command(BaseCommand):
    help = 'Наполнить базу данных демо-данными'

    def handle(self, *args, **kwargs):
        ant, _ = Era.objects.get_or_create(name='Античность')
        med, _ = Era.objects.get_or_create(name='Средневековье')
        new, _ = Era.objects.get_or_create(name='Новое время')

        items = [
            ('Амфора', ant, '1500000.00', True, 100, False),
            ('Меч', med, '550000.00', False, 1207, False),
            ('Часы карманные', new, '25400.00', True, 1856, True),
            ('Синематограф', new, '50000.00', True, 1900, False),
            ('Шкатулка', med, '74949.00', False, 1501, False),
            ('Современная репродукция', ant, '10000.00', False, 2000, False),
        ]

        for title, era, price, cert, year, sold in items:
            Item.objects.get_or_create(
                title=title,
                defaults=dict(era=era, min_offer=Decimal(price), certified=cert, year=year, sold=sold)
            )

        # Доп тестовые данные для пагинации
        for i in range(1, 6):
            Item.objects.get_or_create(
                title=f'Тестовый предмет {i}',
                defaults=dict(
                    era=ant,
                    min_offer=Decimal('1000.00') + i*10,
                    certified=False,
                    year=1900 + i*5,
                    sold=False,
                ),
            )

        if not User.objects.filter(username='collector1').exists():
            User.objects.create_user('collector1', password='pass.12345')
        if not User.objects.filter(username='collector2').exists():
            User.objects.create_user('collector2', password='pass.12345')

        self.stdout.write(self.style.SUCCESS('Демо-данные загружены'))