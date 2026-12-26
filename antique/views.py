from django.shortcuts import render
from rest_framework import generics
from .models import Item
from .serializers import ItemSerializer


class ItemListView(generics.ListAPIView):
    queryset = Item.objects.all().order_by('title', 'id')
    serializer_class = ItemSerializer
    permission_classes = []


class ItemDetailView(generics.RetrieveAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = []