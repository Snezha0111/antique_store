from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from .models import Item
from .models import Offer
from .serializers import ItemSerializer
from .serializers import OfferSerializer

class ItemListView(generics.ListAPIView):
    queryset = Item.objects.all().order_by('title', 'id')
    serializer_class = ItemSerializer
    permission_classes = []


class ItemDetailView(generics.RetrieveAPIView):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = []

class OfferListCreateView(generics.ListCreateAPIView):
    serializer_class = OfferSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Offer.objects.filter(owner=self.request.user).order_by('-id')

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class OfferDestroyView(generics.DestroyAPIView):
    serializer_class = OfferSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Offer.objects.filter(owner=self.request.user)