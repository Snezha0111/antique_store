from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Era
from .models import Item
from .models import Offer
from .resources import ItemResource

@admin.register(Era)
class EraAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Item)
class ItemAdmin(ImportExportModelAdmin):
    resource_class = ItemResource
    list_display = ('id', 'title', 'era', 'min_offer', 'certified', 'year', 'sold')

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('id', 'item', 'owner', 'amount')