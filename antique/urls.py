from django.urls import path
from .views import ItemListView, ItemDetailView, OfferListCreateView, OfferDestroyView

urlpatterns = [
    path('api/items/', ItemListView.as_view(), name='item-list'),
    path('api/items/<int:pk>/', ItemDetailView.as_view(), name='item-detail'),
	path('api/offers/', OfferListCreateView.as_view(), name='offer-list'),
	path('api/offers/<int:pk>/', OfferDestroyView.as_view(), name='offer-destroy'),
]