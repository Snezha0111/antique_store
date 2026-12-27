from import_export import resources
from import_export import fields
from import_export.widgets import ForeignKeyWidget
from .models import Item
from .models import Era

# схема выгрузки в екслель
class ItemResource(resources.ModelResource):
	era_name = fields.Field(
		column_name='Эпоха',
		attribute='era',
    	widget=ForeignKeyWidget(Era, 'name')
    )
  
	class Meta:
		model = Item
		fields = ('id', 'title', 'era_name', 'min_offer', 'certified', 'year', 'sold')
		export_order = ('id', 'title', 'era_name', 'min_offer', 'certified', 'year', 'sold')

    # Выбор строк для выгрузки
	def get_export_queryset(self, request):
		return Item.objects.all().order_by('title', 'id')

    # Кастомизация колонки min_offer
	def dehydrate_min_offer(self, obj):
		return f"{obj.min_offer} Руб."

    # Кастомизация колонки certified
	def dehydrate_certified(self, obj):	
		if (obj.certified):		
			return "Да"
		return "Нет"
		