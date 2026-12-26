from django.urls import path
from .views import ItemListView, ItemDetailView

urlpatterns = [
    path('api/items/', ItemListView.as_view(), name='item-list'),
    path('api/items/<int:pk>/', ItemDetailView.as_view(), name='item-detail'),
]