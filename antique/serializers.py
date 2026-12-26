from rest_framework import serializers
from .models import Era, Item, Offer


class EraSerializer(serializers.ModelSerializer):
    class Meta:
        model = Era
        fields = ['id', 'name']


class ItemSerializer(serializers.ModelSerializer):
    era_name = serializers.CharField(source='era.name', read_only=True)

    class Meta:
        model = Item
        fields = ['id', 'title', 'era', 'era_name', 'min_offer', 'certified', 'year', 'sold']


class OfferSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Offer
        fields = ['id', 'item', 'owner_name', 'amount']
        read_only_fields = ['owner']

    def validate(self, data):
        item = data.get('item')
        amount = data.get('amount')
        if item is not None and amount is not None:
            if amount < item.min_offer:
                raise serializers.ValidationError(
                    {"amount": f"Предложение должно быть не ниже {item.min_offer}"}
                )
        return data