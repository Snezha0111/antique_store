from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Era
from .models import Item
from .models import Offer
from .resources import ItemResource

class OfferInline(admin.TabularInline):
    model = Offer
    extra = 0
    
@admin.register(Era)
class EraAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Item)
class ItemAdmin(ImportExportModelAdmin):

    @admin.display(description='Количество предложений')
    def offers_count(self, offer):
        return offer.offers.count()

    resource_class = ItemResource
    # сценарий 1 вычисляемое поле количество предложений
    list_display = ('id', 'title', 'era', 'min_offer', 'certified', 'year', 'sold', 'offers_count')

    # сценарий 2 нужный объект по части названия 
    search_fields = ('title',)

    # сценарий 3 фильтры по эпохе, сертификату, продаже
    list_filter = ('era', 'certified', 'sold')

    # сценарий 4 группировка полей карточки по смыслу
    fieldsets = (
        ('Основное', {'fields': ('title', 'era', 'year')}),
        ('Ценовое предложение и статус', {'fields': ('min_offer', 'sold')}),
        ('Документация', {'fields': ('certified',)}),
    )

    # сценарий 5 редактирование связанных записей прямо на странице основного объекта
    inlines = [OfferInline]

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('id', 'item', 'owner', 'amount')
    search_fields = ('item__title', 'owner__username')
    list_filter = ('item',)