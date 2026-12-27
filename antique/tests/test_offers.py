from decimal import Decimal
from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from antique.models import Era, Item, Offer

class OfferAPITests(TestCase):
	# Создание данных
    def setUp(self):
        self.user1 = User.objects.create_user('user_snezhana_1', password='pa.12345gse')
        self.user2 = User.objects.create_user('user_guseva_2', password='p12345gse')
        self.era = Era.objects.create(name='Новое время')
        self.item = Item.objects.create(
            title='Часы настенные', era=self.era, min_offer=Decimal('15000.05'),
            certified=True, year=1856, sold=False,
        )
        self.client = APIClient()

	# Корректный POST вошедшего пользователя возвращает 201. 
	# В базе появляется одна запись с правильным владельцем.
    def test_create_offer_201(self):
        self.client.force_authenticate(user=self.user1)
        resp = self.client.post('/api/offers/', {'item': self.item.pk, 'amount': '15000.05'}, format='json')
        self.assertEqual(resp.status_code, 201)
        self.assertEqual(Offer.objects.count(), 1)
        self.assertEqual(Offer.objects.get().owner, self.user1)
	
	# Нарушение бизнес-правила даёт 400 с ошибкой. Лишняя запись в базе не появляется.
    def test_offer_below_min_400(self):
        self.client.force_authenticate(user=self.user1)
        resp = self.client.post('/api/offers/', {'item': self.item.pk, 'amount': '15000.04'}, format='json')
        self.assertEqual(resp.status_code, 400)
        self.assertIn('amount', resp.data)
        self.assertEqual(Offer.objects.count(), 0)
	
	# POST без входа отклоняется. При SessionAuthentication ожидается 403. 
	# Состояние БД сохраняется.
    def test_unauth_post_403(self):
        resp = self.client.post('/api/offers/', {'item': self.item.pk, 'amount': '15000.05'}, format='json')
        self.assertEqual(resp.status_code, 403)
        self.assertEqual(Offer.objects.count(), 0)

	# В базе есть записи двух пользователей. После входа первого GET возвращает 200 
	# и только его записи. В базе остаются обе.
    def test_list_own_offers(self):
        Offer.objects.create(item=self.item, owner=self.user1, amount=Decimal('16000.00'))
        Offer.objects.create(item=self.item, owner=self.user2, amount=Decimal('17000.00'))
        self.client.force_authenticate(user=self.user1)
        resp = self.client.get('/api/offers/')
        self.assertEqual(resp.status_code, 200)

        if isinstance(resp.data, dict):
            results = resp.data['results']
        else:
            results = resp.data

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['owner_name'], self.user1.username)
        self.assertEqual(Offer.objects.count(), 2)