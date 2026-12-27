from django.urls import path
from .views import ItemListView, OfferListCreateView, OfferDestroyView
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('api/items', ItemListView, basename = 'item')

urlpatterns = router.urls + [
	path('api/offers/', OfferListCreateView.as_view(), name='offer-list'),
	path('api/offers/<int:pk>/', OfferDestroyView.as_view(), name='offer-destroy'),
]