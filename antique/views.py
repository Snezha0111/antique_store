from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from .models import Item
from .models import Offer
from .serializers import ItemSerializer
from .serializers import OfferSerializer
from decimal import Decimal
from decimal import InvalidOperation
from rest_framework.filters import SearchFilter

class ItemListView(generics.ListAPIView):
    serializer_class = ItemSerializer
    permission_classes = []
    # поиск
    filter_backends = [SearchFilter]
    search_fields = ['title']

    # фильтры
    def get_queryset(self):
        queryset = Item.objects.all().order_by('title', 'id')
        params = self.request.query_params
        
        # эра
        if params.get('era'):
            queryset = queryset.filter(era_id=params['era'])

        # сертифицирован ли
        if params.get('certified') is not None:
            value = params['certified'].lower()

            if value in ('false', '0'):
                queryset = queryset.filter(certified=False)
            elif value in ('true', '1'):
                queryset = queryset.filter(certified=True)

        # не позже опр года
        if params.get('year_max'):
            try:
                queryset = queryset.filter(year__lte=int(params['year_max']))
            except ValueError:
                pass

        # максимальная стоимость
        if params.get('price_max'):
            try:
                queryset = queryset.filter(min_offer__lte=Decimal(params['price_max']))
            except (InvalidOperation, ValueError):
                pass
            
        # продан ли
        if params.get('sold') is not None:
            value = params['sold'].lower()

            if value in ('false', '0'):
                queryset = queryset.filter(sold=False)
            elif value in ('true', '1'):
                queryset = queryset.filter(sold=True)

        # print("SEARCH PARAM:", repr(self.request.query_params.get('search')))
        return queryset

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